;(()=>{
const all=s=>[...document.querySelectorAll(s)]
function graph(el){
 const t=el.querySelector('.barplot')
 if(!t) return
 t.classList.remove('drawing')
 void t.offsetWidth
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches)t.classList.add('drawing')
}
for(const dlg of all('.panel21')){
 const close=()=>dlg.close()
 dlg.querySelector('.close21').onclick=close
 dlg.querySelectorAll('a').forEach(x=>x.addEventListener('click',close))
 dlg.addEventListener('click',e=>{if(e.target===dlg)close()})
 dlg.onclose=()=>{dlg.querySelector('video')?.pause();document.documentElement.classList.remove('modalup')}
 dlg.querySelector('.animate-times')?.addEventListener('click',()=>graph(dlg))
 const field=dlg.querySelector('fieldset')
 if(field){
  field.onchange=()=>{const blank=field.querySelectorAll('input:not(:checked)').length,out=dlg.querySelector('output');out.textContent=blank?'승인 대기 · '+blank+'개 항목 미확인':'승인 조건 충족 · 제작 가능';out.classList.toggle('ready',!blank)}
  field.onchange()
 }
}
for(const b of all('[data-look]')) b.onclick=()=>{
 let d=document.querySelector('#see-'+b.dataset.look)
 if(b.dataset.look==='aiieum'){
   d.querySelectorAll('input').forEach(c=>c.checked=c.defaultChecked)
   d.querySelector('fieldset').onchange()
 }
 d.showModal();d.scrollTop=0;document.documentElement.classList.add('modalup')
 graph(d);if(b.dataset.look==='studio')d.querySelector('video').play().catch(()=>{})
}
addEventListener('hashchange',()=>all('.panel21[open]').forEach(d=>d.close()))
})()
