'use strict';
const g=document.querySelector('#walkthrough');
if(g){
 const steps=[...g.querySelectorAll('.step')],controls=g.querySelector('.controls'),back=g.querySelector('[data-back]'),next=g.querySelector('[data-next]'),all=g.querySelector('[data-all]'),complete=g.querySelector('.complete'),revisit=g.querySelector('[data-revisit]'),progress=g.querySelector('.progress'),meter=g.querySelector('.meter'),continuation=document.querySelector('#after-walkthrough');
 let index=0,mode='guided';
 const scrollToElement=el=>{el.focus({preventScroll:true});requestAnimationFrame(()=>requestAnimationFrame(()=>el.scrollIntoView({block:'start',inline:'nearest',behavior:'instant'})));};
 function render(){
  g.classList.toggle('reading-all',mode==='all');
  steps.forEach((s,i)=>s.hidden=mode==='done'||(mode==='guided'&&i!==index)||(mode==='all'&&!s.classList.contains('field-step')));
  controls.hidden=mode==='done';complete.hidden=mode!=='done';
  back.hidden=mode==='all';back.disabled=index===0;next.textContent=mode==='all'||index===steps.length-1?'Finish':'Next';
  all.textContent=mode==='all'?'Return to walkthrough':'Read all fields';
  progress.textContent=mode==='done'?'Complete':mode==='all'?'All seven fields':`Step ${index+1} of ${steps.length}`;
  meter.hidden=mode!=='guided';meter.max=steps.length;meter.value=index+1;
 }
 function current(){scrollToElement(steps[index].querySelector('h3'));}
 function finish(){mode='done';render();continuation.setAttribute('tabindex','-1');scrollToElement(continuation);}
 back.addEventListener('click',()=>{if(mode==='guided'&&index>0){index--;render();current();}});
 next.addEventListener('click',()=>{if(mode==='all'||index===steps.length-1){finish();return;}index++;render();current();});
 all.addEventListener('click',()=>{mode=mode==='all'?'guided':'all';render();if(mode==='guided')current();else{const first=g.querySelector('.field-step .explanation');first.setAttribute('tabindex','-1');scrollToElement(first);}});
 revisit.addEventListener('click',()=>{index=0;mode='guided';render();current();});
 render();
}
