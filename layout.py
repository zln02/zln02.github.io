# coding: utf-8
from work import projects,order
from visual import scene,lineplot,data
def shortcut(k):
 t=projects[k]['demo']
 ico={'studio':'<path d="M6 4l13 8-13 8z" fill="currentColor" stroke="none"/>','gyeotnun':'<path d="M4 5h15M4 12h8M4 19h12"/>','aiieum':'<path d="M4 13l4 4L20 5"/>'}[k]
 return f'<button class="show21" type="button" data-look="{k}" aria-haspopup="dialog"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="2.2" aria-hidden="true">{ico}</svg>{t}</button>'
def tile(k):
 d=projects[k]
 return f'''<article class="workcard {k}" id="pick-{k}">
 <a class="cardbody" href="#{k}" aria-label="{d['title']} 해결 과정 읽기" aria-describedby="{k}-outcome {k}-choice">
 {scene(k)}
 <div class="underpic"><span><b>{d["purpose"]}</b> · {d["image"]}</span></div>
 <div class="workname"><h2>{d['title']}</h2><span>{d['short']}</span></div>
 <h3 id="{k}-outcome">{d['headline']}</h3><p id="{k}-choice">{d['hook']}</p></a>
 <div class="footrow"><a href="#{k}" aria-label="{d['title']} 해결 과정">해결 과정 <span>→</span></a>{shortcut(k)}</div></article>'''
def table():
 return '<table class="timing"><caption>문자 세 건 동시 요청 · 접수부터 답변 완료까지</caption><thead><tr><th>응답 순서</th><th>첫 번째</th><th>두 번째</th><th>마지막</th></tr></thead><tbody>'+''.join('<tr><th scope="row">'+step+'</th>'+''.join(f'<td>{s:.2f}초</td>' for s in times)+'</tr>' for step,times in zip(['변경 전','변경 후'],data))+'</tbody></table>'
def sheet(k):
 if k=='studio':
  return '''<video src="clip/studio.mp4" preload="none" controls playsinline poster="clip/studio.webp" aria-label="태양계 퀴즈에서 토성을 선택하고 정답과 해설을 확인하는 장면"></video><p>교사의 요청 예시인 “태양계 퀴즈쇼 만들어 줘”로 만든 게임입니다. 정답을 고르면 해설과 팀 점수가 표시됩니다.</p><p>이 영상은 완성된 게임의 실행 예시입니다. 자동 검사가 확인하는 항목은 해결 과정에 정리했습니다.</p>'''
 if k=='gyeotnun':
  return f'''<div class="plotbox">{lineplot(axis=True)}</div><button type="button" class="animate-times">응답 순서 다시 보기</button>{table()}<p>팀 서버의 8월 16일 시험 기록입니다. 막대는 기록에 비례해 빠르게 재생됩니다. 마지막 응답 시각을 비교했으며 전체 사용자 평균은 측정하지 않았습니다.</p>'''
 return '''<div class="moviecheck"><video src="clip/aiieum.mp4" controls playsinline preload="none" poster="clip/aiieum.webp" aria-label="관광지와 대본을 고르고 사실, 권리, AI 제작 표시를 확인하는 실제 화면"></video><div><fieldset><legend>유료 영상 제작 조건</legend><label><input type="checkbox" checked>날짜와 장소 등 사실관계</label><label><input type="checkbox" checked>사진 등 자료 사용 권리</label><label><input type="checkbox">AI 제작 표시</label></fieldset><output aria-live="polite"></output></div></div><p>영상은 당시 실제 화면이며, 체크 항목은 서버의 승인 조건을 설명하는 예시입니다. 선택해도 결제나 영상 생성 요청은 발생하지 않습니다. 무료 견본은 별도 절차입니다.</p>'''
def dialog(k):
 d=projects[k]
 return f'''<dialog id="see-{k}" class="panel21 {k}" aria-labelledby="modal-{k}"><div><div class="panelhead"><h2 id="modal-{k}">{d['title']} · {d['demo']}</h2><button class="close21" aria-label="닫기" autofocus>×</button></div>
 {sheet(k)}<div class="dialogend"><a href="#{k}">해결 과정 보기 →</a><a href="{d["show"]}">{d["cta"]} ↗</a></div></div></dialog>'''
def cover(about):
 mail=about['mail']
 return f'''<main class="view" id="home">
 <section class="wrap opening"><div><h1>AI 서비스 개발자 <em>박진영</em></h1>
 <p>AI가 만든 결과를 어디까지 코드로 검사하고, 언제 사람이 확인할지 설계합니다.</p></div>
 <a href="mailto:{mail}">{mail}　↗</a></section>
 <nav class="wrap picknav" aria-label="대표 프로젝트 바로가기"><a href="#pick-studio">수업 자료</a><a href="#pick-gyeotnun">문자 확인</a><a href="#pick-aiieum">영상 제작</a></nav>
 <section class="wrap workgrid" id="projects" aria-label="대표 프로젝트">{''.join(tile(k) for k in order)}</section>
 <section class="wrap intro19" id="about"><h2>개발 방식</h2><div><p>Python으로 AI 서비스와 서버를 만듭니다. 게임이 첫 화면에서만 열리거나 AI가 멈췄는데도 서비스가 정상처럼 보이는 상황을 찾아 검사 기준을 정합니다.</p>
 <p>Claude Code와 Codex를 구현에 활용합니다. 완성한 파일을 브라우저에서 실행하고, 여러 요청을 동시에 보내거나 실패한 기록을 다시 살펴보며 변경 전후를 확인합니다.</p></div></section>
 <footer class="wrap end19" id="contact"><strong>박진영</strong><a href="mailto:{mail}">{mail}</a><a href="https://github.com/zln02">GitHub ↗</a><a href="portfolio.pdf">포트폴리오 PDF ↓</a></footer></main>
 {''.join(dialog(k) for k in order)}'''
def paragraph(k):
 if k=='studio':
  return '''<div class="pipeline"><div><b>AI가 기획</b><span>문제 · 해설 · 진행 방식</span></div><div><b>코드로 조립</b><span>오프라인 게임 파일</span></div><div><b>브라우저 검사</b><span>끝까지 실행 · 오류 · 잘림</span></div></div>
 <p class="caveat">검사 환경이 없는 컴퓨터에서는 자동 실행을 건너뜁니다. 파일이 열리는지와 문제의 정답이 맞는지는 각각 확인해야 합니다.</p>'''
 if k=='gyeotnun':
  return '''<div class="pipeline"><div><b>AI 답변 실패</b><span>기본 질문으로 대체</span></div><div><b>처리기별 집계</b><span>최근 5~20건 확인</span></div><div><b>절반 초과</b><span>경고를 한 번 기록</span></div></div>
 <p class="caveat">최근 최대 20건을 기준으로, 5건 이상 쌓이면 비율을 계산합니다. 담당자에게 바로 알리는 기능은 없고 처리기별 집계라 전체 장애를 놓칠 수 있습니다.</p>'''
 return '''<div class="fork21"><b>유료 영상 제작 요청</b><div><span>확인 항목 누락</span><strong>제작 대기열에 넣지 않음</strong></div><div><span>세 항목 모두 확인</span><strong>장면과 음성 제작 → 편집</strong></div></div>'''
def passage(k):
 d=projects[k]
 n=order[(order.index(k)+1)%len(order)]
 rest={'studio':'11월 교원 연수에서 교사들과 함께 설치하고 사용했습니다. 자동 검사와 별도로 AI가 채점한 평균 품질은 두 방식이 비슷했습니다.', 'gyeotnun':'검색, 사진 속 글자 인식, 개인정보 가리기, AI 지시문과 화면은 팀원이 맡았습니다. 별도로 만든 개인 앱은 이 팀 서버를 쓰지 않습니다.', 'aiieum':'팀이 검토 순서를 정했고 저는 제작 단계 연결과 서버 운영, 결과 분석을 맡았습니다. 공개 자료에서는 당시의 흐름과 제작 견본을 볼 수 있습니다.'}[k]
 return f'''<main class="view cut {k}" id="{k}" hidden><div class="wrap">
 <div class="cross"><a href="#pick-{k}">← 대표작</a><a href="#{k}-brief">기획서 읽기 →</a></div>
 <section class="cutlead"><div><div class="over19">{d['purpose']}　/　{d['title']}</div><h1>{d['title2']}</h1>
 <p>{d['problem']}</p><div class="credit19">{d['rolefull']}<br>{d['stack']}　·　{d['time']}</div></div>
 <figure>{scene(k,printmode=True)}<figcaption>{d["image"]}{shortcut(k)}</figcaption></figure></section>
 <section class="cutrow"><h2>{dict(studio='AI에 맡긴 범위',gyeotnun='장애를 알아채는 방법',aiieum='서버가 멈춰야 할 때')[k]}</h2><div><p>{d["decision"]}</p>{paragraph(k)}<div class="source21"><a href="{d["source"]}">{d["sourceName"]} ↗</a><a href="{d["more"]}">{d["extra"]} ↗</a></div></div></section>
 <section class="cutrow"><h2>{'동시 요청 처리' if k=='gyeotnun' else '사용자에게 달라진 점'}</h2><div><p>{d["how"]}</p><div class="check19"><strong>{d["evidence"]}</strong>{table() if k=="gyeotnun" else ""}<p>{d["limit"]}</p><a href="{d["ref"]}">{d["verify"]} ↗</a></div>
 <p class="sub19">{rest}</p></div></section>
 <nav class="insight19" aria-label="프로젝트 추가 자료"><a href="#{k}-full">개발 과정 전체 보기 →</a><a href="#{k}-arch">시스템 설계도</a><a href="#{k}-got">상세 결과와 한계</a><a href="#{k}-brief">기획서</a><a href="{d['show']}">{d['cta']} ↗</a></nav>
 <div class="cross footx"><a href="#projects">모든 대표작</a><a href="#{n}">다음 작품　{projects[n]['title']} →</a></div></div></main>'''
