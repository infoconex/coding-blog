'use strict';
document.querySelectorAll('.guided').forEach(g=>{
  const steps=Array.from(g.querySelectorAll('.lesson-step')), controls=g.querySelector('.lesson-controls'), prev=g.querySelector('[data-prev]'),next=g.querySelector('[data-next]'),done=g.querySelector('.done'),revisit=g.querySelector('[data-revisit]'),meter=g.querySelector('.meter'),progress=g.querySelector('.progress');
  let index=0,finished=false;
  steps.forEach(()=>meter.append(document.createElement('span')));
  function render(focus=false){
    steps.forEach((s,i)=>s.hidden=finished||i!==index);
    controls.hidden=finished;done.hidden=!finished;prev.disabled=index===0;
    next.textContent=index===steps.length-1?'Finish':'Continue';
    progress.textContent=finished?'Completed':`Step ${index+1} of ${steps.length}`;
    Array.from(meter.children).forEach((s,i)=>s.classList.toggle('on',finished||i<=index));
    if(focus&&!finished)steps[index].querySelector('h3').focus({preventScroll:true});
  }
  function advance(){
    if(finished)return;
    if(index===steps.length-1){
      // The narrative, not the next exercise, is the destination.
      const continuation=g.nextElementSibling;
      finished=true;render();
      if(continuation){
        continuation.setAttribute('tabindex','-1');
        continuation.focus({preventScroll:true});
        continuation.scrollIntoView({block:'start',inline:'nearest',behavior:'instant'});
      }else{revisit.focus();}
      return;
    }
    index++;render(true);
  }
  prev.addEventListener('click',()=>{if(index>0){index--;render(true);}});
  next.addEventListener('click',advance);
  g.querySelectorAll('[data-advance]').forEach(b=>b.addEventListener('click',advance));
  revisit.addEventListener('click',()=>{finished=false;index=0;render(true);});
  render();
});
document.querySelectorAll('.quiz input').forEach(r=>r.addEventListener('change',()=>{
  const f=r.closest('.quiz').querySelector('.feedback');
  f.textContent=r.value==='ec'?'Correct. P-256 is the subject key; RSA describes the issuer signature.':'Look again at Subject Public Key. RSA is how the issuer signed this certificate.';
}));