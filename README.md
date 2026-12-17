# Python 기반 AI 서비스 개발자 · 박진영

[**포트폴리오**](https://zln02.github.io/)　·　[프로젝트 8개](https://zln02.github.io/#work)　·　[기술과 경험](https://zln02.github.io/#s12)　·　[GitHub 프로필](https://github.com/zln02)

- **AI가 질문을 못 만들 때 서버는 어떻게 알아차릴까?**　[곁눈 경고 실험](https://zln02.github.io/#replay)에서 요청을 나누거나 합쳐 세면서 경고가 달라지는 지점을 확인할 수 있습니다. [Python · SQLite](https://github.com/zln02/gyeotnun/tree/main/api/quality_replay)
- **영상 제작은 어디까지 자동화했을까?**　[AI-이음](https://zln02.github.io/#s10)에서 사람이 대본을 승인한 뒤 영상 생성과 편집을 잇는 과정, 현장 시험 결과를 보여 줍니다.
- **보고서의 숫자가 원자료와 다르면?**　교사 스튜디오에서 그래프와 결론을 각각 틀리게 만든 뒤 [검사기가 오류를 찾는지 확인](https://github.com/zln02/teacher-studio/blob/main/tools/test_report_integrity.py)합니다.

## 프로젝트별 담당 업무

먼저 곁눈, AI-이음, 교사 스튜디오, 학교 AI 업무 도우미를 보여 줍니다. **전체**에서 프로젝트 8개를, **보관**에서 ThinQ Sentinel, Quant Agent, AI Workflow Lab을 볼 수 있습니다. 기존 프로젝트 주소로 접속하면 해당 항목이 열립니다.

| 프로젝트 | 담당 업무 | 확인할 자료 |
|---|---|---|
| [곁눈](https://zln02.github.io/#s6) | 6인 팀 · 서버 설계·배포·평가 | 앱 시연, [데이터 저장 절차](https://github.com/zln02/gyeotnun/blob/main/api/routers/checks.py#L143-L160), 평가 결과 |
| [AI-이음](https://zln02.github.io/#s10) | 3인 팀 · 관광 영상 제작 단계 연결, 서버 운영, 시험 결과 분석 | [제작 화면](https://zln02.github.io/#s11), 참가자 시험과 팀 시험 구분 |
| [교사 스튜디오](https://zln02.github.io/#s5) | 단독 기획·개발 | 수업 게임과 슬라이드 시연 3종, [설치 방법](https://github.com/zln02/teacher-studio) |
| [학교 AI 업무 도우미](https://zln02.github.io/#s7) | 단독 기획·개발·운영 | [교사용 업무 안내 흐름](https://zln02.github.io/#s8), 글자 크기 점검 |
| [Urban Immune](https://zln02.github.io/#s1) | 3인 팀 · 평가 기준 설계와 예측 방법 비교 | 팀원이 구현한 경보 규칙과 별도의 [예측 비교 결과](https://github.com/zln02/urban-immune-system/blob/main/analysis/outputs/clinical_validation_real.json) |
| [ThinQ Sentinel](https://zln02.github.io/#s2) | 5인 팀장 · 문제 정의·기술 설계·발표 | 팀원이 두 단계 제어를 구현한 시제품의 관리 화면 |
| [Quant Agent](https://zln02.github.io/#quant) | 단독 설계·개발·운영 후 종료 | 운영 중단 원인과 개선 내용 · 소스 비공개 |
| [AI Workflow Lab](https://zln02.github.io/#lab) | 실습 화면, 서버, 이력 저장·조회 구현 | [코드와 로컬 실행 조건](https://github.com/zln02/AI-Workflow-Lab) |

## 사이트 구현

HTML과 CSS, 자바스크립트로 만든 정적 사이트입니다. 별도 빌드 과정 없이 GitHub Pages에서 제공합니다.

- 첫 화면은 [합성 요청의 계산 결과](quality-replay.json)를 읽어 선택한 단계의 건수와 경고 상태를 보여 줍니다. 실제 서버나 외부 AI를 호출하지 않습니다.
- 분야별로 프로젝트를 골라 볼 수 있습니다. 목록과 갤러리는 같은 프로젝트 데이터를 사용합니다. 기본 HTML의 `details`와 `summary`로 여러 프로젝트를 동시에 펼칠 수 있습니다.
- 기존 제출 서류에 연결된 주소를 유지했습니다. 자바스크립트가 켜져 있으면 해당 프로젝트를 자동으로 펼칩니다.
- 영상은 사용자가 선택할 때 재생합니다. 동작 줄이기 설정을 따르며 [모션을 끈 주소](https://zln02.github.io/?motion=off)로도 볼 수 있습니다.
- 프로젝트 목록의 역할과 상세 설명은 `index.html`에서 함께 관리합니다. 영상과 포스터는 같은 파일 이름을 사용하고 포스터 끝에 `_poster.jpg`를 붙입니다.

## 실험 데이터 갱신

두 저장소를 이웃 폴더에 내려받은 뒤 곁눈 저장소의 `api` 폴더에서 다음 명령을 실행합니다. 변경한 결과를 확인한 후 배포합니다.

```sh
python3.11 -m unittest discover -s quality_replay/tests
python3.11 -m quality_replay > ../../zln02.github.io/quality-replay.json
```

## 로컬 확인

```sh
python3 check_site.py
python3 -m http.server 8000 --bind 127.0.0.1
```

검사 스크립트는 공개 제한 문구와 참조 파일, 장면 식별자와 일부 숫자 누락을 확인합니다. 브라우저에서 기존 주소, 목록과 갤러리 전환, 키보드 탐색, 작은 화면의 가로 넘침과 동영상 재생을 따로 확인합니다.

[변경 기록](https://github.com/zln02/zln02.github.io/commits/main/)
