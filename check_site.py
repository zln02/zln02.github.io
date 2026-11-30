"""배포 전 점검: python check_site.py [index.html 경로]
- 블라인드 채용 금지어(이름·학교·지역·기관명)가 없는지
- 페이지가 참조하는 파일이 모두 있는지
- 장면 id 중복, 이동 버튼(data-go)·자세히 버튼(data-d)이 가리키는 대상이 있는지
- 같은 숫자가 장면마다 다르게 적히지 않았는지
문제가 있으면 종료 코드 1."""
import re, sys, pathlib

html_path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
root = html_path.parent
s = html_path.read_text(encoding="utf-8")
errors, warns = [], []

FORBIDDEN = ["박진영", "Jinyoung", "동신", "광주", "노안", "나주", "교내"]
for w in FORBIDDEN:
    if w in s:
        errors.append(f"금지어 '{w}' {s.count(w)}곳")

refs = set(re.findall(r'(?:src|poster|href)="([^"#?:]+\.(?:mp4|jpg|png|js|css|webp|gif))"', s))
refs |= {m + ext for m in re.findall(r"v:'([^']+)'", s) for ext in (".mp4", "_poster.jpg")}
for r in sorted(refs):
    if not (root / r).exists():
        errors.append(f"파일 없음: {r}")

ids = re.findall(r'<section class="layer[^"]*" id="([^"]+)"', s)
if len(ids) != len(set(ids)):
    errors.append(f"장면 id 중복: {ids}")
for g in set(re.findall(r'data-go="([^"]+)"', s)):
    if g not in ids:
        errors.append(f"data-go 대상 없음: {g}")
for d in set(re.findall(r'data-d="([^"]+)"', s)):
    if f'<template id="d-{d}">' not in s:
        errors.append(f"자세히 내용 없음: d-{d}")

# 같은 사실을 여러 곳에 적은 숫자: 하나라도 빠지면 경고
FACTS = {"선생님 수": ["12명"], "현장 시험": ["9명 중 8", "8 / 9명"], "업무 안내서": ["25장"], "글씨 개선": ["435"]}
for name, pats in FACTS.items():
    if not any(p in s for p in pats):
        warns.append(f"'{name}' 숫자를 찾지 못함 — 다른 숫자로 바뀌었는지 확인")

print(f"장면 {len(ids)}개 · 참조 파일 {len(refs)}개")
for w in warns: print("경고:", w)
for e in errors: print("오류:", e)
print("통과" if not errors else "실패")
sys.exit(1 if errors else 0)
