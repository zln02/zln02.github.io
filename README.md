# AI 서비스 풀스택 개발 포트폴리오

[**사이트 열기**](https://zln02.github.io/)　·　[기술별 구현 코드](https://zln02.github.io/#s12)　·　[GitHub 프로필](https://github.com/zln02)

학생이 그림과 움직임을 입력하면 외부 AI가 5초 영상을 만드는 웹 도구를 개발했습니다. [교사 시험용 그림과 영상 비교](https://zln02.github.io/#art)에서 입력과 결과를 함께 볼 수 있습니다. 미술 수업 기록에서 영상 69건의 생성과 저장을 확인했습니다. 공개 저장소에는 시연 재생 코드가 포함됩니다.

브라우저에서 예시 값을 바꾸고, 저장소의 검증 코드로 기대값을 다시 계산할 수 있습니다. HTML, CSS, JavaScript로 만든 정적 사이트입니다. 두 실험은 합성 자료만 사용하며 방문자의 입력을 서버로 보내지 않습니다.

## 직접 확인하는 두 가지 문제

| 화면 | 해 볼 일 | 원본 |
| --- | --- | --- |
| [교사 스튜디오 · 보고서 검사](https://zln02.github.io/#report) | 안전 점수 대신 수업 평균인 4.2점을 넣어 보세요. 84건의 합계 364점을 기준으로 그래프 데이터 4.33점과 요약 4.3점을 각각 검사합니다. | [합성 설문](https://github.com/zln02/teacher-studio/blob/main/skills/teacher-data/assets/sample-data/survey-synthetic.csv) · [Python 테스트](https://github.com/zln02/teacher-studio/blob/main/tools/test_report_integrity.py) |
| [곁눈 · 경고 실험](https://zln02.github.io/#replay) | 분산 처리에서 네 번째 요청과 다섯 번째 요청을 비교해 보세요. 합치면 경고가 뜨지만 각 처리기는 표본이 부족합니다. | [Python과 SQLite](https://github.com/zln02/gyeotnun/tree/main/api/quality_replay) · [기존 함수와 대조](https://github.com/zln02/gyeotnun/blob/main/api/tools/compare_quality_replay.py) |

보고서 화면은 점수별 응답 수를 읽어 브라우저에서 평균을 계산합니다. 경고 실험은 [미리 계산한 결과](quality-replay.json)를 재생합니다. 두 검사 사례는 2026년 12월 Codex와 함께 추가했습니다.

## 개발 기록

[미술·퀴즈 시연 전체 보기](https://zln02.github.io/#s7) · [학 그림과 실제 생성 영상 비교](pair.mp4) · [퀴즈 문항 편집과 출제](host.mp4)

입력 과정은 시연용으로 재현했고, 영상은 교사 시험 때의 보관본입니다. 수업 집계에서는 시험일을 제외했습니다. 퀴즈는 가상 참가자로 시연했습니다.

- [**미술 수업용 AI 영상 도구**](https://zln02.github.io/#art)에서 원본과 수정본 선택, 외부 AI 생성 요청, 상태 조회와 MP4 저장을 구현했습니다. 미술 수업 6차시의 실제 생성 건수를 결과보고서 작성 기록과 대조했습니다. 157건 중 152건이 완료됐고 이미지 83건과 영상 69건이 보관됐습니다. 집계 당시 나머지 이미지 5건은 대기 3건과 실패 2건이었습니다.
- [**행사 퀴즈쇼**](https://zln02.github.io/#s8)에서 진행자용 문항 편집과 규칙 설정, 참가자용 정답 해설과 채점을 구현했습니다. 가상 참가자로 새 OX 문항의 10초 제한과 과학 문제의 20초 제한을 각각 확인했습니다.
- **배포 전 검증**에서 그림을 다시 선택했을 때 이전 결과가 남는 문제와 퀴즈 백업에 관리 설정이 섞이는 문제를 재현했습니다. 수정 사본에서 지연 응답 처리와 기본 문항 386개 이전을 확인했습니다.
- [교사 스튜디오](https://zln02.github.io/#s5)는 퀴즈, 발표 자료, 보고서 등 수업 자료를 제작하는 도구 모음입니다.
- [AI-이음](https://zln02.github.io/#s10)은 3인 팀의 영상 제작 사례입니다. 담당한 서버 연결 과정과 팀의 시험 제작 예시를 구분했습니다. 서버 소스는 비공개입니다.
- [곁눈](https://zln02.github.io/#s6)은 6인 팀의 의심 문자 확인 서비스입니다. 서버, 데이터베이스, 배포와 평가를 담당했습니다. 당시 서버 운영은 종료했고 원래 앱 화면은 팀원 작업입니다. 이후 Codex의 도움을 받아 [기기에서 문자를 확인하는 웹앱](https://zln02.github.io/gyeotnun/)을 구현했습니다. [문자와 이미지 시험 결과](https://github.com/zln02/gyeotnun/tree/main/web/eval)와 [연락처 변경 감지 실험](https://github.com/zln02/gyeotnun-engine)을 구분해 기록했습니다.

## 로컬 검증

저장소 루트에서 Python 3으로 실행합니다. 아래 두 검사에는 별도 패키지나 외부 API 키가 필요하지 않습니다.

```sh
python3 check_site.py
python3 verify_examples.py
python3 -m http.server 8000 --bind 127.0.0.1
```

- `check_site.py`는 제출 서류의 기존 주소, 참조 파일, 공개 제한 문구, 경고 기준을 확인합니다.
- 추가로 가릴 단어는 `PORTFOLIO_PRIVATE_WORDS` 환경 변수에 줄바꿈으로 구분해서 전달합니다. 값은 저장소에 넣지 않습니다.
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
