"""공개 예시의 기대값을 표준 라이브러리만으로 다시 계산한다."""

import argparse
import csv
import json
import re
import sys
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(ok, label):
    if not ok:
        raise ValueError(label)


def check_survey(html, survey=None):
    blocks = re.findall(r'data-counts="([0-9,]+)"', html)
    require(len(blocks) == 1, "점수 분포 누락 또는 중복")
    counts = [int(n) for n in blocks[0].split(",")]
    require(len(counts) == 5, "1~5점 응답 수가 필요합니다")
    total = sum(score * n for score, n in enumerate(counts, start=1))
    size = sum(counts)
    require((size, total) == (84, 364), "안전 설문 건수 또는 합계 불일치")
    mean = total / size
    for name, value in (("gv", f"{mean:.2f}"), ("tv", f"{mean:.1f}")):
        require(re.search(fr'id="{name}"[^>]*value="{re.escape(value)}"', html),
                f"{name} 초기 표시값 불일치")
    if survey:
        with survey.open(encoding="utf-8-sig", newline="") as stream:
            pairs = [(int(r["안전"]), int(r["수업"])) for r in csv.DictReader(stream)]
        dist = Counter(a for a, _ in pairs)
        require(len(pairs) == size and [dist[k] for k in range(1, 6)] == counts,
                "합성 원자료와 안전 점수 분포 불일치")
        require(round(sum(b for _, b in pairs) / size, 2) == 4.2,
                "오류 예시로 사용한 수업 평균 불일치")
    label = "합성 CSV 대조" if survey else "페이지 집계만 확인"
    print(f"설문 {size}건 · {total}점 · 그래프 데이터 {mean:.2f} · 요약 {mean:.1f} ({label})")


def check_requests(replay):
    policy = replay["policy"]
    require(policy == {"minimum": 5, "window": 20, "threshold": 0.5}, "경고 기준 불일치")
    cases = replay["scenarios"]
    require({s["id"]: len(s["steps"]) for s in cases}
            == {"split": 8, "boundary": 6, "recovery": 9, "window": 23}
            and len(cases) == 4, "시나리오 누락 또는 요청 수 변경")
    checked = 0
    for case in cases:
        queues = {key: deque(maxlen=20) for key in ("global", "A", "B")}
        states = dict.fromkeys(queues, "warming")
        for pos, event in enumerate(case["steps"], 1):
            label = f"{case['id']} 요청 {pos}"
            require(type(event["fallback"]) is bool and event["worker"] in ("A", "B"),
                    f"{label} 입력 형식 오류")
            for key, window in queues.items():
                if key in ("global", event["worker"]):
                    window.append(event["fallback"])
                    was_alert = states[key] in ("alert", "holding")
                    if len(window) < 5:
                        states[key] = "warming"
                    elif 2 * sum(window) > len(window):
                        states[key] = "holding" if was_alert else "alert"
                    else:
                        states[key] = "recovered" if was_alert else "ok"
                actual = event["global"] if key == "global" else event["workers"][key]
                expected = {"count": len(window), "fallbacks": sum(window), "state": states[key]}
                require(actual == expected, f"{label} {key} 집계가 기대값 {expected}와 다릅니다")
                checked += 1
    print(f"경고 실험 {len(cases)}개 · 요청 {checked // 3}건 · 전체와 처리기별 상태 {checked}개 일치")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--survey", type=Path, help="교사 스튜디오의 survey-synthetic.csv 경로")
    args = parser.parse_args()
    check_survey((ROOT / "demo.html").read_text(encoding="utf-8"), args.survey)
    check_requests(json.loads((ROOT / "demo/quality-replay.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"검사 실패 — {exc}")
