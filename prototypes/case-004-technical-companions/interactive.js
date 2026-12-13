'use strict';
document.querySelectorAll('.guided').forEach(g=>{
  const steps=Array.from(g.querySelectorAll('.lesson-step')), controls=g.querySelector('.lesson-controls'), prev=g.querySelector('[data-prev]'),next=g.querySelector('[data-next]'),done=g.querySelector('.done'),revisit=g.querySelector('[data-revisit]'),meter=g.querySelector('.meter'),progress=g.querySelector('.progress');
  const skip=g.querySelector('[data-skip]'),message=done.querySelector('.done-message');
  let index=0,finished=false,skipped=false;
  steps.forEach(()=>meter.append(document.createElement('span')));
  function render(focus=false){
    steps.forEach((s,i)=>s.hidden=finished||i!==index);
    controls.hidden=finished;done.hidden=!finished;prev.disabled=index===0;
    next.textContent=index===steps.length-1?'Finish':'Next';
    message.textContent=skipped?'Demonstration collapsed. Reopen whenever you want to explore.':'Completed. Reopen whenever you want to explore again.';
    progress.textContent=finished?(skipped?'Optional demonstration':'Completed'):`Step ${index+1} of ${steps.length}`;
    Array.from(meter.children).forEach((s,i)=>s.classList.toggle('on',(finished&&!skipped)||i<=index));
    if(focus&&!finished){const heading=steps[index].querySelector('h3');heading.focus({preventScroll:true});heading.scrollIntoView({block:'nearest',inline:'nearest',behavior:'instant'});}
  }
  function returnToArticle(isSkipped=false){
    const continuation=g.nextElementSibling;
    finished=true;skipped=isSkipped;render();
    if(continuation){
      continuation.setAttribute('tabindex','-1');
      continuation.focus({preventScroll:true});
      continuation.scrollIntoView({block:'start',inline:'nearest',behavior:'instant'});
    }else{revisit.focus();}
  }
  function advance(){
    if(finished)return;
    if(index===steps.length-1){returnToArticle();return;}
    index++;render(true);
  }
  skip.addEventListener('click',()=>returnToArticle(true));
  prev.addEventListener('click',()=>{if(index>0){index--;render(true);}});
  next.addEventListener('click',advance);
  g.querySelectorAll('[data-advance]').forEach(b=>b.addEventListener('click',advance));
  revisit.addEventListener('click',()=>{finished=false;skipped=false;index=0;render(true);});
  render();
});
document.querySelectorAll('.quiz input').forEach(r=>r.addEventListener('change',()=>{
  const f=r.closest('.quiz').querySelector('.feedback');
  f.textContent=r.value==='ec'?'Correct. P-256 is the subject key; RSA describes the issuer signature.':'Look again at Subject Public Key. RSA is how the issuer signed this certificate.';
}));