// Scroll decides which moment of the film you see. The page's own elements decide where the bead sits.
import {speed,SLOW,MIDDLING,small} from './able.js';
const $=s=>document.querySelector(s),root=document.documentElement,calm=matchMedia('(prefers-reduced-motion: reduce)');let K,S,FIT;
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const name=$('#name'),hero=$('.hero');

// ---- words: letters rise as the bead passes them
if(!calm.matches){let i=0;name.setAttribute('aria-label','Mohit Shahdadpuri');name.setAttribute('role','text');
  for(const w of name.querySelectorAll('.w')){const t=w.textContent;w.textContent='';w.setAttribute('aria-hidden','true');for(const c of t){const s=document.createElement('span');s.className='ch';s.textContent=c;s.style.setProperty('--d',(i<5?.10+i*.03:.42+(i-5)*.045).toFixed(3)+'s');w.append(s);i++}}
  [['.hi',.05],['.role',.75],['.lead',.9],['.acts',1.0]].forEach(([s,d])=>hero.querySelector(s).style.setProperty('--d',d+'s'))}

// ---- how I work: four cards, one at a time
{const f=$('#facts'),cards=[...f.querySelectorAll('.fact')],dots=[...f.querySelectorAll('.facts-dots i')],num=$('#facts-i'),bar=$('#facts-bar'),list=$('#facts-cards'),pb=f.querySelector('.facts-pause'),DUR=5500;
 let i=0,el=0,prev=0,held=false,hover=false,focus=false,seen=false;
 const rolling=()=>!calm.matches&&!held&&!hover&&!focus&&seen&&!document.hidden;
 const sync=()=>{f.classList.toggle('calm',calm.matches);f.classList.toggle('paused',held);pb.setAttribute('aria-label',held?'Play rotation':'Pause rotation');list.setAttribute('aria-live',rolling()?'off':'polite')}; // quiet while it turns by itself, so screen readers aren't interrupted
 const show=k=>{i=(k+cards.length)%cards.length;cards.forEach((c,j)=>{c.classList.toggle('on',j==i);c.setAttribute('aria-hidden',j!=i)});dots.forEach((d,j)=>d.classList.toggle('on',j==i));num.textContent=i+1;el=0;bar.style.transform='scaleX(0)'};
 f.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>show(i+ +b.dataset.go));
 pb.onclick=()=>{held=!held;sync()};
 f.addEventListener('pointerenter',e=>{if(e.pointerType=='mouse'){hover=true;sync()}});f.addEventListener('pointerleave',()=>{hover=false;sync()});
 f.addEventListener('focusin',()=>{focus=true;sync()});f.addEventListener('focusout',e=>{focus=f.contains(e.relatedTarget);sync()});
 new IntersectionObserver(([e])=>{seen=e.isIntersecting;sync()},{threshold:.5}).observe(f);
 calm.addEventListener('change',()=>{show(0);sync()});
 (function tick(t){requestAnimationFrame(tick);const dt=prev?Math.min(t-prev,100):0;prev=t;if(!rolling())return;el+=dt;if(el>=DUR)show(i+1);else bar.style.transform=`scaleX(${el/DUR})`})(0);
 show(0);sync()}

// ---- header colour follows what is under it
const bar=$('.bar'),sheet=$('#sheet'),work=$('#work'),contact=$('#contact');
function header(){const s=sheet.getBoundingClientRect(),y=61;bar.classList.toggle('paper',s.top<=y&&s.bottom>y);bar.classList.toggle('on',scrollY>innerHeight*.5)}
addEventListener('scroll',header,{passive:true});header();

// ---- the stage
const canvas=$('#stage'),slot=$('#slot'),pieces=[...document.querySelectorAll('.piece')];
let HOLD=[];const REST=2.9,WAIT=8.06,DONE=10.6;
let t=.30,live=0,last=0,ptr=[0,0],want=[0,0],still=0,seen=0;

const mid=e=>{const r=e.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,r]};
const ndc=(x,y)=>[(x-K.size.w/2)/(K.size.h/2),(K.size.h/2-y)/(K.size.h/2)];
function endX(e){const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().right}

function view(){const W=K.size.w,Hh=K.size.h,half=Hh/2,v=[],phone=innerWidth<=820;
  const put=(a,b,x,y,z)=>{const p=ndc(x,y);v.push({a,b,x:p[0],y:p[1],z})};
  {const e=$('#thread-hero'),r=e.getBoundingClientRect(),R=r.height*.33,z=R/(S.LAYOUT.beadR*half);put(0,REST+.01,Math.min(name.getBoundingClientRect().right-R,W-R-12),r.top+r.height*.5,z)}
  {const e=$('#thread-what'),r=e.getBoundingClientRect(),R=r.height*.25,z=R/(S.LAYOUT.beadR*half);put(3.0,3.06,phone?W*.72:W*.6,r.top+r.height*.5,z)}
  const[sx,sy,sr]=mid(slot),pad=phone?20:Math.max(24,W*.025),top=phone?60:70;
  // the slot is sticky, so between sections aim at where it rests
  const cx=sx,cy=phone?top+(sr.height-top)/2:Math.min(innerHeight,Hh)/2+14;
  HOLD.forEach(([a,b],i)=>{const n=S.ORDER[i],zz=Math.min((sr.width-2*pad)/FIT[n][0],(sr.height-top-(phone?6:80))/FIT[n][1])/half,o=S.OFFSET[n];put(a-.04,i==3?b+.1:b,cx-o[0]*zz*half,cy+o[1]*zz*half,zz)});
  const th=$('#thread-end').getBoundingClientRect(),e=$('#end'),er=e.getBoundingClientRect(),fs=parseFloat(getComputedStyle(e).fontSize),R=fs*.105,z=R/(S.LAYOUT.finalBeadR*half),x=Math.min(endX(e)+fs*.07+R,W-R-6);
  const base=er.top+er.height/2+fs*.352,ys=ndc(0,th.top+th.height*.42)[1],yb=ndc(0,base-R)[1];
  put(S.HIT.shoot,99,x,th.top+th.height*.42,z);return{tour:true,view:v,fall:(ys-yb/.987)/z,edge:phone?null:ndc(sr.left,0)[0]}} // on wide screens the string starts beside the words, not through them

function goal(){const vh=innerHeight,y=scrollY,c=e=>{const r=e.getBoundingClientRect();return r.top+y+r.height/2-vh/2},K=[[0,REST],[Math.max(1,c($('#what'))),3.03]];
  pieces.forEach((p,i)=>{const phone=innerWidth<=820,m=phone?p.getBoundingClientRect().top+y:c(p),d=vh*(phone?.38:.32);K.push([m-d,HOLD[i][0]],[m+d,HOLD[i][1]])});
  if(contact.getBoundingClientRect().top<vh)return contact.getBoundingClientRect().top<vh*.45?DONE:WAIT;
  for(let i=1;i<K.length;i++)if(y<K[i][0]){const u=clamp((y-K[i-1][0])/(K[i][0]-K[i-1][0]),0,1);return lerp(K[i-1][1],K[i][1],u)}return K[K.length-1][1]}
const covered=()=>{const r=sheet.getBoundingClientRect();return r.top<=0&&r.bottom>=innerHeight};

function fade(){ // on phones the words pass under the build, so they fade before they reach it
  const phone=innerWidth<=820,edge=innerHeight*.55;for(const p of pieces){const x=p.firstElementChild,r=x.getBoundingClientRect();x.style.opacity=phone?clamp(1-(edge-r.top)/(innerHeight*.1),0,1):1;x.style.visibility=phone&&r.top<edge-innerHeight*.11?'hidden':''}}

function frame(now){requestAnimationFrame(frame);const dt=Math.min((now-last)/1000,.05),raw=now-last;last=now;fade();
  if(document.hidden)return;const g=goal();
  if(covered()){t=contact.getBoundingClientRect().top<innerHeight*2?WAIT:HOLD[3][1];return}
  if(calm.matches){const s=g<2.97?REST:g<3.3?3.03:g>=WAIT?DONE:HOLD.reduce((b,h)=>Math.abs(h[1]-g)<Math.abs(b-g)?h[1]:b,HOLD[0][1]);if(s!=t||K.size.dirty||scrollY!=seen)still=16;if(still-->0){t=s;seen=scrollY;K.size.dirty=false;const o=view();S.paint(t,{live:0,pointer:[0,0],...o})}return}
  if(Math.abs(g-t)>3)t=g; else{const top=t<REST||g==DONE?1:2.6;t+=clamp((g-t)*(1-Math.exp(-dt*9)),-top*dt,top*dt);if(t<REST&&g>=REST||g==DONE)t=Math.min(g,t+Math.max(0,dt-Math.abs((g-t)*(1-Math.exp(-dt*9)))))}
  live+=dt;for(const i of[0,1])ptr[i]+=(want[i]-ptr[i])*Math.min(1,dt*5);
  if(live>1)K.pace(raw);const o=view();S.paint(t,{live,pointer:ptr,...o})
}
// the words never wait long for the picture: they come with the bead on a fast phone, and before it on a slow one
let shown=0;const show=()=>{if(shown)return;shown=performance.now();name.offsetWidth;root.classList.add('go')};
const rest=ms=>new Promise(r=>setTimeout(r,ms));
async function start(){try{if(small){root.classList.add('quick');show();await rest(1400)}
    const ms=speed();if(ms>SLOW)throw Error('this machine would draw it blurry');if(ms>MIDDLING&&!small){show();await rest(1700)}K=await import('./kit.js');({S,FIT}=K);HOLD=S.STOPS;await document.fonts.ready;K.open(canvas);if(!calm.matches)K.tune(view);root.classList.add('live');
    if(!calm.matches&&matchMedia('(hover:hover)').matches)addEventListener('pointermove',e=>{want=[e.clientX/innerWidth*2-1,e.clientY/innerHeight*2-1]},{passive:true});
    show();const g=goal();t=g>REST+.05?g:Math.min(REST,.30+(performance.now()-shown)/1000);last=performance.now();requestAnimationFrame(frame);window.__film={get t(){return t},get q(){return K.state()},S}
  }catch(e){root.classList.remove('live');show();console.info('Showing still pictures:',e.message)}}
setTimeout(show,900);start();
