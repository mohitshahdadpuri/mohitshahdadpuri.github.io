// Shared by every page: colours from the stylesheet, and how sharp to draw on this machine.
import * as S from './stage.js';
export {S};
export const root=document.documentElement;
export const FIT=[[2.5,1.32],[1.84,1.34],[1.60,1.52],[2.2,1.42]]; // how much room each build needs
const STEPS=[[2,.8],[1.6,.62],[1.35,.6],[1.15,.6],[1,.6],[1,.48],[.85,.42],[.7,.38],[.6,.35]];
let cv,step=5,slow=0,good=0,floor=0,prev=0;
export const size={w:0,h:0,dirty:true};
export function paintbox(){const p=document.createElement('i');p.style.display='none';document.body.append(p);const c=n=>{p.style.color=`var(--${n})`;return'#'+getComputedStyle(p).color.match(/[\d.]+/g).slice(0,3).map(v=>Math.round(v).toString(16).padStart(2,'0')).join('')};
  const color={canvas:c('pool'),canvasEdge:c('edge'),ink:c('piece'),accent:c('red'),counter:c('counter'),plate:c('plate'),thread:c('thread')};p.remove();const light=root.dataset.mode=='light',rim=[1.6,.86,1.02],f=light?1.12:1;
  S.theme({color,look:{tint:rim,fill:[1.22*f,.9*f,f],...(light?{vig:.12,floor:.40,lineK:0,dust:0,shade:.40}:{vig:.5,floor:.26,lineK:0,dust:0,shade:.62})}});size.dirty=true}
export function resize(){const w=cv.clientWidth,h=cv.clientHeight;if(!w||!h)return;size.w=w;size.h=h;const[q,os]=STEPS[step],d=Math.min(q,Math.max(1,devicePixelRatio||1)),k=Math.min(1,2100/(w*d));S.size(Math.round(w*d*k),Math.round(h*d*k),os);size.dirty=true}
export function open(canvas,still){cv=canvas;S.setup(cv,still);paintbox();addEventListener('mode',paintbox);resize();addEventListener('resize',resize);cv.addEventListener('webglcontextlost',e=>{e.preventDefault();root.classList.remove('live')},{once:true})}
export function tune(view){const o=view(),a=[];for(let i=0;i<5;i++){const n=performance.now();S.paint(6.2,{live:i*.1,pointer:[0,0],...o});S.flush();a.push(performance.now()-n)}
  const c=a.slice(1).sort((x,y)=>x-y)[1],w=([p,s])=>.45*p*p+.55*p*p*s*s/.2304;if(c*w(STEPS[8])>60)throw Error('this machine is too slow for the live version');
  step=STEPS.findIndex(s=>c*w(s)<=11.5);if(step<0)step=8;floor=Math.max(0,step-5);resize()}
// steady frames: try one step sharper. Slow or uneven frames, at any screen speed: go back a step and stop trying.
// Call it before painting: a new size wipes the picture
export function pace(raw){if(raw>200)return;const late=raw>20.5||raw-prev>4;prev=raw;if(late){slow+=raw>40?2:1;good=0}else{slow=Math.max(0,slow-.25);good++}
  if(slow>9&&step<8){step++;floor=Math.max(floor,step);slow=0;good=0;resize()}
  else if(good>45&&step>floor&&STEPS[step][0]<Math.min(2,devicePixelRatio||1)){step--;good=0;slow=0;resize()}}
export const state=()=>({step,q:STEPS[step][0],w:cv.width,h:cv.height});
// ---- may the live scene replace the still pictures? Browsers don't say how busy a device is, so measure the result
const LATE=20.5; // ms between two frames. 60 a second is 16.7
// play the real scene out of sight for about a second and count the late frames
export const rehearse=draw=>new Promise(done=>{const gaps=[];let prev=0,l=0;(function f(now){if(document.hidden){prev=0;gaps.length=0}else{if(prev)gaps.push(now-prev);prev=now}l+=.016;draw(l);gaps.length<48?requestAnimationFrame(f):done(gaps.slice(8).filter(g=>g>LATE).length/40)})(performance.now())});
// wait for a moment without scrolling, so the change is never seen mid-move
export const quiet=()=>new Promise(r=>{let k;const f=()=>{clearTimeout(k);k=setTimeout(()=>{removeEventListener('scroll',f);r()},160)};addEventListener('scroll',f,{passive:true});f()});
// while it runs: the share of time lost to late frames, over about the last second and a half. Counted in time, so a struggling device can't hide by drawing few frames
// The browser's own frame clock hides delays when other work blocks the page, so time the real gaps
let share=0,ran=0,seen=0;
export function watch(){const n=performance.now(),gap=Math.min(n-seen,400),first=!seen;seen=n;if(first)return;const k=Math.exp(-gap/1400);ran+=gap;share=share*k+(gap>27?1-k:0);if(ran>1200&&share>.5)leave(Math.round(share*100)+'% of the time went to late frames')}
export const unwatch=()=>{seen=0}; // a hidden tab draws nothing, and that isn't slowness
export function leave(why){if(!root.classList.contains('live'))return;root.classList.remove('live');note('still',why);try{sessionStorage.setItem('pictures','still')}catch{}setTimeout(()=>cv.getContext('webgl2')?.getExtension('WEBGL_lose_context')?.loseContext(),600)}
export const notes=[];export function note(what,why){notes.push([Math.round(performance.now()),what,why]);root.dataset.pictures=what}
