"""projects.py 의 글로 index.html 을 만든다. python3 src/build.py

첫 화면 하나와 프로젝트마다 한 페이지. 예전 주소(#studio-full, #gyeotnun-brief 등)는 site.js 가 해당 프로젝트로 보낸다.
"""

import re
from html import escape
from pathlib import Path

from projects import MAIN, ME, OTHERS, OUTSIDE, PROJECTS

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
ARROW = '<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 10h12m-5-5 5 5-5 5"/></svg>'


def link(url: str, text: str, cls: str = "") -> str:
    out = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return f'<a{" class=" + chr(34) + cls + chr(34) if cls else ""} href="{escape(url)}"{out}>{text}</a>'


def shot(key: str, alt: str, lazy: bool = True) -> str:
    return f'<img src="shots/{key}.webp" width="1600" height="900" alt="{escape(alt)}"{" loading=lazy" if lazy else ""}>'


# ---- 항목 안에 넣는 그림과 표 ----

def bars(groups, unit: str, top: float) -> str:
    html = ""
    for name, rows, on in groups:
        body = "".join(f'<div class="br"><span>{a}</span><i style="width:{v / top * 100:.1f}%"></i><b>{t}</b></div>' for a, v, t in rows)
        html += f'<div class="bg{" on" if on else ""}">{f"<p>{name}</p>" if name else ""}{body}</div>'
    return f'<div class="bars" role="img" aria-label="{unit}">{html}</div>'


def v_latency() -> str:
    arrow = lambda a, b, on: f"{a:.2f} → " + (f"<b>{b:.2f}초</b>" if on else f"{b:.2f}초")
    text, photo = ((5.79, 4.77), (10.20, 5.00), (14.77, 5.46)), ((13.27, 7.55), (18.79, 9.20), (24.14, 10.70))
    return figure("3건을 동시에 보냈을 때 응답이 끝난 시각, 변경 전 → 후 · 2026.8.16 팀 서버 시험",
                  table(("응답 순서", "문자", "사진"), [(n, arrow(*a, n == "마지막"), arrow(*b, n == "마지막")) for n, a, b in zip(("첫 번째", "두 번째", "마지막"), text, photo)]))


def v_flu() -> str:
    rows = [("직전 값 유지", 8.06, "8.06%p"), ("Ridge", 6.43, "6.43%p"), ("그래디언트 부스팅", 5.91, "5.91%p")]
    return figure("4주 뒤 양성률의 평균 절대 오차 · 11개 시즌, 예측 511건",
                  bars([("", rows, 0), ("", [("ExtraTrees (채택)", 5.36, "5.36%p")], 1)], "모델별 평균 절대 오차", 10))


def table(head, rows, num: int = 1) -> str:
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr><th scope=row>" + r[0] + "</th>" + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def v_scores() -> str:
    data = [("가정통신문", 1.38, .13), ("역할 정하기(처음 보는 요청)", 1.00, .76), ("복습 게임", .62, .38), ("홍보 발표자료", .25, -.63), ("수학 프로그램", -.25, .75), ("수업 발표자료", -.38, -1.00), ("공공 발표자료", -.38, -1.00), ("PDF 안내문", -.50, -1.38)]
    cell = lambda v: f'<span class="{"up" if v > 0 else "dn"}">{v:+.2f}</span>'.replace("-", "−")
    return figure("스킬을 사용했을 때의 점수 변화 · 5점 만점, 재평가 전",
                  table(("과제", "상위 모델", "하위 모델"), [(n, cell(a), cell(b)) for n, a, b in data]))


def v_evals() -> str:
    return figure("평가 자료별 판정 정확도 · 2026.8.11",
                  table(("구분", "처음 22건", "확대 112건", "별도 30건"),
                        [("전체", "95.5%", "<b>71.4%</b>", "<b>70.0%</b>"), ("사칭 문자", "7 / 7", "35 / 37", "10 / 10"), ("정상 문자", "7 / 7", "20 / 37", "4 / 10"), ("애매한 문자", "7 / 8", "25 / 38", "7 / 10")]))


def v_spec() -> str:
    code = '{\n  "title": "초5 과학 태양계 퀴즈",\n  "mechanic": "quiz",\n  "design": { "subject": "과학", "words": ["우주"] },\n  "items": [{\n    "q": "태양계에서 가장 큰 행성은?",\n    "choices": ["목성", "토성", "화성", "지구"],\n    "answer": 0,\n    "exp": "목성은 지구의 약 11배 크기예요"\n  }]\n}'
    return f'<div class="pair">{figure("LLM이 작성하는 기획서 예시", f"<pre><code>{escape(code, False)}</code></pre>")}{figure("조립한 게임 화면", "<img src=shots/studio-game.webp width=1440 height=810 loading=lazy alt=" + chr(34) + "정답과 해설이 표시된 태양계 퀴즈 화면" + chr(34) + ">")}</div>'


def v_gate() -> str:
    return figure("유료 제작 요청을 처리하는 조건",
                  table(("요청 상태", "서버 동작"), [("세 항목 중 하나라도 미확인", "제작 대기열에 넣지 않음"), ("사실관계, 사용 권리, AI 표시 모두 확인", "<b>장면, 음성, 편집 순서로 제작</b>")]))


VISUAL = {"spec": v_spec, "latency": v_latency, "scores": v_scores, "evals": v_evals, "gate": v_gate, "flu": v_flu}


def figure(caption: str, body: str) -> str:
    return f"<figure><figcaption>{caption}</figcaption>{body}</figure>"


# ---- 화면 ----

def row(p: dict, n: int) -> str:
    did = "".join(f"<li>{x}</li>" for x in p["did"])
    return f"""<article class="pick"><a class="ph" href="#{p["id"]}" tabindex="-1" aria-hidden="true">{shot(p["id"], "", n > 0)}</a>
<div><h3><a href="#{p["id"]}">{p["what"]}</a><small>{p["name"]}</small></h3><p class="meta">{p["meta"]}</p><p class="sum">{p["sum"]}</p>
<h4>직접 한 일</h4><ul class="did">{did}</ul><p class="key"><b>{p["key"][0]}</b><span>{p["key"][1]}</span></p><a class="go" href="#{p["id"]}" aria-label="{p["what"]} 자세히 보기">자세히 보기 {ARROW}</a></div></article>"""


def small(p: dict) -> str:
    url = p.get("url") or "#" + p["id"]
    key = p.get("shot") or p["id"]
    out = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return f'<a class="sm" href="{url}"{out}>{shot(key, p["alt"])}<h3>{p["what"]}<small>{p["name"]}{" ↗" if out else ""}</small></h3><p class="meta">{p["meta"]}</p><p>{p["sum"]}</p></a>'


def home() -> str:
    skills = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in ME["skills"])
    awards = "".join(f"<li><time>{d}</time><div><b>{t}</b><span>{s}</span></div></li>" for d, t, s in ME["awards"])
    return f"""<main class="view" id="home"><div class="wrap">
<section class="hero"><p>{ME["job"]}</p><h1>{ME["name"]}</h1><p class="lead">{ME["line"]}</p></section>
<section id="projects"><h2>대표 프로젝트</h2>{"".join(row(p, n) for n, p in enumerate(MAIN))}</section>
<section class="others"><h2>다른 프로젝트</h2><div class="smalls">{"".join(small(p) for p in OTHERS + [OUTSIDE])}</div></section>
<section class="about" id="about"><h2>소개</h2><div class="cols"><div><h3>기술</h3><dl>{skills}</dl></div><div><h3>수상</h3><ul class="aw">{awards}</ul></div></div></section>
</div></main>"""


def item(n: int, w: tuple) -> str:
    title, why, what, got, refs, vis = w
    rows = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in (("문제", why), ("한 일", what), ("결과", got)) if v)
    links = "".join(link(u, t) for t, u in refs)
    return f'<li><h3><span>{n}</span>{title}</h3><div><dl>{rows}</dl>{VISUAL[vis]() if vis else ""}{f"<p class=refs>{links}</p>" if links else ""}</div></li>'


def page(p: dict) -> str:
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    links = "".join(link(u, t, "btn") for t, u in p["links"])
    flow = ""
    if "flow" in p:
        steps = "".join(f'<li{" class=me" if me else ""}><b>{a}</b><span>{b}</span></li>' for a, b, me in p["flow"])
        flow = f'<section><h2>동작 순서</h2><p class="note">{p["flow_note"]}</p><ol class="flow">{steps}</ol></section>'
    works = "".join(item(n, w) for n, w in enumerate(p["work"], 1))
    team = f'<div><h3>팀원과 나눈 일</h3><p>{p["team"]}</p></div>' if p.get("team") else ""
    limit = "".join(f"<li>{x}</li>" for x in p["limit"])
    nxt = PROJECTS[(PROJECTS.index(p) + 1) % len(PROJECTS)]
    return f"""<main class="view case{" main" if p["main"] else ""}" id="{p["id"]}" hidden><div class="wrap">
<a class="back" href="#projects">프로젝트 목록</a>
<header><div><h1>{p["what"]}<small>{p["name"]}</small></h1><p class="lead">{p["sum"]}</p><p class="btns">{links}</p></div>
<figure class="hero-shot">{shot(p["id"], p["alt"])}<figcaption>{p["cap"]}</figcaption></figure></header>
<dl class="facts">{facts}</dl>
{flow}
<section><h2>직접 한 일</h2><ol class="work">{works}</ol></section>
<section class="rest">{team}<div><h3>한계와 남은 과제</h3><ul>{limit}</ul></div></section>
<a class="next" href="#{nxt["id"]}"><small>다음 프로젝트</small><b>{nxt["what"]}</b>{ARROW}</a>
</div></main>"""


def old_ids() -> str:
    """예전 시연 모음에 있는 자리. 첫 화면에 없는 주소는 그쪽으로 보낸다."""
    ids = re.findall(r'\bid="([^"]+)"', (ROOT / "demo.html").read_text(encoding="utf-8"))
    return " ".join(sorted(set(ids)))


def build() -> str:
    css = (SRC / "site.css").read_text(encoding="utf-8")
    js = (SRC / "site.js").read_text(encoding="utf-8")
    title = f'{ME["name"]} | {ME["job"]}'
    desc = "수업 자료 제작 AI 에이전트, 의심 문자 확인 서비스, 관광 홍보 영상 제작 서비스에서 직접 한 일과 결과를 정리한 포트폴리오"
    return f"""<!DOCTYPE html>
<!-- build.py 가 만든 파일. 글은 src/projects.py 에서 고친다. -->
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://zln02.github.io/">
<meta property="og:image" content="https://zln02.github.io/og.jpg?v=one23">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231d4fd8'/%3E%3Cpath d='M9 9h14l-9 7h9l-14 7' fill='none' stroke='%23fff' stroke-width='3' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/pretendard.woff2" as="font" type="font/woff2" crossorigin>
<style>
{css}</style>
</head>
<body data-old="{old_ids()}">
<a class="skip" href="#projects">프로젝트로 건너뛰기</a>
<header class="bar"><div class="wrap"><a class="logo" href="#home">{ME["name"]}</a>
<nav aria-label="메뉴"><a href="#projects">프로젝트</a><a href="#about">소개</a><a href="https://github.com/zln02" target="_blank" rel="noopener">GitHub</a><a href="portfolio.pdf" target="_blank" rel="noopener">PDF</a></nav></div></header>
{home()}
{"".join(page(p) for p in PROJECTS)}
<footer class="foot"><div class="wrap"><b>{ME["name"]}</b><a href="mailto:{ME["mail"]}">{ME["mail"]}</a><a href="https://github.com/zln02" target="_blank" rel="noopener">github.com/zln02</a></div></footer>
<script>
{js}</script>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "index.html").write_text(build(), encoding="utf-8")
    print("만듦: index.html")
