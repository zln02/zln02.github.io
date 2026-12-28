"""배포 전 검사. python3 check_site.py 로 실행한다.

첫 화면(index.html)과 예전 시연 모음(demo.html)을 함께 본다.

외부 사이트에 접속하거나 자바스크립트를 실행하지 않는다. 링크 이동과
실제 화면은 브라우저에서 별도로 확인한다. 오류가 있으면 종료 코드 1.
"""

import json
import re
import sys
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


import os

# Keep specific institutions and names out of the published source, too.
FORBIDDEN = ("중학교", "초등학교", "고등학교", "학생번호", "접속 코드") + tuple(
    x.strip() for x in os.environ.get("PORTFOLIO_PRIVATE_WORDS", "").splitlines() if x.strip()
)
REQUIRED = {"s0", "art", "work", "about", "report", "replay"} | {f"s{i}" for i in range(5, 14)}
FACTS = {
    "미술 수업": ("6차시",),
    "현장 시험": ("9명중8", "8/9명"),
    "전체 생성": ("152건/157건",),
    "이미지": ("83건/88건",),
    "영상": ("69건/69건",),
}
REPLAY = "quality-replay.json"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.targets = set()
        self.files = {Path(REPLAY)}
        self.errors = []

    def reference(self, url, base=Path(".")):
        try:
            ref = urlsplit(url.strip())
        except ValueError:
            self.errors.append("잘못된 참조 주소")
            return
        if ref.scheme or ref.netloc:
            return
        path = unquote(ref.path)
        if path in ("/", "./", "index.html", "./index.html", "/index.html") and getattr(self,"is_demo",False):
            if ref.fragment:
                self.targets.add(("홈 링크", unquote(ref.fragment)))
            return
        if path in ("", "/", "./", "index.html", "./index.html", "/index.html"):
            if ref.fragment:
                self.targets.add(("링크", unquote(ref.fragment)))
            return
        self.files.add(Path(path.lstrip("/")) if path.startswith("/") else base / path)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            value = attrs["id"]
            if not value or any(c.isspace() for c in value):
                self.errors.append(f"{self.getpos()[0]}행의 id가 비었거나 공백 포함")
            else:
                self.ids[value] += 1
        for key in ("href", "src", "poster"):
            if key in attrs:
                if not (attrs[key] or "").strip():
                    self.errors.append(f"{self.getpos()[0]}행의 {key} 누락")
                else:
                    self.reference(attrs[key])
        for key in ("aria-controls", "aria-labelledby", "aria-describedby", "for"):
            if key in attrs:
                for target in (attrs[key] or "").split() or [""]:
                    self.targets.add((key, target))
        if attrs.get("data-go"):
            self.targets.add(("data-go", attrs["data-go"].lstrip("#")))
        if attrs.get("data-d"):
            self.targets.add(("data-d", "d-" + attrs["data-d"]))
        if attrs.get("data-v"):
            for suffix in (".mp4", "_poster.jpg"):
                self.reference(attrs["data-v"] + suffix)

    def source(self, path, text):
        for word in FORBIDDEN:
            if word.casefold() in text.casefold():
                self.errors.append(f"{path.name}에 공개 제한 문구 포함")
        if path.suffix in (".css", ".html"):
            css = text if path.suffix == ".css" else "\n".join(
                re.findall(r"<style\b[^>]*>(.*?)</style>", text, re.I | re.S)
            )
            for url in re.findall(r"""url\(\s*['"]?([^'")]+)""", css, re.I):
                self.reference(url, path.parent)
        if path.suffix in (".js", ".html"):
            # 미리보기처럼 스크립트에서 선택하는 정적 파일도 검사한다.
            for url in re.findall(
                r"""['"]([\w./-]+\.(?:jpg|jpeg|png|svg|webp|json|mp4)(?:\?[^'"]*)?)['"]""",
                text, re.I,
            ):
                if url != "_poster.jpg":  # data-v에서 파일 이름을 조립하는 접미사
                    self.reference(url)


def check_replay(data):
    """한쪽 작업자만 세면 놓치는 경고를 합산했을 때의 기준값과 비교한다."""
    if not isinstance(data, dict) or not isinstance(data.get("scenarios"), list):
        return ["경고 실험 시나리오 목록 없음"]
    errors = []
    if data.get("policy") != {"minimum": 5, "window": 20, "threshold": 0.5}:
        errors.append("경고 기준 변경. 최소 5건, 최근 20건, 절반 초과 조건 확인 필요")
    split = [s for s in data["scenarios"] if isinstance(s, dict) and s.get("id") == "split"]
    if len(split) != 1 or not isinstance(split[0].get("steps"), list) or len(split[0]["steps"]) != 8:
        return errors + ["split 시나리오 1개와 요청 8건 필요"]
    # 전체 기본 질문 수와 경고 상태, A·B 각각의 (전체 요청, 기본 질문) 수
    expected = {
        4: (3, "warming", (2, 1), (2, 2)),
        5: (4, "alert", (3, 2), (2, 2)),
        8: (6, "holding", (4, 3), (4, 3)),
    }
    for n, (fallbacks, state, a, b) in expected.items():
        step = split[0]["steps"][n - 1]
        if not isinstance(step, dict):
            errors.append(f"split {n}번째 요청 형식 오류")
            continue
        if step.get("global") != {"count": n, "fallbacks": fallbacks, "state": state}:
            errors.append(f"split {n}번째 합산 결과 불일치. 예상 {fallbacks}/{n} {state}")
        if step.get("workers") != {
            "A": {"count": a[0], "fallbacks": a[1], "state": "warming"},
            "B": {"count": b[0], "fallbacks": b[1], "state": "warming"},
        }:
            errors.append(f"split {n}번째 작업자별 집계 또는 보류 상태 불일치")
    return errors


def main(index):
    root = index.parent.resolve()
    html = index.read_text(encoding="utf-8")
    page = Page()
    page.is_demo = index.name=="demo.html"
    page.feed(html)
    page.close()
    page.source(Path(index.name), html)
    for target, count in page.ids.items():
        if count > 1:
            page.errors.append(f"id 중복 {count}곳: {target}")
    for target in sorted(REQUIRED - page.ids.keys()):
        page.errors.append(f"기존 주소 누락: #{target}")
    home = Page()
    home.feed((root/"index.html").read_text(encoding="utf-8"))
    home.close()
    for kind, target in sorted(page.targets):
        if target not in (home.ids if kind == "홈 링크" else page.ids):
            page.errors.append(f"{kind} 대상 없음: {target}")

    # 분리한 스타일과 스크립트 안의 파일 경로도 따라간다.
    checked = set()
    while page.files - checked:
        path = min(page.files - checked)
        checked.add(path)
        file = (root / path).resolve()
        if root not in file.parents or not file.is_file():
            page.errors.append(f"로컬 참조 파일 없음: {path}")
        elif path.suffix in (".css", ".js", ".json"):
            text = file.read_text(encoding="utf-8")
            page.source(path, text)
            if path == Path(REPLAY):
                page.errors.extend(check_replay(json.loads(text)))

    print(f"id {len(page.ids)}개 · 대상 {len(page.targets)}개 · 참조 파일 {len(checked)}개")
    compact = re.sub(r"\s+|<[^>]*>", "", html)
    # Keep graduation and project dates, but leave hiring dates out of public copy.
    month = r"(?:20)?\d{2}(?:년|[./-])0?(?:1[0-2]|[1-9])(?:월|(?!\d))"
    hiring = r"(?:입사|근무시작|출근가능)"
    if re.search(rf"{month}.{{0,8}}{hiring}|{hiring}.{{0,8}}{month}", unescape(compact)):
        page.errors.append("채용 시작 월은 공개하지 않습니다.")
    for fact, patterns in FACTS.items():
        if not any(pattern in compact for pattern in patterns):
            print(f"경고: '{fact}' 숫자를 찾지 못함 — 바뀌었는지 확인")
    for error in page.errors:
        print("오류:", error)
    print("실패" if page.errors else "통과")
    return int(bool(page.errors))


def check_home(index):
    """첫 화면. 글과 만든 결과가 같은지, 링크와 근거가 빠지지 않았는지 본다."""
    from build import build
    from content import CASES, STAGES

    root, html = index.parent, index.read_text(encoding="utf-8")
    page = Page()
    page.feed(html)
    page.source(Path(index.name), html)
    page.files.discard(Path(REPLAY))
    if html != build():
        page.errors.append("content.py 와 index.html 이 다름. python3 build.py 를 실행하세요")
    page.errors += [f"id 중복: {k}" for k, n in page.ids.items() if n > 1]
    page.errors += [f"{kind} 대상 없음: {t}" for kind, t in page.targets if t not in page.ids]
    page.errors += [f"로컬 파일 없음: {f}" for f in page.files if not (root / str(f).split("#")[0]).is_file()]
    page.errors += [f"{c['id']}: 회고나 근거가 비었음" for c in CASES if len(c["back"]) < 3 or not c["sources"]]
    for c in CASES:
        if [x["code"] for x in c["stages"]] != list(STAGES):
            page.errors.append(f"{c['id']}: BX, CX, DX, AX 순서가 아님")
        bars = [b for x in c["stages"] for b in (x["bar"] if isinstance(x["bar"], list) else [x["bar"]])]
        if any(not 0 <= a < z <= 100 for a, z in bars):
            page.errors.append(f"{c['id']}: 기간 막대가 0~100 을 벗어남")
    demo = set(re.findall(r'\bid="([^"]+)"', (root / "demo.html").read_text(encoding="utf-8")))
    page.errors += [f"demo.html 에 없는 자리: #{t}" for t in re.findall(r'demo\.html#([\w-]+)', html) if t not in demo]
    from work import order
    print(f"첫 화면: 대표작 {len(order)}개 · 구작 포함 {len(CASES)}개 · 참조 파일 {len(page.files)}개")
    for error in page.errors:
        print("오류:", error)
    print("실패" if page.errors else "통과")
    return int(bool(page.errors))


if __name__ == "__main__":
    try:
        here = Path(__file__).resolve().parent
        sys.exit(check_home(here / "index.html") | main(here / "demo.html"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        sys.exit(f"오류: {exc}")
