# coding: utf-8
from random import Random
from html import escape
data = ((5.79,10.20,14.77),(4.77,5.00,5.46))
def lineplot(status=False,axis=False):
 rows=''
 for i,label in enumerate(['변경 전','변경 후']):
  parts=''.join(f'<div class="axisrow"><i style="--stop:{t/15*100:.4f}%;--time:{t/15*2:.4f}s"><b></b></i></div>' for t in data[i])
  rows+=f'<div class="plotgroup set{i}"><span>{label}</span><div>{parts}</div></div>'
 ticks='<div class="ticks"><span>0초</span><span>5초</span><span>10초</span><span>15초</span></div>' if axis else '<div class="ticks"><span>동시 접수</span><i></i><span>응답 완료</span></div>'
 return f'<div class="barplot {"numeric" if axis else ""}" role="img" aria-label="팀 서버에 동시에 보낸 세 건의 마지막 응답이 변경 전 14.77초에서 변경 후 5.46초로 단축됐습니다."><div class="guides"></div>{rows}{ticks}</div>'
def scene(k,prefix='',printmode=False):
 if k=='studio':
  rng=Random(58)
  points=''.join(f'<circle fill="#def6ff" cx="{rng.randrange(430)}" cy="{rng.randrange(300)}" r="{rng.uniform(.34,1.15):.1f}" opacity="{rng.uniform(.35,.94):.2f}"/>' for _ in range(70))
  inside=f'''<svg class="skyart" viewBox="0 0 430 300" aria-hidden="true">{points}<g fill="white"><path d="m48 69 2 7 6 2-6 1-2 7-2-7-6-1 6-2zM329 17l1.6 5 5 1.5-5 1.5-1.6 5-1.6-5-5-1.5 5-1.5z"/></g></svg>
  <div class="orb"><i></i></div><div class="chat"><svg width="21" height="21" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M10 3C8.7 10 7 11 1 12c6 1.2 8 3 9 9 1.7-6 3-7.8 9-9-6-1.2-7.5-3-9-9M19 0l1.4 4L24 5.5 20.4 7 19 11l-1.4-4L14 5.5 17.6 4Z"/></svg>태양계 퀴즈쇼 만들어 줘</div>
  <div class="laptop"><img src="{prefix}clip/studio.webp" alt="태양계 퀴즈의 정답과 해설이 표시된 화면"><span></span></div>'''
 elif k=='gyeotnun':
  inside=f'''<div class="scopegrid"></div><div class="monitor"><div class="monhead"><b>문자별 응답 시간</b><svg viewBox="0 0 44 24" width="42" height="25" aria-hidden="true"><path d="M1 13h10l5-11 8 20 5-13 3 4h10" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6"/></svg></div>{lineplot(axis=printmode)}</div>'''
 else:
  inside=f'''<img class="sunset" src="{prefix}ie_short.jpg" alt="관광 홍보 영상의 노을 장면"><div class="shotmark"></div>
  <div class="approvals"><b>영상 제작 전 확인</b><div><i></i>날짜와 장소</div><div><i></i>사진 사용 권리</div><div><i class="empty"></i>AI 활용 표시</div><strong><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="M5 8V6a5 5 0 1 1 10 0v2M4 8h12v10H4Z" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-width="2"/></svg>승인 대기</strong></div>'''
 return f'<div class="art21 pic-{k}"><div class="visual21">{inside}</div></div>'
