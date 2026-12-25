// A project page: its build puts itself together, then stays with the heading.
import {speed,SLOW} from './able.js';
const $=s=>document.querySelector(s),root=document.documentElement,calm=matchMedia('(prefers-reduced-motion: reduce)');
const bar=$('.bar'),sheet=$('.sheet'),slot=$('#slot'),canvas=$('#stage'),n=+document.body.dataset.scene;
const [from,to]=[[3.22,3.9],[4.22,5.12],[5.42,6.42],[6.42,7.4]][n];
let K,t=calm.matches?to:from,live=0,last=0,ptr=[0,0],want=[0,0],still=0,seen=-1;
function header(){const s=sheet.getBoundingClientRect();bar.classList.toggle('paper',s.top<=61&&s.bottom>61);bar.classList.toggle('on',scrollY>40)}
addEventListener('scroll',header,{passive:true});header();
function view(){const{w,h}=K.size,r=slot.getBoundingClientRect(),z=Math.min(r.width*.94/K.FIT[n][0],r.height*.94/K.FIT[n][1])/(h/2),o=K.S.OFFSET[n],x=r.left+r.width/2-o[0]*z*h/2,y=r.top+r.height/2+o[1]*z*h/2;
  return{view:[{a:0,b:99,x:(x-w/2)/(h/2),y:(h/2-y)/(h/2),z}],fall:.5,edge:innerWidth<=820?null:(r.left-w/2)/(h/2)}}
function frame(now){requestAnimationFrame(frame);const raw=now-last,dt=Math.min(raw/1000,.05);last=now;if(document.hidden||sheet.getBoundingClientRect().top<=0)return;
  if(calm.matches){if(K.size.dirty||scrollY!=seen){still=16;K.size.dirty=false;seen=scrollY}if(still-->0)K.S.paint(to,{live:0,pointer:[0,0],...view()});return}
  t=Math.min(to,t+dt);live+=dt;for(const i of[0,1])ptr[i]+=(want[i]-ptr[i])*Math.min(1,dt*5);
  if(live>1.5)K.pace(raw);K.S.paint(t,{live,pointer:ptr,...view()})}
(async()=>{try{if(speed()>SLOW)throw Error('this machine would draw it blurry');K=await import('./kit.js');await document.fonts.ready;K.open(canvas);if(!calm.matches)K.tune(view);root.classList.add('live');
    if(matchMedia('(hover:hover)').matches)addEventListener('pointermove',e=>{want=[e.clientX/innerWidth*2-1,e.clientY/innerHeight*2-1]},{passive:true});
    last=performance.now();requestAnimationFrame(frame)}
  catch(e){root.classList.remove('live');console.info('Showing a still picture:',e.message)}})();
