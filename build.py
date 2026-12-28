"""포트폴리오 첫 화면(index.html)을 만든다. 글은 content.py, 모양은 site.css, 뼈대는 이 파일에 있다.

    python3 build.py
"""

import json
import re
from pathlib import Path

from content import ABOUT, AWARDS, CASES, HERO, STAGES, SIDES, FEATURES
from sheets import DEEP, SHEETS
from briefs import PLANS
from layout import cover,passage,order
from visual import scene

ROOT = Path(__file__).resolve().parent
BY_ID = {c["id"]: c for c in CASES}


def old_ids():
    """예전 시연 모음에만 있는 자리. 이미 낸 서류의 주소가 끊기지 않게 한다."""
    return " ".join(sorted(set(re.findall(r'\sid="([\w-]+)"', (ROOT / "demo.html").read_text(encoding="utf-8"))) - {"about"}))


def pic(name: str, w: int, h: int, alt: str = "") -> str:
    return f'<img src="img/{name}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'


# 같은 모델에서 '교사 스튜디오를 쓴 점수 - 쓰지 않은 점수' (5점 만점, 2026-11-20 평가)
SCORES = [("가정통신문", 1.38), ("역할 정하기", 1.0), ("복습 게임", 0.62), ("홍보 발표자료", 0.25),
          ("수학 프로그램", -0.25), ("수업 발표자료", -0.38), ("공공 발표자료", -0.38), ("안내문 PDF", -0.5)]  # fmt: skip


def scores() -> str:
    rows = "".join(
        f'<li class="{"win" if s > 0 else "lose"}"><span>{name}</span><div><i style="{"left" if s > 0 else "right"}:50%;width:{abs(s) / 1.5 * 50:.1f}%"></i></div><b>{s:+.2f}</b></li>'
        for name, s in SCORES
    )
    return f'<div class="fig"><p class="cap">과제별 점수 차이(스킬 사용 − 미사용). 큰 모델 기준</p><ul class="score">{rows}</ul></div>'


def forecast() -> str:
    """독감 실제 값(면)과 과거 자료로 재현한 4주 뒤 예측(선). 자료는 예보 저장소의 채점 기록이다."""
    rows = json.loads((ROOT / "data/flu-line.json").read_text(encoding="utf-8"))["rows"]
    top, n = 70, len(rows) - 1
    line = [" ".join(f"{k / n * 1000:.1f},{300 - r[col] / top * 300:.1f}" for k, r in enumerate(rows)) for col in (1, 2)]
    winters = "".join(
        f'<span style="left:{next(k for k, r in enumerate(rows) if r[0] >= f"{y}-12-15" or k == n) / n * 100:.1f}%">{y}년<br>겨울</span>' for y in (2023, 2024, 2025)
    )
    return f"""<div class="fc" role="img" aria-label="2023년 7월부터 2026년 12월까지 매주 독감 양성률. 과거 자료로 재현한 4주 뒤 예측과 실제 값의 비교. 2024년 겨울의 가장 높은 봉우리는 예측이 더 낮았다.">
      <p class="fk"><span class="k1">실제</span><span class="k2">과거 자료로 재현한 4주 뒤 예측</span></p>
      <div class="fp"><svg viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,300 {line[0]} 1000,300"/><polyline points="{line[1]}" vector-effect="non-scaling-stroke"/></svg></div>
      <p class="fx" aria-hidden="true">{winters}</p></div>"""


SHOT = {
    "school": "업무 안내서 첫 화면. 하려는 일을 찾거나 종류별로 고른다",
    "gyeotnun": "받은 문자를 붙여 넣고 확인하는 첫 화면",
    "sentinel": "병실 네 곳의 기기와 간호사 자리를 위에서 본 그림",
    "flu": "지금은 100명 중 35명, 4주 뒤에는 29명쯤이라고 보여 주는 예보 화면",
    "aiieum": "대본 세 가지 중 하나를 고르고 미리 보는 제작 화면",
    "studio": "교사 스튜디오로 만든 물질 분류 게임의 첫 화면",
}


def shot(c: dict) -> str:
    """완성된 화면. 어디에 나오든 16:9 전체 화면을 같은 틀에 넣는다."""
    return f'<div class="mat">{pic("s-" + c["id"], 1280, 720, SHOT[c["id"]])}</div>'


def lines(headline: str) -> str:
    """문장마다 줄을 바꿔 문장 중간에서 끊기지 않게 한다."""
    return " ".join(f"<span>{x}</span>" for x in headline.replace(". ", ".|").split("|"))


def evidence(e: dict) -> str:
    """자료로 확인한 결과를 그린다. 종류마다 그림이 다르다."""
    if e["kind"] == "count":
        cells = "".join(f'<i class="{c}"></i>' * n for c, n, _ in e["groups"])
        keys = "".join(f"<li><i class='{c}'></i><b>{n}개</b><span>{label}</span></li>" for c, n, label in e["groups"])
        return f'<div class="fig"><div class="cells" aria-hidden="true">{cells}</div><ul class="keys">{keys}</ul></div>'
    if e["kind"] == "tiles":
        cells = "".join(f'<li{" class=hi" if hi else ""}><b>{t}</b><span>{d}</span></li>' for t, d, hi in e["rows"])
        return f'<div class="fig"><p class="cap">{e["title"]}</p><ul class="tiles">{cells}</ul></div>'
    if e["kind"] == "bars":
        rows = "".join(f'<div class="hb{" hi" if hi else ""}"><span>{label}</span><div><i style="width:{w}%"></i></div><b>{value}</b></div>' for label, value, w, hi in e["rows"])
        return f'<div class="fig"><p class="cap">{e["title"]}</p>{rows}</div>'
    return ""


def card(c: dict) -> str:
    won = f'<b>{c["poster"]["award"]}</b>' if c["poster"] else ""
    return f"""<a class="case {c["id"]}" href="#{c["id"]}" data-view="{c["id"]}">{shot(c)}
      <div class="txt"><p class="nm"><span>{c["name"]}</span>{won}</p><h3>{lines(c["headline"])}</h3><p class="res">{c["result"]}</p><span class="more">자세히 보기</span></div></a>"""


def side(p: dict) -> str:
    """서브 프로젝트. 이 사이트 안에 자료가 없어 바깥 주소로 바로 보낸다."""
    return f"""<a class="case side" href="{p["url"]}"><div class="mat">{pic(p["img"], 1280, 720, p["alt"])}</div>
      <div class="txt"><p class="nm"><span>{p["name"]}</span></p><h3>{p["headline"]}</h3><p class="res">{p["result"]}</p><p class="tech">{p["tech"]}</p><span class="more">{p["link"]}</span></div></a>"""


def tasks(rows: list, no: int) -> str:
    """작업표. 1.1, 1.2 처럼 번호를 붙이고 누가 했는지 적는다."""
    out = ""
    for k, (name, text, who) in enumerate(rows, 1):
        out += f'<li><span class="no">{no}.{k}</span><b>{name}</b><p>{text}</p>{who_tag(who)}</li>'
    return f'<ol class="tasks">{out}</ol>'


def who_tag(who: str) -> str:
    return f'<em class="who{" me" if "내 담당" in who or who == "혼자" else ""}">{who}</em>' if who else ""


def picks(rows: list) -> str:
    out = "".join(f'<li><div class="ch"><b>{chosen}</b><del>{dropped}</del></div><p>{why}</p>{who_tag(who)}</li>' for chosen, dropped, why, who in rows)
    return f'<div class="pk"><p class="pkh"><span>채택한 방법과 <del>제외한 방법</del></span><span>이유</span></p><ul class="picks">{out}</ul></div>'


def wbs(c: dict) -> str:
    """한눈에 보는 과정. 줄을 누르면 그 단계로 내려간다."""
    rows = ""
    for s in c["stages"]:
        bars = s["bar"] if isinstance(s["bar"], list) else [s["bar"]]
        track = "".join(f'<i style="left:{a}%;width:{b - a}%"></i>' for a, b in bars)
        rows += f'<li><a href="#{c["id"]}-{s["code"].lower()}"><b class="cd"><i>{s["code"]}</i>{STAGES[s["code"]][1]}</b><span class="g">{s["gist"]}</span><span class="trk" aria-hidden="true">{track}</span></a></li>'
    a, z = c["span"]
    return f'<section class="wbs" aria-label="한눈에 보는 과정"><div class="wh"><h2>한눈에 보는 과정</h2><p><span>{a}</span><span>{z}</span></p></div><ol>{rows}</ol></section>'


def sim() -> str:
    """경보와 병실 공기가 둘 다 맞을 때만 켜지는 모습. 이산화탄소 값은 설명하려고 그린 것이다."""
    co2 = [(0, 510), (1, 505), (2, 520), (3, 512), (4, 530), (4.6, 610), (5.4, 820), (6.2, 960), (7, 930), (7.8, 800), (8.6, 640), (9.4, 560), (10.4, 520)]
    x, y = (lambda t: 40 + t / 10.4 * 940), (lambda v: 330 - (v - 400) * 0.45)
    line = " ".join(f"{x(t):.0f},{y(v):.0f}" for t, v in co2)
    return f"""<div class="sim" data-len="10.4" role="img" aria-label="지역 경보가 와도 공기청정기는 기다린다. 병실 이산화탄소가 평소보다 300ppm 넘게 오르면 켜지고, 내려가면 꺼진다.">
      <p class="sm"><span class="s-al">지역 경보<b></b></span><span class="s-ac">공기청정기<b></b></span></p>
      <svg viewBox="0 0 1000 360" aria-hidden="true"><defs><clipPath id="simc"><rect x="0" y="0" width="1000" height="360"/></clipPath></defs>
      <rect class="on-" x="{x(5.4):.0f}" y="20" width="{x(8.6) - x(5.4):.0f}" height="310" rx="16" clip-path="url(#simc)"/>
      <path class="th" d="M40 {y(812):.0f}H980"/><text x="46" y="{y(812) - 12:.0f}">평소보다 300ppm 위</text>
      <path class="ax" d="M40 330H980"/><polyline class="co" points="{line}" clip-path="url(#simc)"/><circle class="dot" r="11" cx="{x(10.4):.0f}" cy="{y(520):.0f}"/></svg></div>"""


def clip(c: tuple) -> str:
    """움직이는 화면. 보이면 한 번 재생하고 멈춘다. 아래 글은 지금 장면에 맞춰 짙어진다."""
    name, w, h, marks = c
    tall = h > w
    media = sim() if name == "sim" else f'<video src="clip/{name}.mp4" poster="clip/{name}.webp" width="{w}" height="{h}" muted playsinline preload="none" aria-label="{marks[0][1]}. {marks[1][1]}. {marks[2][1]}."></video>'
    steps = "".join(f'<li data-t="{t}">{x}</li>' for t, x in marks)
    note = '<p class="mini-">설명하려고 그린 값입니다. 실물로 움직인 기기는 공기청정기 하나입니다.</p>' if name == "sim" else ""
    return f'<div class="clip{" tall" if tall else ""}">{media}<div class="cs"><ol class="n{len(marks)}">{steps}</ol><button type="button" class="play">움직임 보기</button>{note}</div></div>'


def deeper(i: str, code: str) -> str:
    """단계 이름 아래에 두는 자세한 자료 링크."""
    return '<span class="dv">' + "".join(f'<a href="#{i}-{key}">{title}</a>' for key, stage_code, title, _ in SHEETS if stage_code == code) + "</span>"


def shelf(i: str) -> str:
    """자세한 자료 다섯 장. 프로젝트마다 이름과 순서가 같다."""
    items = "".join(f'<li><a href="#{i}-{key}"><small>{code} · {STAGES[code][1]}</small><b>{title}</b><span>{what}</span></a></li>' for key, code, title, what in SHEETS)
    return f'<section class="shelf"><h2>상세 자료</h2><ul>{items}</ul></section>'


HAIR = {
    "short": '<path d="M35 47c-2-20 9-30 25-30s28 9 25 30c-3-8-6-12-10-14-9 4-22 4-30 0-5 2-8 6-10 14z"/>',
    "kid": '<path d="M33 52c-3-24 10-35 27-35s30 11 27 35c-2-5-4-8-6-10-14 3-29 3-42 0-2 2-4 5-6 10z"/>',
    "bob": '<path d="M31 70c-6-34 6-54 29-54s35 20 29 54c-1 6-9 6-10 0 2-14 0-24-5-31-9 3-20 3-28-1-5 7-7 18-5 32-1 6-9 6-10 0z"/>',
    "pony": '<path d="M84 34c14 0 16 16 12 30-1 5-6 4-6 0 0-8-2-13-7-17z"/><path d="M34 50c-3-22 9-34 26-34s29 12 26 34c-2-7-5-11-9-14-11 3-22 2-31-3-6 4-10 9-12 17z"/>',
    "bun": '<circle cx="60" cy="13" r="9"/><path d="M34 48c-2-21 10-31 26-31s28 10 26 31c-4-9-9-14-15-16-7 3-15 3-22 0-6 2-11 7-15 16z"/>',
    "perm": '<path d="M36 52c-9-3-8-14-1-16-3-9 5-15 11-13 3-8 14-9 17-4 5-4 14-1 14 6 8 0 11 8 7 13 6 4 4 13-2 14-1-7-4-11-8-14-9 3-19 3-28 0-5 3-8 7-10 14z"/>',
}


def face(kind: str) -> str:
    """직접 그린 단순한 얼굴. 실제 사람이 아니다."""
    hair = HAIR["short" if kind == "glasses" else kind]
    glass = '<g fill="none" stroke="currentColor" stroke-width="2.6"><circle cx="50" cy="54" r="7.5"/><circle cx="70" cy="54" r="7.5"/><path d="M57.5 53h5"/></g>' if kind == "glasses" else ""
    old = ' class="old"' if kind in ("perm", "bun") else ""
    return f'<svg class="fc-p" viewBox="0 0 120 120" aria-hidden="true"><path class="bd" d="M14 120c2-26 20-36 46-36s44 10 46 36z"/><path class="sk" d="M51 74h18v14c0 8-18 8-18 0z"/><ellipse class="sk" cx="60" cy="53" rx="24" ry="27"/><g{old} fill="currentColor">{hair}</g><g fill="#1b2130"><circle cx="50.500" cy="54" r="2.300"/><circle cx="69.500" cy="54" r="2.300"/></g><path d="M53 65c4 4 10 4 14 0" fill="none" stroke="#1b2130" stroke-width="2.200" stroke-linecap="round"/>{glass}</svg>'


def sheet_problem(d: dict) -> str:
    nums = "".join(f"<li><b>{n}</b><span>{t}</span></li>" for n, t in d["nums"])
    alts = "".join(f'<li><b>{a}</b><p><small>하는 일</small>{ok}</p><p class="gap"><small>부족한 점</small>{gap}</p></li>' for a, ok, gap in d["alts"])
    do, dont = ("".join(f"<li>{x}</li>" for x in d[k]) for k in ("do", "dont"))
    return f"""<section><h2>근거가 된 숫자</h2><ul class="got">{nums}</ul></section>
    <section><h2>지금 있는 방법</h2><ul class="alts">{alts}</ul></section>
    <section class="two"><div><h2>하기로 한 것</h2><ul class="yes">{do}</ul></div><div><h2>하지 않기로 한 것</h2><ul class="no-">{dont}</ul></div></section>"""


def sheet_persona(d: dict) -> str:
    people = "".join(
        f'<li><div class="pt">{face(p["face"])}<h2>{p["role"]}</h2></div><p>{p["who"]}</p><dl><div><dt>하려는 일</dt><dd>{p["want"]}</dd></div><div class="pain"><dt>페인포인트</dt><dd>{p["pain"]}</dd></div><div><dt>바꾼 것</dt><dd>{p["fix"]}</dd></div></dl></li>'
        for p in d["people"]
    )
    lead = f'<p class="note">{d["lead"]}</p>' if "lead" in d else ""
    return f'<section>{lead}<ul class="people n{len(d["people"])}">{people}</ul></section>'


def sheet_journey(d: dict) -> str:
    n, top = len(d["steps"]), max(s[4] for s in d["steps"])
    pts = [((k + 0.5) / n * 1000, 220 - s[4] * 38) for k, s in enumerate(d["steps"])]
    curve = f"M{pts[0][0]:.0f},{pts[0][1]:.0f}" + "".join(f"C{(a[0] + b[0]) / 2:.0f},{a[1]:.0f} {(a[0] + b[0]) / 2:.0f},{b[1]:.0f} {b[0]:.0f},{b[1]:.0f}" for a, b in zip(pts, pts[1:]))
    dots = "".join(f'<i{" class=hi" if s[4] == top else ""} style="left:{x / 10:.1f}%;top:{y / 2.2:.1f}%"></i>' for (x, y), s in zip(pts, d["steps"]))
    cols = "".join(
        f'<li{" class=hi" if s[4] == top else ""}><h2>{s[0]}</h2><p class="lv"><span class="sr">힘든 정도 5점 중 {s[4]}점</span>{"<i class=on></i>" * s[4]}{"<i></i>" * (5 - s[4])}</p><dl><div><dt>하는 일</dt><dd>{s[1]}</dd></div><div class="pain"><dt>페인포인트</dt><dd>{s[2]}</dd></div><div><dt>바꾼 것</dt><dd>{s[3]}</dd></div></dl></li>'
        for s in d["steps"]
    )
    return f"""<section class="jm"><p class="who-">{d["who"]}</p><p class="cap">선이 높을수록 힘든 때입니다. 자료를 읽고 매긴 정도이며, 잰 값은 아닙니다.</p>
    <div class="cv" aria-hidden="true"><svg viewBox="0 0 1000 220" preserveAspectRatio="none"><path class="ar" d="{curve}L{pts[-1][0]:.0f},220L{pts[0][0]:.0f},220Z"/><path class="ln" d="{curve}" vector-effect="non-scaling-stroke"/></svg>{dots}</div>
    <ol class="steps5">{cols}</ol></section>"""


def sheet_arch(d: dict) -> str:
    zones = ""
    for k, (name, kind, nodes) in enumerate(d["zones"]):
        if k:
            to, back = d["links"][k - 1]
            zones += f'<li class="go{" both" if back else ""}"><span>{to}</span><i aria-hidden="true"></i>{f"<span>{back}</span>" if back else ""}</li>'
        cells = "".join(f'<li{" class=me" if len(x) > 2 else ""}><b>{x[0]}</b><span>{x[1]}</span></li>' for x in nodes)
        zones += f'<li class="zone {kind}"><h2>{name}</h2><ul>{cells}</ul></li>'
    key = '<li class="k-me">내 담당</li><li class="k-tm">팀원 담당</li>' if d.get("me") else ""
    key += '<li class="k-out">바깥 서비스</li>' if any(z[1] == "out" for z in d["zones"]) else ""
    tables = "".join(f'<div><h2>{t}</h2><dl class="tb">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)}</dl></div>' for t, rows in d["tables"])
    return f'<section><div class="ah"><ul class="ak">{key}</ul><button type="button" class="play">흐름 보기</button></div><ol class="arch z{len(d["zones"])}" data-order="{d["order"].replace("<", "-").replace(">", "+")}">{zones}</ol></section><section class="two">{tables}</section>'


def sheet_risk(d: dict) -> str:
    evals = "".join(f'<li><b>{a}</b><p>{how}</p><strong>{res}</strong></li>' for a, how, res in d["evals"])
    risks = "".join(f'<li><b>{a}</b><p><small>대응</small>{how}</p><p class="gap"><small>남은 과제</small>{left}</p></li>' for a, how, left in d["risks"])
    return f'<section><h2>평가 방법과 결과</h2><ul class="evals">{evals}</ul></section><section><h2>위험 요소와 남은 과제</h2><ul class="alts">{risks}</ul></section>'


SHEET_BODY = {"problem": sheet_problem, "persona": sheet_persona, "journey": sheet_journey, "arch": sheet_arch, "risk": sheet_risk}


def sheet(c: dict, k: int) -> str:
    """자세한 자료 한 장. 위쪽 줄에서 다섯 장을 오가고, 이야기로 돌아간다."""
    i, (key, code, title, what) = c["id"], SHEETS[k]
    d = DEEP[i][key]
    tabs = "".join(f'<a href="#{i}-{x[0]}"{" aria-current=page" if x[0] == key else ""}><b>{x[2]}</b></a>' for x in SHEETS)
    src = "".join(f'<a href="{u}">{t}</a>' for t, u in d["src"])
    nxt = SHEETS[k + 1] if k + 1 < len(SHEETS) else None
    go = f'<a class="next" href="#{i}-{nxt[0]}"><div class="wrap"><small>다음 자료</small><b>{nxt[2]}</b></div></a>' if nxt else f'<a class="next" href="#{i}"><div class="wrap"><small>자료를 다 보셨습니다</small><b>{c["short"]} 이야기로 돌아가기</b></div></a>'
    return f"""<main class="view sheet {i} s-{key}" id="{i}-{key}" hidden>
  <div class="top"><div class="wrap"><p class="nm">{c["short"]} · {code} {STAGES[code][1]}</p><h1>{title}</h1><p class="res">{d.get("line", what)}</p></div></div>
  <div class="rail"><div class="wrap"><a class="up" href="#{i}"><span>{c["short"]}</span></a><nav class="toc tabs" aria-label="자세한 자료">{tabs}</nav></div></div>
  <div class="wrap sb">{SHEET_BODY[key](d)}
    <p class="basis"><b>이 자료의 근거</b>{d["basis"]}</p><p class="srcs">{src}</p></div>
  {go}
</main>"""


def stage(c: dict, s: dict, no: int) -> str:
    code, question = s["code"], STAGES[s["code"]][1]
    flow = "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in s.get("flow", []))
    html = tasks(s["tasks"], no) if "tasks" in s else ""
    html += f'<ol class="flow n{len(s["flow"])}">{flow}</ol>' if flow else ""
    html += clip(s["clip"]) if "clip" in s else ""
    html += picks(s["picks"]) if "picks" in s else ""
    html += {"scores": scores, "forecast": lambda: f'<div class="fig"><p class="cap">주간 독감 검사 양성률(%) · 최근 구간</p>{forecast()}</div>'}[s["extra"]]() if "extra" in s else ""
    html += evidence(s["data"]) if "data" in s else ""
    return f'<section id="{c["id"]}-{code.lower()}" class="stage wrap"><div class="step"><b class="cd"><i>{code}</i>{question}</b>{deeper(c["id"], code)}</div><div><h2>{s["title"]}</h2>{html}</div></section>'


def article(c: dict, nxt: dict) -> str:
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["facts"])
    links = "".join(f'<a href="{u}">{t}</a>' for t, u in c["links"])
    got = "".join(f"<li><b>{n}</b><span>{d}</span></li>" for n, d in c["results"])
    src = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in c["sources"])
    back = "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in c["back"])
    i = c["id"]
    nav = "".join(f'<a href="#{i}-{s["code"].lower()}"><b><i>{s["code"]}</i>{STAGES[s["code"]][1]}</b></a>' for s in c["stages"])
    nav += f'<a href="#{i}-got"><b>결과</b></a><a href="#{i}-back"><b>한계와 개선점</b></a>'
    body = "".join(stage(c, s, n) for n, s in enumerate(c["stages"], 1))
    face = shot(c) + ('<p class="sub19">화면은 별도로 개발한 개인 앱입니다. 속도는 팀 서버에서 측정했습니다.</p>' if i=="gyeotnun" else "") + (f'<p class="aw"><b>{c["poster"]["award"]}</b><span>{c["poster"]["by"]}</span></p>' if c["poster"] else "")
    return f"""<main class="view story {i}" id="{i}" hidden>
  <div class="top"><div class="wrap"><div class="lead"><div><p class="nm">{c["name"]}</p><h1>{lines(c["headline"])}</h1><p class="res">{c["result"]}</p></div><div class="face">{face}</div></div>
    <dl class="facts">{facts}</dl><div class="direct">{plan_link(i)}<a href="#{i}-got">결과와 한계 ↓</a><a href="#{i}-arch">설계도 보기</a><a href="{c["links"][0][1]}">{c["links"][0][0]} ↗</a></div></div></div>
  <div class="rail"><div class="wrap"><a class="up" href="#{i if i in order else 'projects'}">{'사례 요약' if i in order else '대표작'}</a><nav class="toc" aria-label="프로젝트 목차">{nav}</nav></div></div>
  <div class="wrap">{wbs(c)}{shelf(i)}</div>
  {body}
  <section class="won" id="{i}-got"><div class="wrap"><p class="step">결과</p><h2>{c["got_title"]}</h2><ul class="got">{got}</ul>{"".join(f"<p>{x}</p>" for x in c["got"])}{proof(i,c)}</div></section>
  <section class="stage wrap" id="{i}-back"><p class="step"><b class="cd ko">한계와 개선점</b></p><div><h2>{c["back_title"]}</h2><div class="back">{back}</div>
    <div class="proof"><h3>직접 확인하기</h3><div class="btns">{links}</div><details><summary>근거가 된 기록</summary><ul>{src}</ul></details></div></div></section>
  <a class="next {nxt["id"]}" href="#{nxt["id"]}" data-view="{nxt["id"]}"><div class="wrap"><small>다음 프로젝트 · {nxt["name"]}</small><b>{lines(nxt["headline"])}</b></div></a>
</main>"""


def plan_link(key: str) -> str:
    return f'<a href="#{key}-brief" aria-label="{BY_ID[key]["name"]} 기획서 읽기"><svg viewBox="0 0 20 22" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true" width="16" height="17"><path d="M3 1.5h9l5 5V20H3zM12 2v5h5M6 11h8m-8 4h6"/></svg>기획서 읽기</a>'


READ = {
  'studio': ('교사용 수업 자료 제작 도구', 'AI가 만든 수업 자료가 열리지 않아 기획만 AI에 맡기고, 파일 조립과 실행 검사를 코드로 자동화했습니다.', '자료 16개씩을 검사해 찾은 문제 합계', '일반 AI','스튜디오','빈칸·글자 넘침 등 한 자료에서 여러 건 집계','과제별 검사표','Python · JavaScript'),
  'flu': ('독감 검사 양성률 예측 모델', '한 달 뒤 유행을 예측하려고 매 시즌이 시작되기 전 자료로만 세 모델을 학습시켜 오차를 비교했습니다.', '4주 뒤 양성률의 평균 절대 오차', '이번 주 값 유지','선택한 모델','과거 11시즌 · 예측 <b>511건</b> · %p는 두 비율의 차이','모델별 수치','Python · scikit-learn'),
  'gyeotnun': ('의심 문자 확인 서비스', '문자 요청이 몰리면 답이 늦어졌습니다. 서버가 AI의 답을 기다리는 동안 다른 요청도 처리하게 했습니다.', '동시 요청 3건 중 마지막 응답까지', '서버 변경 전','변경 후','팀 서버 시험 기록 · 세 응답 중 가장 긴 시간','시험 기록','FastAPI · PostgreSQL'),
}

def proof(i,c):
    if i=='aiieum':
        return '<a class="eproof" href="https://github.com/zln02/zln02.github.io/blob/main/sheets.py#L356-L368">현장 시험 요약 ↗</a>'
    if i=='school':
        return '<a class="eproof" href="https://github.com/zln02/noan-ai/blob/main/docs/ux/readability-2026-11.md#L10">안내 그림 점검 기록 ↗</a>'
    if i not in READ:
        return ''
    label=READ[i][-2]
    href=c['sources'][0][1]
    return f'<a class="eproof" href="{href}">{label} 보기 ↗</a>'

def brief_image(i,c):
    if i not in order: return shot(c)
    caption={'aiieum':'유료 제작 승인 절차를 나타낸 예시','studio':'요청 예시와 생성한 게임의 실제 화면','gyeotnun':'팀 서버 시험 · 문자 세 건 동시 요청'}[i]
    return '<div>'+scene(i,printmode=True)+'<p class="imgnote">'+caption+'</p></div>'

def project_brief(c: dict, no: int) -> str:
    i = c['id']
    d = PLANS[i]
    parts = ''.join(
        f'<section><h2><b>{code}</b>{stage[1]}</h2><p>{d[code.lower()]}</p></section>'
        for code,stage in STAGES.items()
    )
    links = ''.join(f'<a href="#{i}-{key}">{title}</a>' for key,_,title,_ in SHEETS)
    return f"""<main id="{i}-brief" class="view brief {i}" hidden>
    <div class="brief-tools"><a href="#plans">← 기획서 모음</a><a href="#{i}">프로젝트 상세</a><button type="button" data-print>인쇄 · PDF 저장</button></div>
    <article class="page">
      <header><a href="#{i}">{(FEATURES[i]['title'] if i in order else c['short'])}</a><span>프로젝트 기획서{'　/　0'+str(no) if no<=3 else ''}</span></header>
      <h1>{d['title']}</h1><p class="purpose">{d['goal']}</p>
      <div class="spec">{brief_image(i,c)}
        <dl><dt>대상</dt><dd>{d['user']}</dd><dt>맡은 일</dt><dd>{d['role']}</dd><dt>기간</dt><dd>{dict(c['facts'])['기간']}</dd></dl>
      </div>
      <div class="reasoning">{parts}</div>
      <div class="outcome"><h2>검증 결과</h2><div><p>{d['result']}</p>{proof(i,c)}</div></div>
      <p class="openq"><b>한계와 다음 검증</b>　{d['next']}</p>
      <footer><span>박진영　·　{(FEATURES[i]['title'] if i in order else c['short'])}</span><a href="#{i}">프로젝트 상세 보기 →</a></footer>
    </article>
    <nav aria-label="기획서 관련 자료" class="library-links"><h2>근거와 설계 자료</h2>{links}<a href="#{i}-got">결과와 한계</a></nav>
    </main>"""


def collection() -> str:
    items = ''
    for c in CASES:
        if c["id"] not in order:continue
        i = c['id']
        items += f"""<a class="book {i}" href="#{i}-brief">
          <div><img width="800" height="1100" loading="lazy" src="img/plan-{i}.webp" alt="{(FEATURES[i]['title'] if i in order else c['short']).replace('<span class=nb>', '').replace('</span>', '')} 기획서 미리보기"></div>
          <h2>{(FEATURES[i]['title'] if i in order else c['short'])} <span>↗</span></h2><p>{PLANS[i]['title']}</p></a>"""
    return f"""<main class="view wrap library" id="plans" hidden>
      <h1>프로젝트 기획서</h1><p>세 프로젝트의 문제 정의부터 검증 결과까지 한 쪽씩 정리했습니다. <a class="all-briefs" href="plans.pdf">기획서 3편 PDF 열기 ↗</a></p>
      <div class="shelf-grid">{items}</div></main>"""


def build() -> str:
    css = "\n".join((ROOT / name).read_text(encoding="utf-8") for name in ("site.css", "briefs.css","image.css","front.css"))
    js = (ROOT / "site.js").read_text(encoding="utf-8") + "\n" + (ROOT / "interact.js").read_text(encoding="utf-8")
    docs = collection() + "".join(project_brief(c,n) for n,c in enumerate(CASES,1))
    awards = "".join(f"<li><b>{a}</b><p>{t}<span>{by}</span></p><time>{y}</time></li>" for a, t, by, y in AWARDS)
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in ABOUT["facts"])
    stories = "".join(passage(k) for k in order)+"\n".join((article(c, CASES[(k+1)%3 if k<3 else (k+1)%len(CASES)]).replace('id="'+c['id']+'" hidden','id="'+c['id']+'-full" hidden',1) if k<3 else article(c, CASES[(k+1)%len(CASES)])) + "".join(sheet(c, n) for n in range(len(SHEETS))) for k, c in enumerate(CASES))
    return f"""<!DOCTYPE html>
<!-- build.py 가 만든 파일. 글은 content.py 에서 고친다. -->
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{HERO["page_title"]}</title>
<meta name="description" content="{HERO["description"]}">
<meta property="og:title" content="{HERO["page_title"]}">
<meta property="og:description" content="{HERO["description"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://zln02.github.io/">
<meta property="og:image" content="https://zln02.github.io/og.jpg?v=service22">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%231d46f0'/%3E%3Cpath d='M9 9h14l-9 7h9l-14 7' fill='none' stroke='%23fff' stroke-width='3' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/pretendard.woff2" as="font" type="font/woff2" crossorigin>
<style>
{css}</style>
</head>
<body data-at="home" data-old="{old_ids()}">
<a class="skip" href="#projects">프로젝트로 건너뛰기</a>
<header class="bar"><div class="wrap">
<a class="logo" href="#home" data-view="home" aria-label="박진영 포트폴리오 첫 화면"><svg width="29" height="27" viewBox="0 0 34 30" aria-hidden="true"><path d="M0 2h34l-8 7H0zm10 10h16l-9 7H1zm-2 10h26v7H0z" fill="#204dfe"/></svg>zln02</a>
<nav aria-label="메뉴"><a class="opt" href="#projects">프로젝트</a><a href="#plans">기획서</a><a class="opt2" href="#about">소개</a><a class="mail-direct" href="mailto:{ABOUT['mail']}">이메일</a><a href="https://github.com/zln02">GitHub ↗</a><a class="pdf" href="portfolio.pdf" aria-label="포트폴리오 PDF 열기"><span>포트폴리오 </span>PDF <svg width="16" height="16" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" fill="none" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg></a></nav></div></header>
<p class="lost" role="status" hidden>주소를 찾지 못해 가까운 화면을 열었습니다. <a href="#projects">프로젝트 보기</a></p>
{cover(ABOUT)}
{stories}
{docs}
<script>
{js}</script>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "index.html").write_text(build(), encoding="utf-8")
    print("만듦: index.html")
