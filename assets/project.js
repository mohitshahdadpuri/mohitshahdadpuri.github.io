// A project page: the build stays with the heading. A still picture first, then the live one if this device can draw it on time.
import {no} from './able.js';
const beside=matchMedia('(min-width:821px),(max-height:480px) and (min-width:480px)'); // words beside the picture, as in site.css
const $=s=>document.querySelector(s),root=document.documentElement,bar=$('.bar'),sheet=$('.sheet'),slot=$('#slot'),canvas=$('#stage'),n=+document.body.dataset.scene;
let K,live=0,last=0,ptr=[0,0],want=[0,0];
function header(){const s=sheet.getBoundingClientRect();bar.classList.toggle('paper',s.top<=61&&s.bottom>61);bar.classList.toggle('on',$('h1').getBoundingClientRect().top<62)}
addEventListener('scroll',header,{passive:true});header();
function view(){const{w,h}=K.size,r=slot.getBoundingClientRect(),px=Math.min(r.width*.95/K.FIT[n][0],r.height*.9/K.FIT[n][1]),o=K.S.OFFSET[n],x=r.left+r.width/2-o[0]*px,y=r.top+r.height/2+o[1]*px;
  return{tour:true,view:[{a:0,b:99,x:(x-w/2)/(h/2),y:(h/2-y)/(h/2),z:px/(h/2)}],fall:.5,edge:!beside.matches?null:(r.left-w/2)/(h/2)}}
const draw=l=>K.S.paint(K.S.STOPS[K.S.ORDER.indexOf(n)][1],{live:l,pointer:ptr,...view()});
function frame(now){if(!root.classList.contains('live'))return;requestAnimationFrame(frame);const raw=now-last,dt=Math.min(raw/1000,.05);last=now;if(document.hidden){K.unwatch();return}K.watch();if(sheet.getBoundingClientRect().top<=0)return;
  live+=dt;for(const k of[0,1])ptr[k]+=(want[k]-ptr[k])*Math.min(1,dt*5);if(live>1)K.pace(raw);draw(live)}
document.addEventListener('visibilitychange',()=>{last=performance.now()});
async function start(){const why=no();if(why){root.dataset.pictures='still';console.info('Showing a still picture:',why);return}
  try{K=await import('./kit.js');await document.fonts.ready;await K.quiet();K.open(canvas);K.tune(view);const late=await K.rehearse(draw);if(late>.1)throw Error(Math.round(late*100)+'% of rehearsal frames were late');
    await K.quiet();live=1;last=performance.now();draw(live);root.classList.add('live');K.note('live',Math.round(late*100)+'% late');
    if(matchMedia('(hover:hover)').matches)addEventListener('pointermove',e=>{want=[e.clientX/innerWidth*2-1,e.clientY/innerHeight*2-1]},{passive:true});
    requestAnimationFrame(frame);window.__film={get q(){return K.state()},get notes(){return K.notes},S:K.S}}
  catch(e){root.classList.remove('live');root.dataset.pictures='still';console.info('Showing a still picture:',e.message)}}
('requestIdleCallback'in window?f=>requestIdleCallback(f,{timeout:800}):f=>setTimeout(f,300))(start);
