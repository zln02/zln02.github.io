# 웹사이트 제작과 AI 업무 자동화

[포트폴리오](https://zln02.github.io/)　·　[작업 범위](https://zln02.github.io/#s12)　·　[GitHub 프로필](https://github.com/zln02)

| 대표 작업 | 담당한 일 | 확인할 자료 |
| --- | --- | --- |
| [학교 업무 사이트와 교사 스튜디오](https://zln02.github.io/#s7) | 교사용 안내 사이트 단독 기획·개발·운영, 수업 도구 단독 기획·개발 | [업무 안내](https://zln02.github.io/noan-ai/) · [설문 보고서 검사](https://github.com/zln02/teacher-studio/blob/main/tools/test_report_integrity.py) |
| [AI-이음](https://zln02.github.io/#s10) | 3인 팀에서 영상 제작 단계 연결, 서버 운영과 결과 분석 | [팀의 제작 예시](https://zln02.github.io/#s11) · [검토 과정](https://zln02.github.io/ai-ieum-site/) |
| [곁눈](https://zln02.github.io/#s6) | 6인 팀에서 서버·데이터베이스 설계, 배포와 평가 | [합성 요청 재생](https://zln02.github.io/#replay) · [기존 함수와 대조](https://github.com/zln02/gyeotnun/blob/main/api/tools/compare_quality_replay.py) |

## 사이트 구성

HTML, CSS, JavaScript로 만든 정적 사이트입니다. 대표 사례를 목록과 갤러리로 볼 수 있습니다. 영상은 사용자가 재생할 때만 실행합니다. 모바일, 키보드 탐색과 [동작 줄이기](https://zln02.github.io/?motion=off)를 지원합니다.

- 첫 화면에서 홈페이지, 보고서, 영상 예시를 선택한 뒤 이미지를 누르면 해당 설명이 열립니다.
- 보고서 미리보기는 교사 스튜디오의 [합성 설문 예시](https://github.com/zln02/teacher-studio/blob/89bf3fe/examples/design-review/data-survey.png)입니다.
- 곁눈 실험은 [미리 계산한 결과](quality-replay.json)를 읽습니다. 실제 사용자 데이터나 외부 AI는 사용하지 않습니다.
- 이전 지원 서류의 링크로 들어온 경우에만 해당 기록을 안내합니다.

## 경고 실험 자료 갱신

곁눈과 이 저장소를 나란히 내려받고 곁눈의 `api` 디렉터리에서 실행합니다.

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
