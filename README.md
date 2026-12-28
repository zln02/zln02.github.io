# 박진영 · AI 서비스 개발자

LLM 에이전트와 Python 백엔드를 개발합니다. 프로젝트마다 직접 한 일을 문제, 한 일, 결과, 근거로 정리했습니다.

[**포트폴리오**](https://zln02.github.io/) · [PDF 7쪽](https://zln02.github.io/portfolio.pdf) · [시연 모음](https://zln02.github.io/demo.html)

| 프로젝트 | 직접 한 일 | 결과 |
|---|---|---|
| [수업 자료 제작 AI 에이전트](https://zln02.github.io/#studio) (교사 스튜디오, 개인) | LLM은 기획서만 작성하고 조립과 검사는 코드로 처리 | 자동 점검 오류 21 → 9건 |
| [의심 문자 확인 서비스](https://zln02.github.io/#gyeotnun) (곁눈, 6인 팀) | 백엔드, 데이터베이스, 배포, 평가 | 3건 동시 요청의 마지막 응답 14.77 → 5.46초 |
| [관광 홍보 영상 제작 서비스](https://zln02.github.io/#aiieum) (AI-이음, 3인 팀) | AI 파이프라인, 서버 운영, 결과 분석 | 현장 시험 참가자 9명 중 8명 영상 완성 |

## 사이트 고치기

글은 `src/projects.py`, 화면은 `src/build.py`와 `src/site.css`에서 고칩니다. 프로젝트 하나가 한 페이지입니다.

| 폴더 | 내용 |
|---|---|
| `src/` | 사이트의 글과 화면을 만드는 코드 |
| `shots/` | 프로젝트 화면 |
| `img/portfolio/`, `plans.pdf` | 다른 저장소와 프로필에서 쓰는 그림과 기획서 |
| `demo.html`, `demo/` | 직접 눌러 보는 시연과 영상 |
| `tests/` | 글, 링크, 화면 검사 |

```sh
python3 src/build.py                              # index.html
python3 src/font.py PretendardVariable.woff2      # 새 글자가 들어갔을 때만
NODE_PATH=$(npm root -g) node src/pdf.cjs         # portfolio.pdf
python3 tests/check_site.py && python3 tests/verify_examples.py
NODE_PATH=$(npm root -g) node tests/home.cjs
```

예전 서류에 적힌 주소(`#studio-brief`, `#s7` 등)는 해당 프로젝트나 시연 모음으로 이어집니다. 글꼴은 [Pretendard](https://github.com/orioncactus/pretendard)(SIL OFL 1.1)에서 쓰는 글자만 담았습니다.
