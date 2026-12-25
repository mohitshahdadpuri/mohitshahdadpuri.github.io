// Light or dark: follow the device until the visitor picks one. The choice stays on their device.
(()=>{const r=document.documentElement,mq=matchMedia('(prefers-color-scheme: light)');let saved=null;try{saved=localStorage.getItem('mode')}catch{}
r.classList.add('js');
const set=m=>{r.dataset.mode=m;const e=document.querySelector('meta[name=theme-color]');if(e)e.content=getComputedStyle(r).backgroundColor;dispatchEvent(new Event('mode'))};
set(saved||(mq.matches?'light':'dark'));mq.addEventListener('change',()=>{if(!saved)set(mq.matches?'light':'dark')});
document.addEventListener('click',e=>{if(!e.target.closest('.mode'))return;saved=r.dataset.mode=='dark'?'light':'dark';try{localStorage.setItem('mode',saved)}catch{}set(saved)})})();
