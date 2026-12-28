# zln02 포트폴리오

[**사이트 열기**](https://zln02.github.io/)

LLM 에이전트, Python 백엔드, 시계열 예측 프로젝트 여섯 개를 문제 정의, 사용자 조사, 구현, 평가 순서로 정리한 포트폴리오입니다.

| 단계 | 내용 |
| --- | --- |
| BX 브랜드 경험 | 문제 정의 |
| CX 고객 경험 | 사용자 조사 |
| DX 디지털 전환 | 설계와 구현. 채택한 방법과 제외한 방법 |
| AX AI 전환 | AI 적용과 평가 |

[학교 AI 안내](https://zln02.github.io/#school) · [의심 문자 확인 서비스, 곁눈](https://zln02.github.io/#gyeotnun) · [병실 공기 관리](https://zln02.github.io/#sentinel) · [독감 4주 예보](https://zln02.github.io/#flu) · [관광 홍보 영상 제작 서비스, AI-이음](https://zln02.github.io/#aiieum) · [수업 자료 제작 AI 에이전트, 교사 스튜디오](https://zln02.github.io/#studio)

불나방클럽처럼 진행 중인 서브 프로젝트는 첫 화면 아래쪽에 따로 두었습니다.

프로젝트마다 눌러서 들어가는 자료가 다섯 장씩 있습니다. 문제 정의서, 페르소나와 페인포인트, 고객 여정 지도, 시스템 아키텍처, 평가와 위험입니다. 설문이나 기록으로 확인한 것과 가정을 나눠 적었습니다.

## 고치는 방법

프로젝트 글은 `content.py`, 자세한 자료는 `sheets.py`, 뼈대는 `build.py`, 모양은 `site.css`, 움직임은 `site.js`에 있습니다. 고친 뒤 아래를 실행합니다. Python 3만 있으면 됩니다.

```sh
python3 build.py        # index.html 다시 만들기
python3 check_site.py   # 링크, 파일, 근거, 공개하면 안 되는 말 검사
python3 -m http.server 8000 --bind 127.0.0.1
```

- `demo.html`은 직접 만져 보는 시연 모음입니다. 예전 서류에 적힌 주소(`/#s7` 등)도 이곳이나 새 자리로 이어집니다.
- `verify_examples.py`와 `tests/browser.cjs`는 시연 모음의 계산과 동작을 검사합니다.
- 글꼴은 [Pretendard](https://github.com/orioncactus/pretendard)(SIL OFL 1.1)에서 쓰는 글자만 담았습니다. 글에 새 글자를 쓰면 글꼴도 다시 만들어야 합니다.
- `img/award-*.webp`는 참가한 대회의 포스터를 같은 크기의 정사각형으로 맞춘 것입니다. 글과 그림은 바꾸지 않았습니다. 저작권은 각 주최 기관에 있습니다.
- 상 이름은 `award()` 한 곳에서 만듭니다. 어느 화면에서나 크기와 자리가 같습니다.
- `clip/`은 실제 화면을 녹화한 짧은 영상입니다. 보이면 한 번 재생하고 멈춥니다. 움직임을 줄이도록 설정한 컴퓨터에서는 단추를 눌러야 재생됩니다.
- `data/flu-line.json`은 독감 그래프의 값입니다. [예보 저장소](https://github.com/zln02/urban-immune-system)의 채점 기록에서 옮겼습니다.
