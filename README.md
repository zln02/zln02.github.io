# 박진영 · AI 서비스 개발자

AI가 만든 결과를 어디까지 코드로 검사하고, 언제 사람이 확인할지 설계합니다.

[**포트폴리오 열기**](https://zln02.github.io/)　·　[공통 PDF 4쪽](https://zln02.github.io/portfolio.pdf)　·　[기획서 3편](https://zln02.github.io/#plans)

<p><a href="https://zln02.github.io/#studio"><img src="img/portfolio/studio.png" width="32%" alt="교사 스튜디오에서 만든 태양계 퀴즈"></a> <a href="https://zln02.github.io/#gyeotnun"><img src="img/portfolio/gyeotnun.png" width="32%" alt="곁눈 팀 서버의 문자별 응답 시간 비교"></a> <a href="https://zln02.github.io/#aiieum"><img src="img/portfolio/aiieum.png" width="32%" alt="AI-이음 팀 영상에 재구성한 유료 제작 승인 절차"></a></p>

### 수업 자료 제작 도구 · [교사 스튜디오](https://zln02.github.io/#studio)

**개인 기획·개발**　AI가 퀴즈를 기획하면 검증한 부품을 조립해 인터넷 없이 열리는 게임 파일을 만듭니다. 브라우저 검사 환경에서는 결과 화면까지 진행해 오류와 글자 잘림을 확인합니다.

[게임 시연](https://zln02.github.io/demo.html#s5) · [기획서](https://zln02.github.io/#studio-brief) · [검사 코드](https://github.com/zln02/teacher-studio/blob/main/skills/teacher-game/scripts/check_game.py#L363-L430)

### 의심 문자 확인 서비스 · [곁눈](https://zln02.github.io/#gyeotnun)

**6인 팀에서 서버 개발·배포·평가**　문자와 사진에서 확인할 내용을 질문으로 알려 주는 서비스입니다. AI가 응답하지 못해 기본 질문만 반복되던 장애를 발견하고 경고 기준을 정했습니다. 여러 요청을 동시에 처리하도록 서버도 바꿨습니다.

[경고 조건 실험](https://zln02.github.io/demo.html#replay) · [기획서](https://zln02.github.io/#gyeotnun-brief) · [팀 서버 시험](https://zln02.github.io/#gyeotnun-got) · [저장소](https://github.com/zln02/gyeotnun)

### 관광 홍보 영상 제작 서비스 · [AI-이음](https://zln02.github.io/#aiieum)

**3인 팀에서 제작 단계 연결·서버 운영·결과 분석**　팀은 홍보 담당자가 영상 제작 전에 대본을 검토하도록 순서를 정했습니다. 저는 사실관계와 사용 권리, AI 제작 표시를 확인한 대본만 유료 제작 대기열에 넣도록 구현했습니다.

[영상 예시](https://zln02.github.io/demo.html#s11) · [기획서](https://zln02.github.io/#aiieum-brief) · [현장 시험](https://zln02.github.io/#aiieum-got) · [기획 당시 공개 안내](https://github.com/zln02/ai-ieum-site)

<details>
<summary><strong>이전 프로젝트와 기술 자료</strong></summary>

이전에 제출한 문서의 주소도 열립니다. [학교 AI 안내](https://zln02.github.io/#school) · [병실 공기 관리 시제품](https://zln02.github.io/#sentinel) · [독감 4주 예보](https://zln02.github.io/#flu)

각 프로젝트의 기획서에서 문제 정의, 사용자 이해, 설계와 구현, AI 적용과 평가를 읽을 수 있습니다. 사용자 조사에서 확인한 사실과 가정, 시험 조건과 한계를 구분했습니다.

</details>

<details>
<summary><strong>사이트 편집과 로컬 실행</strong></summary>

첫 화면과 작품 요약은 `work.py`와 `layout.py`, 개발 과정은 `content.py`, 한 쪽 기획서는 `briefs.py`와 `plans_other.py`, 설계 자료는 `sheets.py`에서 관리합니다. `build.py`로 사이트를 다시 만든 뒤 링크와 표시 상태를 확인합니다.

```sh
python3 build.py
python3 check_site.py
python3 verify_examples.py
python3 -m http.server 8000 --bind 127.0.0.1
```

- `demo.html`은 직접 만져 보는 시연 모음입니다. 예전 서류에 적힌 주소(`/#s7` 등)도 이곳이나 새 자리로 이어집니다.
- `verify_examples.py`와 `tests/browser.cjs`는 시연 모음의 계산과 동작을 검사합니다.
- 글꼴은 [Pretendard](https://github.com/orioncactus/pretendard)(SIL OFL 1.1)에서 쓰는 글자만 담았습니다. 글에 새 글자를 쓰면 글꼴도 다시 만들어야 합니다.
- `img/award-*.webp`는 참가한 대회의 포스터를 같은 크기의 정사각형으로 맞춘 것입니다. 글과 그림은 바꾸지 않았습니다. 저작권은 각 주최 기관에 있습니다.
- 상 이름은 `award()` 한 곳에서 만듭니다. 어느 화면에서나 크기와 자리가 같습니다.
- `clip/`은 실제 화면을 녹화한 짧은 영상입니다. 보이면 한 번 재생하고 멈춥니다. 움직임을 줄이도록 설정한 컴퓨터에서는 단추를 눌러야 재생됩니다.
- `data/flu-line.json`은 독감 그래프의 값입니다. [예보 저장소](https://github.com/zln02/urban-immune-system)의 채점 기록에서 옮겼습니다.

</details>

화면 구성은 `visual.py`와 `image.css`, 시연 동작은 `interact.js`에서 관리합니다. Playwright와 Chromium이 설치된 환경에서 `node tests/home.cjs`로 대표작 순서, 본문 이동, 이전 주소와 모바일 화면을 확인할 수 있습니다.
