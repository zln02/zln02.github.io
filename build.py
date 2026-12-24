"""포트폴리오 첫 화면(index.html)을 만든다. 글은 content.py, 모양은 site.css, 뼈대는 이 파일에 있다.

    python3 build.py
"""

import json
from pathlib import Path

from content import ABOUT, AWARDS, CASES, HERO, STAGES

ROOT = Path(__file__).resolve().parent
BY_ID = {c["id"]: c for c in CASES}


def pic(name: str, w: int, h: int, alt: str = "") -> str:
    return f'<img src="img/{name}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'


# 같은 모델에서 '교사 스튜디오를 쓴 점수 - 쓰지 않은 점수' (5점 만점, 2026-11-20 평가)
SCORES = [("가정통신문", 1.38), ("처음 보는 부탁", 1.0), ("복습 게임", 0.62), ("홍보 발표자료", 0.25),
          ("수학 프로그램", -0.25), ("수업 발표자료", -0.38), ("공공 발표자료", -0.38), ("안내문 PDF", -0.5)]  # fmt: skip


def scores() -> str:
    rows = "".join(
        f'<li class="{"win" if s > 0 else "lose"}"><span>{name}</span><div><i style="{"left" if s > 0 else "right"}:50%;width:{abs(s) / 1.5 * 50:.1f}%"></i></div><b>{s:+.2f}</b></li>'
        for name, s in SCORES
    )
    return f'<div class="fig"><p class="cap">과제마다 내 도구를 쓴 점수에서 쓰지 않은 점수를 뺀 값</p><ul class="score">{rows}</ul></div>'


def forecast() -> str:
    """독감 실제 값(면)과 4주 전에 한 예측(선). 자료는 예보 저장소의 채점 기록이다."""
    rows = json.loads((ROOT / "data/flu-line.json").read_text(encoding="utf-8"))["rows"]
    top, n = 70, len(rows) - 1
    line = [" ".join(f"{k / n * 1000:.1f},{300 - r[col] / top * 300:.1f}" for k, r in enumerate(rows)) for col in (1, 2)]
    winters = "".join(
        f'<span style="left:{next(k for k, r in enumerate(rows) if r[0] >= f"{y}-12-15" or k == n) / n * 100:.1f}%">{y}년<br>겨울</span>' for y in (2023, 2024, 2025)
    )
    return f"""<div class="fc" role="img" aria-label="2023년 7월부터 2026년 12월까지 매주 독감 양성률. 4주 전에 한 예측이 실제 값의 오르내림을 따라간다. 2024년 겨울의 가장 높은 봉우리는 예측이 더 낮았다.">
      <p class="fk"><span class="k1">실제</span><span class="k2">4주 전에 한 예측</span></p>
      <div class="fp"><svg viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,300 {line[0]} 1000,300"/><polyline points="{line[1]}" vector-effect="non-scaling-stroke"/></svg></div>
      <p class="fx" aria-hidden="true">{winters}</p></div>"""


def shot(c: dict) -> str:
    """첫 화면 카드에 넣는 실제 화면."""
    i = c["id"]
    if i == "school":
        return f'<div class="scr">{pic("school", 700, 970, "업무 안내서 첫 화면. 오늘은 어떤 일을 도와드릴까요라고 묻고, 받고 싶은 결과를 고르게 한다")}</div>'
    if i == "gyeotnun":
        return f'<div class="ph">{pic("gyeotnun-1", 585, 1200, "받은 문자를 붙여 넣는 첫 화면")}{pic("gyeotnun-2", 585, 1200, "문자 속 주소를 누르지 말라고 알려 주는 화면")}</div>'
    if i == "sentinel":
        return pic("ward", 1400, 775, "병실 네 곳의 기기와 간호사 자리를 위에서 본 그림")
    if i == "flu":
        return forecast()
    if i == "aiieum":
        return pic("aiieum", 560, 1175, "서비스로 만든 짧은 관광 영상이 휴대전화에 떠 있는 모습")
    return f'<div class="gm">{pic("game-1", 1120, 630, "독도 퀴즈쇼 첫 화면")}{pic("game-2", 1120, 630, "물질을 나누는 로봇 공장 게임")}{pic("game-3", 1120, 630, "거북선 방탈출 게임")}</div>'


def poster(p: dict) -> str:
    """대회 포스터와 받은 상. 포스터는 주최 기관의 것이라 자르거나 고치지 않는다."""
    return f"""<div class="v-po"><img src="{p["img"]}" width="{p["w"]}" height="{p["h"]}" alt="{p["alt"]}"><p><b>{p["award"]}</b><span>{p["by"]}</span></p></div>"""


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
    return f"""<a class="case {c["id"]}{"" if c["poster"] else " wide"}" href="#{c["id"]}" data-view="{c["id"]}">
      <div class="txt"><p class="nm"><span>{c["name"]}</span>{won}</p><h3>{lines(c["headline"])}</h3><p class="res">{c["result"]}</p><span class="more">만든 과정 보기</span></div>
      <div class="pic">{shot(c)}</div></a>"""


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
    return f'<div class="pk"><p class="pkh"><span>고른 것과 <del>버린 것</del></span><span>이유</span></p><ul class="picks">{out}</ul></div>'


def wbs(c: dict) -> str:
    """한눈에 보는 과정. 줄을 누르면 그 단계로 내려간다."""
    rows = ""
    for s in c["stages"]:
        bars = s["bar"] if isinstance(s["bar"], list) else [s["bar"]]
        track = "".join(f'<i style="left:{a}%;width:{b - a}%"></i>' for a, b in bars)
        rows += f'<li><a href="#{c["id"]}-{s["code"].lower()}"><b class="cd">{s["code"]}</b><span class="g">{s["gist"]}<small>{STAGES[s["code"]][1]}</small></span><span class="trk" aria-hidden="true">{track}</span></a></li>'
    a, z = c["span"]
    return f'<section class="wbs" aria-label="한눈에 보는 과정"><div class="wh"><h2>한눈에 보는 과정</h2><p><span>{a}</span><span>{z}</span></p></div><ol>{rows}</ol></section>'


def shots(rows: list) -> str:
    out = "".join(f"<li>{pic(n, w, h)}<p>{t}</p></li>" for n, w, h, t in rows)
    tall = rows[0][2] > rows[0][1]  # 휴대전화 화면은 좁은 화면에서 옆으로 넘겨 본다
    return f'<ul class="shots n{len(rows)}{" tall" if tall else ""}"{' tabindex="0"' if tall else ""}>{out}</ul>'


def stage(c: dict, s: dict, no: int) -> str:
    code, question = s["code"], STAGES[s["code"]][1]
    flow = "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in s.get("flow", []))
    html = tasks(s["tasks"], no) if "tasks" in s else ""
    html += f'<ol class="flow n{len(s["flow"])}">{flow}</ol>' if flow else ""
    html += shots(s["shots"]) if "shots" in s else ""
    html += picks(s["picks"]) if "picks" in s else ""
    html += {"scores": scores, "forecast": lambda: f'<div class="fig"><p class="cap">검사받은 100명 중 독감인 사람</p>{forecast()}</div>'}[s["extra"]]() if "extra" in s else ""
    html += evidence(s["data"]) if "data" in s else ""
    return f'<section id="{c["id"]}-{code.lower()}" class="stage wrap"><p class="step"><b class="cd">{code}</b><span>{question}</span></p><div><h2>{s["title"]}</h2>{html}</div></section>'


def article(c: dict, nxt: dict) -> str:
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["facts"])
    links = "".join(f'<a href="{u}">{t}</a>' for t, u in c["links"])
    got = "".join(f"<li><b>{n}</b><span>{d}</span></li>" for n, d in c["results"])
    src = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in c["sources"])
    back = "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in c["back"])
    i = c["id"]
    nav = "".join(f'<a href="#{i}-{s["code"].lower()}"><b>{s["code"]}</b><span>{STAGES[s["code"]][1]}</span></a>' for s in c["stages"])
    nav += f'<a href="#{i}-got"><b>달라진 것</b></a><a href="#{i}-back"><b>고칠 점</b></a>'
    body = "".join(stage(c, s, n) for n, s in enumerate(c["stages"], 1))
    face = poster(c["poster"]) if c["poster"] else shot(c)
    return f"""<main class="view story {i}" id="{i}" hidden>
  <div class="top"><div class="wrap"><div class="lead"><div><p class="nm">{c["name"]}</p><h1>{lines(c["headline"])}</h1><p class="res">{c["result"]}</p></div><div class="face">{face}</div></div>
    <dl class="facts">{facts}</dl></div></div>
  <div class="rail"><div class="wrap"><a class="up" href="#projects" data-view="home">모든 프로젝트</a><nav class="toc" aria-label="이 이야기의 순서">{nav}</nav></div></div>
  <div class="wrap">{wbs(c)}</div>
  {body}
  <section class="won" id="{i}-got"><div class="wrap"><p class="step">달라진 것</p><h2>{c["got_title"]}</h2><ul class="got">{got}</ul>{"".join(f"<p>{x}</p>" for x in c["got"])}</div></section>
  <section class="stage wrap" id="{i}-back"><p class="step"><b class="cd ko">고칠 점</b></p><div><h2>{c["back_title"]}</h2><div class="back">{back}</div>
    <div class="proof"><h3>직접 확인하기</h3><div class="btns">{links}</div><details><summary>근거가 된 기록</summary><ul>{src}</ul></details></div></div></section>
  <a class="next {nxt["id"]}" href="#{nxt["id"]}" data-view="{nxt["id"]}"><div class="wrap"><small>다음 이야기 · {nxt["name"]}</small><b>{lines(nxt["headline"])}</b></div></a>
</main>"""


def wall() -> str:
    """대회 포스터 네 장. 한 줄 안에서 높이가 같아지도록 가로세로 비율만큼 폭을 나눈다."""
    out = ""
    for row in HERO["wall"]:
        items = ""
        for i in row:
            c, p = BY_ID[i], BY_ID[i]["poster"]
            items += f'<li style="flex-grow:{p["w"] / p["h"]:.3f}"><a href="#{i}"><img src="{p["img"]}" width="{p["w"]}" height="{p["h"]}" alt="{p["alt"]}"><span><b>{p["award"]}</b> {c["short"]}</span></a></li>'
        out += f"<ul>{items}</ul>"
    return f'<div class="wall">{out}</div>'


def build() -> str:
    css = (ROOT / "site.css").read_text(encoding="utf-8")
    js = (ROOT / "site.js").read_text(encoding="utf-8")
    steps = "".join(f'<li><a href="#{i}-{code.lower()}"><b class="cd">{code}</b><h3>{what}</h3><p>{eg}</p><small>{name}</small></a></li>' for code, what, i, eg, name in HERO["steps"])
    cards = "".join(card(c) for c in CASES)
    awards = "".join(f"<li><b>{t}</b><span>{d}</span><time>{y}</time></li>" for y, t, d in AWARDS)
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in ABOUT["facts"])
    stories = "\n".join(article(c, CASES[(k + 1) % len(CASES)]) for k, c in enumerate(CASES))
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
<meta property="og:image" content="https://zln02.github.io/og.jpg">
<meta name="theme-color" content="#1d46f0">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%231d46f0'/%3E%3Cpath d='M9 9h14l-9 7h9l-14 7' fill='none' stroke='%23fff' stroke-width='3' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/pretendard.woff2" as="font" type="font/woff2" crossorigin>
<style>
{css}</style>
</head>
<body data-at="home">
<a class="skip" href="#projects">프로젝트로 건너뛰기</a>
<header class="bar"><div class="wrap"><a class="logo" href="#home" data-view="home">zln02</a><nav aria-label="메뉴"><a href="#projects" data-view="home" data-to="projects">프로젝트</a><a href="#about" data-view="home" data-to="about">소개</a><a class="opt" href="https://github.com/zln02">GitHub</a><a href="#contact" data-view="home" data-to="contact">연락하기</a></nav></div></header>
<main class="view" id="home">
  <section class="hero"><div class="wrap"><div class="say"><h1>{HERO["title"]}</h1><p>{HERO["text"]}</p><a class="btn" href="#projects" data-view="home" data-to="projects">프로젝트 여섯 개 보기</a></div>
    {wall()}</div></section>
  <section class="path wrap"><h2>{HERO["steps_title"]}</h2><ol class="steps">{steps}</ol></section>
  <section class="wrap" id="projects"><h2 class="sr">프로젝트</h2><div class="grid">{cards}</div></section>
  <section class="wrap about" id="about"><div><h2>{ABOUT["title"]}</h2>{"".join(f"<p>{x}</p>" for x in ABOUT["text"])}<dl class="mini">{facts}</dl></div>
    <div><h2>수상</h2><ul class="awards">{awards}</ul></div></section>
  <section class="contact" id="contact"><div class="wrap"><h2>{ABOUT["contact"]}</h2><a class="mail" href="mailto:{ABOUT["mail"]}">{ABOUT["mail"]}</a><div class="btns"><a href="https://github.com/zln02">GitHub</a><a href="demo.html">이전 시연 모음</a></div></div></section>
</main>
{stories}
<script>
{js}</script>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "index.html").write_text(build(), encoding="utf-8")
    print("만듦: index.html")
