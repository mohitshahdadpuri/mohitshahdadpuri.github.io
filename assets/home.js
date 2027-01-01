// Scroll decides which build you see. The page's own elements decide where it sits. Still pictures come first, always;
// the live scene has to prove itself out of sight before it takes their place.
import {no} from './able.js';
const $=s=>document.querySelector(s),root=document.documentElement,calm=matchMedia('(prefers-reduced-motion: reduce)');
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const name=$('#name'),hero=$('.hero');root.dataset.ready='1';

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
function header(){const s=sheet.getBoundingClientRect(),y=61;bar.classList.toggle('paper',s.top<=y&&s.bottom>y);bar.classList.toggle('on',name.getBoundingClientRect().top<62)}
addEventListener('scroll',header,{passive:true});header();

// ---- projects: which one the scroll has reached
const pin=$('#pin'),pieces=[...document.querySelectorAll('.piece')],jumps=[...document.querySelectorAll('.jump a')],marks=[...document.querySelectorAll('.mark')];let now=0;
function pick(){const step=(work.offsetHeight-pin.offsetHeight)/3,k=clamp(Math.round(-work.getBoundingClientRect().top/step),0,3);if(k==now)return;now=k;pieces.forEach((p,i)=>p.classList.toggle('on',i==k));jumps.forEach((a,i)=>{a.classList.toggle('on',i==k);i==k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})}
addEventListener('scroll',pick,{passive:true});addEventListener('resize',pick);pick();
// the tabs leave with the last project, so they never sit over the next section
const tabs=$('.jump'),gone=()=>tabs.classList.toggle('out',pin.getBoundingClientRect().top<-1);addEventListener('scroll',gone,{passive:true});addEventListener('resize',gone);gone();
pieces.forEach((p,i)=>p.addEventListener('focusin',()=>{if(i!=now)marks[i].scrollIntoView({behavior:'instant'})})); // keyboard and screen readers reach all four
// a page key moves one project, never two: a page is taller than the scroll one project takes
addEventListener('keydown',e=>{const k=e.key,dn=k=='PageDown'||(k==' '&&!e.shiftKey),up=k=='PageUp'||(k==' '&&e.shiftKey);
  if(!(dn||up)||e.defaultPrevented||e.altKey||e.ctrlKey||e.metaKey||e.target.closest('input,textarea,select,button,[contenteditable]'))return;
  const r=work.getBoundingClientRect();if(r.top>1||r.bottom<innerHeight-1)return;const k2=now+(dn?1:-1);if(k2<0||k2>3)return;
  e.preventDefault();marks[k2].scrollIntoView({behavior:calm.matches?'instant':'smooth'})});

// ---- the still ball sits where the live one will be
const heroX=()=>{const h=$('#thread-hero').getBoundingClientRect(),R=h.height*.33;return Math.min(name.getBoundingClientRect().right-R,innerWidth-R-12)-h.left};
const ball=()=>$('#thread-hero').style.setProperty('--ball',heroX()+'px');ball();addEventListener('resize',ball);document.fonts.ready.then(ball);
requestAnimationFrame(()=>root.classList.add('go')); // the words never wait for anything

// ---- the live scene
const canvas=$('#stage'),slot=$('#slot'),end=$('#end');let K,S,FIT,HOLD=[];
const PAGE=[1,0,2,3]; // the film builds Sutra for Jira, KERNOS, KERNOS for Reddit, Sutra; the page lists KERNOS first
const HERO=2.9,WHAT=3.03,OPEN=3.08,WAIT=8.06,DONE=10.6; // moments of the film: resting, on the second string, about to open, waiting above the last heading, landed
let at='',t=HERO,dip=0,live=0,last=0,ptr=[0,0],want=[0,0];
const box=e=>e.getBoundingClientRect(),mid=e=>{const r=box(e);return[r.left+r.width/2,r.top+r.height/2,r]};
const ndc=(x,y)=>[(x-K.size.w/2)/(K.size.h/2),(K.size.h/2-y)/(K.size.h/2)];
function endX(e){const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().right}
const beside=matchMedia('(min-width:821px),(max-height:480px) and (min-width:480px)'); // words beside the picture, as in site.css
const covered=()=>{const r=box(sheet);return r.top<=0&&r.bottom>=innerHeight};

// where on the page are we: the opening, the second string, one of the projects, or the end
function place(){const vh=innerHeight;if(box(contact).top<vh)return'end';if(box(work).top<vh*(at>0?.68:.6))return String(now+1);return mid($('#thread-hero'))[1]+mid($('#thread-what'))[1]<vh*(at=='what'?1.1:1)?'what':'hero'}
const goal=z=>z=='hero'?HERO:z=='what'?WHAT:z=='end'?(box(contact).top<innerHeight*.45?DONE:WAIT):HOLD[z-1][1];
const from=(z,old)=>z=='end'?WAIT:!(z>0)?goal(z):z==1&&!(old>0)&&old!='end'?OPEN:HOLD[z-1][old>z||old=='end'?1:0];

function view(z){const half=K.size.h/2,put=(a,b,x,y,zoom)=>{const p=ndc(x,y);return{a,b,x:p[0],y:p[1],z:zoom}};let v=[],fall=.5,edge=null;
  if(z=='hero'){const[,y,r]=mid($('#thread-hero'));v=[put(0,99,r.left+heroX(),y,r.height*.33/(S.LAYOUT.beadR*half))]}
  else if(z=='what'){const[,y,r]=mid($('#thread-what'));v=[put(0,99,K.size.w*(innerWidth<=820?.72:.6),y,r.height*.25/(S.LAYOUT.beadR*half))]}
  else if(z=='end'){const th=box($('#thread-end')),er=box(end),fs=parseFloat(getComputedStyle(end).fontSize),R=fs*.105,zz=R/(S.LAYOUT.finalBeadR*half),y=th.top+th.height*.42,x=Math.min(endX(end)+fs*.07+R,K.size.w-R-6);
    v=[put(0,99,x,y,zz)];fall=(ndc(0,y)[1]-ndc(0,er.top+er.height/2+fs*.352-R)[1]/.987)/zz}
  else{const[x,y,r]=mid(slot);v=S.STOPS.map(([a,b],i)=>{const n=S.ORDER[i],px=Math.min(r.width*.95/FIT[n][0],r.height*.9/FIT[n][1]),o=S.OFFSET[n];return put(i?a-.04:0,i==3?99:b,x-o[0]*px,y+o[1]*px,px/half)});if(beside.matches)edge=ndc(r.left,0)[0]} // the string starts beside the words, not through them
  return{tour:true,view:v,fall,edge}}

// next door: let one build turn into the other. Anywhere further, or late: a quick fade, then the right one
function follow(dt,time){const z=place();
  if(!at){at=z;t=goal(z)==DONE?WAIT:goal(z)}
  if(z!=at&&!dip){if(z>0&&at>0&&Math.abs(z-at)==1&&Math.abs(goal(z)-t)<1.3&&(goal(z)-t)*(z-at)>0)at=z;else{dip=time;canvas.classList.add('dip')}}
  if(dip&&time-dip>100){const old=at;at='';at=place();t=from(at,old);dip=0;canvas.classList.remove('dip')}
  const g=goal(at);if(g<t)t=at=='end'?g:Math.max(g,t-3*dt);else t=Math.min(g,t+dt*(at>0&&t<HOLD[at-1][0]?1.7:1))}
function frame(time){if(!root.classList.contains('live'))return;requestAnimationFrame(frame);const raw=time-last,dt=Math.min(raw/1000,.05);last=time;
  if(document.hidden){K.unwatch();return}K.watch();if(covered()){at='';dip=0;canvas.classList.remove('dip');return}
  follow(dt,time);live+=dt;for(const i of[0,1])ptr[i]+=(want[i]-ptr[i])*Math.min(1,dt*5);
  if(live>1)K.pace(raw);S.paint(t,{live,pointer:ptr,...view(at)})}
document.addEventListener('visibilitychange',()=>{last=performance.now()});

async function start(){const why=no();if(why){root.dataset.pictures='still';console.info('Showing still pictures:',why);return}
  try{K=await import('./kit.js');({S,FIT}=K);HOLD=PAGE.map(f=>S.STOPS[f]);await document.fonts.ready;await K.quiet();K.open(canvas);const here=()=>{at='';at=place();t=goal(at);return view(at)};K.tune(()=>view('1'));
    const late=await K.rehearse(l=>S.paint((here(),t),{live:l,pointer:[0,0],...view(at)}));if(late>.1)throw Error(Math.round(late*100)+'% of rehearsal frames were late');
    await K.quiet();live=1;last=performance.now();S.paint((here(),t),{live,pointer:ptr,...view(at)});root.classList.add('live');K.note('live',Math.round(late*100)+'% late');
    if(matchMedia('(hover:hover)').matches)addEventListener('pointermove',e=>{want=[e.clientX/innerWidth*2-1,e.clientY/innerHeight*2-1]},{passive:true});
    requestAnimationFrame(frame);window.__film={get t(){return t},get at(){return at},get q(){return K.state()},get notes(){return K.notes},S}
  }catch(e){root.classList.remove('live');root.dataset.pictures='still';console.info('Showing still pictures:',e.message)}}
('requestIdleCallback'in window?f=>requestIdleCallback(f,{timeout:800}):f=>setTimeout(f,300))(start);
