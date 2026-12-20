# AI 서비스 풀스택 개발 포트폴리오

[**사이트 열기**](https://zln02.github.io/)　·　[기술별 구현 코드](https://zln02.github.io/#s12)　·　[GitHub 프로필](https://github.com/zln02)

브라우저에서 예시 값을 바꾸고, 저장소의 검증 코드로 기대값을 다시 계산할 수 있습니다. HTML, CSS, JavaScript로 만든 정적 사이트입니다. 두 실험은 합성 자료만 사용하며 방문자의 입력을 서버로 보내지 않습니다.

## 직접 확인하는 두 가지 문제

| 화면 | 해 볼 일 | 원본 |
| --- | --- | --- |
| [교사 스튜디오 · 보고서 검사](https://zln02.github.io/#report) | 안전 점수 대신 수업 평균인 4.2점을 넣어 보세요. 84건의 합계 364점을 기준으로 그래프 데이터 4.33점과 요약 4.3점을 각각 검사합니다. | [합성 설문](https://github.com/zln02/teacher-studio/blob/main/skills/teacher-data/assets/sample-data/survey-synthetic.csv) · [Python 테스트](https://github.com/zln02/teacher-studio/blob/main/tools/test_report_integrity.py) |
| [곁눈 · 경고 실험](https://zln02.github.io/#replay) | 분산 처리에서 네 번째 요청과 다섯 번째 요청을 비교해 보세요. 합치면 경고가 뜨지만 각 처리기는 표본이 부족합니다. | [Python과 SQLite](https://github.com/zln02/gyeotnun/tree/main/api/quality_replay) · [기존 함수와 대조](https://github.com/zln02/gyeotnun/blob/main/api/tools/compare_quality_replay.py) |

보고서 화면은 점수별 응답 수를 읽어 브라우저에서 평균을 계산합니다. 경고 실험은 [미리 계산한 결과](quality-replay.json)를 재생합니다. 두 검사 사례는 2026년 12월 Codex와 함께 추가했습니다.

## 개발 기록

- [학교 업무 안내](https://zln02.github.io/#s8)와 [교사 스튜디오](https://zln02.github.io/#s5)는 각각 단독 개발한 업무 검색 사이트와 수업 자료 제작 도구입니다.
- [AI-이음](https://zln02.github.io/#s10)은 3인 팀의 영상 제작 사례입니다. 담당한 서버 연결 과정과 팀의 시험 제작 예시를 구분했습니다. 서버 소스는 비공개입니다.
- [곁눈](https://zln02.github.io/#s6)은 6인 팀의 의심 문자 확인 서비스입니다. 서버, 데이터베이스, 배포와 평가를 담당했습니다. 당시 서버 운영은 종료했고 원래 앱 화면은 팀원 작업입니다. 이후 Codex의 도움을 받아 [기기에서 문자를 확인하는 웹앱](https://zln02.github.io/gyeotnun/)을 구현했습니다. [새 합성 문장 검사와 사진 인식의 한계](https://zln02.github.io/gyeotnun/showcase.html#test)를 별도로 기록했습니다.

## 로컬 검증

저장소 루트에서 Python 3으로 실행합니다. 아래 두 검사에는 별도 패키지나 외부 API 키가 필요하지 않습니다.

```sh
python3 check_site.py
python3 verify_examples.py
python3 -m http.server 8000 --bind 127.0.0.1
```

- `check_site.py`는 제출 서류의 기존 주소, 참조 파일, 공개 제한 문구, 경고 기준을 확인합니다.
- `verify_examples.py`는 페이지의 설문 분포와 초깃값을 대조하고 네 가지 시나리오에서 요청 46건을 순서대로 집계합니다. 전체와 각 처리기의 상태 138개를 JSON과 비교합니다.
- 합성 설문 원본까지 확인하려면 위 표의 CSV를 내려받아 `python3 verify_examples.py --survey /path/to/survey-synthetic.csv`로 실행합니다.
- [로컬 화면](http://127.0.0.1:8000/)에서 두 실험의 입력 변경, 목록 전환, 뒤로 가기, 키보드 이동, 수동 영상 재생과 [모션 끄기](https://zln02.github.io/?motion=off)를 점검합니다.

### 브라우저에서 자동 검사

Node.js와 Playwright가 있는 환경에서 실행합니다. 테스트 전용 서버는 임시 포트로 내 컴퓨터에서만 열리고, 외부 요청과 실제 클립보드 쓰기는 차단하거나 모의 처리합니다.

```sh
# Playwright가 없는 경우에만 개발 환경에서 준비합니다.
npm install --no-save --package-lock=false playwright
npx playwright install chromium

node tests/browser.cjs
```

설치된 Chrome을 사용하려면 macOS와 Linux에서는 `CHROME_CHANNEL=chrome node tests/browser.cjs`로 실행합니다. 화면 너비 14종에서 가로 넘침과 링크 위치를 검사하고, 직접 입력, 키보드 이동, 경고 상태 변경, 영상 재생, 이전 지원 서류의 주소를 점검합니다. 실제 기기에서의 가독성 및 네트워크 성능은 별도 확인이 필요합니다.

## 경고 실험 자료 갱신

곁눈과 이 저장소를 나란히 내려받고 곁눈의 `api` 디렉터리에서 실행합니다.

```sh
python3.11 -m unittest discover -s quality_replay/tests
python3.11 -m quality_replay > ../../zln02.github.io/quality-replay.json
```

갱신 후 이 저장소에서 두 검사를 다시 실행합니다.
