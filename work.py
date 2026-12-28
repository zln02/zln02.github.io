# coding: utf-8
gh='https://github.com/zln02/'
g=gh+'gyeotnun/blob/main/'
st=gh+'teacher-studio/blob/main/'
projects={
 'studio':dict(title='교사 스튜디오',purpose='수업 자료 제작',short='개인 기획·개발',rolefull='개인 프로젝트 · 기획, 개발, 평가',stack='Python · JavaScript',time='2026. 11 — 12',
 title2='교실에서 게임이 멈추면 교사가 코드를 고쳐야 할까요?',
 headline='수업용 게임을 끝까지 자동 검사합니다',
 hook='AI에 퀴즈 기획을 맡기고 게임 조립과 실행 검사를 자동화했습니다. 교사는 파일 하나로 인터넷 없이 수업할 수 있습니다.',
 image='요청 예시와 실제 게임 화면',demo='게임 시연',show='demo.html#s5',cta='다른 수업 자료 보기',
 problem='AI가 매번 새로 작성한 게임은 첫 화면이 열려도 진행 도중에 멈출 수 있었습니다. 수업 중에 고치기 어려운 문제를 파일을 건네기 전에 찾고 싶었습니다.',
 decision='AI에는 문제와 해설, 진행 방식의 기획을 맡겼습니다. 저는 미리 시험한 부품을 조합해 게임 파일을 만들고, 브라우저에서 끝까지 실행하는 검사를 붙였습니다. 새로운 게임 방식에는 별도 부품을 만들어야 합니다.',
 how='교사는 학년과 주제를 한 문장으로 입력합니다. 완성된 파일 하나만 교실 컴퓨터로 옮기면 인터넷 없이 실행할 수 있습니다. 수업 내용과 정답은 교사가 최종 확인합니다.',
 evidence='같은 과제로 만든 수업 자료를 자동 검사했습니다. 문제가 하나 이상 발견된 자료는 일반 AI가 16개 중 11개, 교사 스튜디오가 16개 중 8개였습니다.',
 limit='과제 8개를 두 모델로 한 번씩 실행했습니다. 복습 게임만 보면 두 방식 모두 지적이 2건이었습니다. 교사의 준비 시간이나 실제 수업 중 오류가 줄었는지는 측정하지 않았습니다.',
 ref=st+'docs/research/ceiling-eval-2026-11/README.md#L16-L36',verify='과제별 자동 검사표',source=st+'skills/teacher-game/scripts/check_game.py#L363-L430',sourceName='게임 검사 코드',more=st+'docs/decisions/0002-ai-writes-short-spec.md',extra='설계 기록'),
 'gyeotnun':dict(title='곁눈',purpose='의심 문자 확인',short='팀 · 서버 개발과 평가',rolefull='6인 팀 · 서버, 데이터베이스, 배포, 평가',stack='Python · FastAPI · PostgreSQL',time='2026. 07 — 08',
 title2='화면은 멀쩡한데 AI는 답을 멈췄습니다',
 headline='AI가 멈춰도 화면은 정상으로 보였습니다',
 hook='의심 문자 확인 서비스에서 기본 질문만 반복되는 장애를 찾아 경고 기준을 정했습니다. 동시 요청 시험에서는 마지막 답변까지 걸린 시간도 줄였습니다.',
 image='팀 서버 시험, 문자 한 건당 막대 하나',demo='응답 시간 비교',show='demo.html#replay',cta='경고 조건 실험',
 problem='문자나 사진을 보내면 글자를 읽고 공식 자료를 찾아 직접 확인할 사항을 질문으로 알려 줍니다. 외부 AI의 잔액이 부족해지자 준비한 기본 질문만 나왔습니다. 화면에 오류가 나타나지 않아 약 8시간에 걸친 기록을 뒤늦게 확인했습니다.',
 decision='저는 질문을 만들 때마다 AI가 답했는지 기본 질문으로 대체했는지 기록했습니다. 서버의 각 처리기에서 최근 응답 중 기본 질문이 절반을 넘으면 경고를 남기도록 했습니다.',
 how='앞선 AI 답변을 기다리는 동안에도 다음 문자를 처리하도록 서버를 바꿨습니다. 여러 사람이 한꺼번에 확인을 요청해도 첫 답변이 끝날 때까지 기다릴 필요가 없습니다.',
 evidence='팀 서버에 문자 3건을 동시에 보냈을 때 마지막 답변까지 걸린 시간이 14.77초에서 5.46초로 줄었습니다.',
 limit='8월 16일 분리된 시험 환경에서 문자 접수부터 근거 조회와 질문 응답까지 쟀습니다. 고령자 사용성이나 사기 예방 효과는 확인하지 못했습니다.',
 ref=g+'docs/reports/2026-08-16_동시접속_2단계.txt#L62-L75',verify='동시 요청 시험 기록',source=g+'api/routers/dialogue.py#L52-L70',sourceName='경고 처리 코드',more=g+'docs/reports/2026-08-09_운영_LLM폴백_상태점검.txt#L22-L44',extra='장애 기록'),
 'aiieum':dict(title='AI-이음',purpose='관광 홍보 영상 제작',short='팀 · 제작 서버 개발',rolefull='3인 팀 · 제작 단계 연결, 서버 운영, 결과 분석',stack='Python · PostgreSQL',time='2026. 08 — 11',
 title2='영상에 들어갈 날짜와 장소를 대본에서 먼저 고칩니다',
 headline='대본을 승인해야 유료 제작을 시작합니다',
 hook='팀은 관광 영상에 들어갈 날짜와 장소를 대본에서 먼저 확인하도록 했습니다. 저는 승인된 대본만 제작으로 넘기는 서버를 구현했습니다.',
 image='팀 영상에 재구성한 승인 절차',demo='승인 조건 체험',show='demo.html#s11',cta='영상 예시 보기',
 problem='관광 홍보 영상에 잘못된 날짜가 들어가면 장면과 음성을 다시 만들어야 합니다. 팀은 담당자가 유료 영상 제작을 시작하기 전에 대본과 견적을 확인하도록 순서를 바꿨습니다.',
 decision='저는 서버에서 사실관계, 사용 권리, AI 제작 표시를 모두 확인했는지 검사하도록 구현했습니다. 하나라도 빠지면 유료 제작 대기열에 넣지 않습니다. 승인된 대본은 장면과 음성 제작부터 편집까지 연결했습니다.',
 how='담당자는 대본과 출처를 대조해 날짜와 장소를 고치고, 얼마가 드는지 확인한 다음 제작을 승인합니다. 무료 견본은 별도 절차로 만들 수 있습니다.',
 evidence='11월 팀 현장 시험에서 참가자 9명 중 8명이 관광 홍보 영상을 완성했습니다.',
 limit='참가자가 도움을 받았는지, 승인 절차가 재작업이나 비용을 줄였는지는 확인하지 못했습니다. 서비스 운영은 종료됐습니다.',
 ref=gh+'zln02.github.io/blob/main/sheets.py#L356-L368',verify='현장 시험 요약',source='#aiieum-brief',sourceName='유료 제작 기획서',more=gh+'ai-ieum-site',extra='공개 안내와 정책')
}
order=list(projects)
brand='<svg width="27" height="27" viewBox="0 0 34 30" fill="none" aria-hidden="true"><path d="M0 2h34l-8 7H0zm10 10h16l-9 7H1zm-2 10h26v7H0z" fill="#204dfe"/></svg>'
