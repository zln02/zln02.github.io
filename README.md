# AI 서비스 백엔드 개발자 포트폴리오

[사이트 열기](https://zln02.github.io/)　·　[프로젝트 7개](https://zln02.github.io/#work)　·　[기술과 경험](https://zln02.github.io/#s12)　·　[GitHub 프로필](https://github.com/zln02)

의심 문자 확인 서비스 **곁눈**에서 서버 개발·배포와 평가를 맡았습니다. 서버는 응답해도 AI가 질문을 만들지 못하는 경우가 있어 기본 질문으로 바뀐 비율을 추적했습니다. 그 비율이 절반을 넘으면 운영 기록에 경고를 남기도록 했습니다.

[서버 코드](https://github.com/zln02/gyeotnun/blob/main/api/main.py#L54-L67)　·　[경고 조건](https://github.com/zln02/gyeotnun/blob/main/api/routers/dialogue.py#L52-L71)　·　[운영 중 보완한 내용](https://zln02.github.io/#s9)

## 프로젝트별 담당 업무

프로젝트 제목을 누르면 실제 화면과 담당 범위, 검증 자료를 볼 수 있습니다.

| 프로젝트 | 담당 업무 | 확인할 자료 |
|---|---|---|
| [곁눈](https://zln02.github.io/#s6) | 6인 팀 · 서버 설계·배포·평가 | 앱 시연, [데이터 저장 절차](https://github.com/zln02/gyeotnun/blob/main/api/routers/checks.py#L143-L160), 평가 결과 |
| [학교 AI 업무 도우미](https://zln02.github.io/#s7) | 단독 기획·개발·운영 | [교사용 업무 안내 흐름](https://zln02.github.io/#s8), 글자 크기 점검 |
| [AI-이음](https://zln02.github.io/#s10) | 3인 팀 · 관광 영상 제작 단계 연결, 서버 운영, 시험 결과 분석 | [제작 화면](https://zln02.github.io/#s11), 참가자 시험과 팀 시험 구분 |
| [교사 스튜디오](https://zln02.github.io/#s5) | 단독 기획·개발 | 수업 게임과 슬라이드 시연 3종, [설치 방법](https://github.com/zln02/teacher-studio) |
| [Urban Immune](https://zln02.github.io/#s1) | 3인 팀 · 평가 기준 설계와 예측 방법 비교 | 팀원이 구현한 경보 규칙과 별도의 [예측 비교 결과](https://github.com/zln02/urban-immune-system/blob/main/analysis/outputs/clinical_validation_real.json) |
| [ThinQ Sentinel](https://zln02.github.io/#s2) | 5인 팀장 · 문제 정의·기술 설계·발표 | 팀원이 두 단계 제어를 구현한 시제품의 관리 화면 |
| [Quant Agent](https://zln02.github.io/#quant) | 단독 설계·개발·운영 후 종료 | [외부 AI 사용 한도 소진과 대응 기록](https://github.com/zln02/quant-agent/blob/main/docs/RETROSPECTIVE.md) |

## 사이트 구현

HTML과 CSS, 자바스크립트로 만든 정적 사이트입니다. 별도 빌드 과정 없이 GitHub Pages에서 제공합니다.

- 첫 화면의 서버 그림은 SVG로 만들었습니다. 외부 애니메이션 라이브러리를 요청하지 않습니다.
- 목록과 갤러리는 같은 프로젝트 데이터를 사용합니다. 기본 HTML의 `details`와 `summary`로 여러 프로젝트를 동시에 펼칠 수 있습니다.
- 기존 제출 서류에 연결된 주소를 유지했습니다. 자바스크립트가 켜져 있으면 해당 프로젝트를 자동으로 펼칩니다.
- 영상은 사용자가 선택할 때 재생합니다. 동작 줄이기 설정을 따르며 [모션을 끈 주소](https://zln02.github.io/?motion=off)로도 볼 수 있습니다.
- 프로젝트 목록의 역할과 상세 설명은 `index.html`에서 함께 관리합니다. 영상과 포스터는 같은 파일 이름을 사용하고 포스터 끝에 `_poster.jpg`를 붙입니다.

## 로컬 확인

```sh
python3 check_site.py
python3 -m http.server 8000 --bind 127.0.0.1
```

검사 스크립트는 공개 제한 문구와 참조 파일, 장면 식별자와 일부 숫자 누락을 확인합니다. 브라우저에서 기존 주소, 목록과 갤러리 전환, 키보드 탐색, 작은 화면의 가로 넘침과 동영상 재생을 따로 확인합니다.

[변경 기록](https://github.com/zln02/zln02.github.io/commits/main/)　·　[이전 릴리스](https://github.com/zln02/zln02.github.io/releases)
