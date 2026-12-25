"""Builds site/assets/stage.js from the intro film's own engine, so the shapes and light stay identical."""
import re
src=open("intro_src/mohit_intro_v4_source/index.html",encoding="utf8").read()
js=src[src.index('"use strict";')+len('"use strict";'):src.rindex("// ------------------------------------------------------------------ player")]
cfg=re.search(r"CONFIG-START\*/(.*?)/\*CONFIG-END",src,re.S).group(1)
def cut(a,b,new=""):
    global js
    i=js.index(a); j=js.index(b,i); js=js[:i]+new+js[j:]
def sub(a,b,n=1):
    global js
    assert js.count(a)==n,(js.count(a),a); js=js.replace(a,b)
# web timing: the board gets time to land its core before it becomes a card
for a,b in [('"reddit":6.45','"reddit":6.85'),('"breath":7.35, "shoot":7.60, "release":7.90, "final":8.10, "finalRole":8.42, "pulse":[8.9,9.6]','"breath":7.75, "shoot":8.00, "release":8.30, "final":8.50, "finalRole":8.82, "pulse":[9.3,10.0]'),('"duration":10.0','"duration":12.0')]:
    assert cfg.count(a)==1,a; cfg=cfg.replace(a,b)
cfg=re.sub(r'\n  "text": \{.*?\n  \},',"",cfg,flags=re.S); cfg=re.sub(r'\n  "font":.*?\},',"",cfg); cfg=re.sub(r'\n  "music":.*?\},',"",cfg)
sub("const C=CONFIG,H=C.hit,L=C.layout,X=C.text,VW=C.video.width,VH=C.video.height,U=VH/2; // U: pixels per world unit","const C=CONFIG,H=C.hit,L=C.layout;let VW=16,VH=9;\n// live inputs from the page: seconds since load, pointer, and where the bead should sit on screen\nlet W=0,PTR=[0,0],VIEW=null,EDGE=null;")
cut("const px=(x,y)=>","// ------------------------------------------------------------------ the journey","const M={beadHello:-.55,beadName:.85,fbx:0,fall:.6};\n")
sub("const TY=()=>px(0,L.threadY)[1];\nlet XF; // world x of the final frame's centre","const TY=()=>-.188889;\nconst XF=M.beadName+1.55+5.5;")
# camera: keep the hero at a screen point the page asks for
cut("function camera(t){","// ------------------------------------------------------------------ the string","""function camera(t,m){ // VIEW: [{a,b,x,y,z}] hold between a and b, glide in between. x and y are in half-heights from the centre
  const k=VIEW;let i=0;while(i<k.length-1&&t>=k[i+1].a)i++;let{x,y,z}=k[i];const n=k[i+1];if(n&&t>k[i].b){const u=SOFT(P(t,k[i].b,n.a));x=lerp(x,n.x,u);y=lerp(y,n.y,u);z=exp(lerp(Math.log(z),Math.log(n.z),u))}
  z*=exp(lerp(.95,0,SOFT(P(t,.30,1.15)))+along(m,q=>[H.sutra,H.jira,H.kernos,H.core,H.reddit].reduce((s,h)=>s+kick(q,h,.011,18,9),0)));
  const pz=lerp(6/(6-.12),6/(6.08),P(t,H.release,H.final)),roll=along(m,q=>[[H.jira,-.008],[H.kernos,.008],[H.reddit,-.007]].reduce((s,[h,a])=>s+a*sin(PI*P(q,h-.35,h+.25)),0));
  return{x:along(m,heroX)-x/(z*pz),y:TY()-y/z,z,roll}}
""")
# Sutra keeps talking while you read
sub("const a=pack(),k=SOFT(P(t,H.leave+.06,H.sutra-.08)),up=smooth(P(t,H.sutra-.20,H.sutra+.02)),e=envelope(t);","const a=pack(),k=SOFT(P(t,H.leave+.06,H.sutra-.08)),up=smooth(P(t,H.sutra-.20,H.sutra+.02)),q=t+W,e=Math.max(envelope(t),(.16+.62*Math.abs(sin(W*1.9)*sin(W*.71+.6)))*smooth(P(t,H.sutra,H.sutra+.12)));")
sub("n=.5+.5*sin(t*15+i*2.3)*cos(t*8.5-i*1.27)","n=.5+.5*sin(q*9+i*2.3)*cos(q*5.5-i*1.27)")
sub(".030*sin(t*4.4+i*.8)**2","0.030*sin(q*4.4+i*.8)**2"); sub("cos(i*.55+t*1.6)","cos(i*.55+q*1.6)")
# the page shows the builds in its own order, so it needs morphs the film never had
TOUR=r"""// ------------------------------------------------------------------ the tour: the page's order of builds, KERNOS, Jira, Reddit, Sutra
// each row: page time from, to, then film time from, to. how: play the film (also backwards), or morph from one film moment to another
const ROUTE=[[0,3.06,0,3.06],[3.06,3.56,3.06,5.62,'open'],[3.56,4.36,5.62,6.42],[4.36,4.80,6.42,4.70,'rails'],[4.80,5.26,4.70,5.16],[5.26,5.70,5.16,6.92,'cards'],[5.70,6.42,6.92,7.64],[6.42,6.88,7.64,3.62,'voice'],[6.88,7.40,3.62,4.14],[7.40,7.86,4.14,3.17],[7.86,8.06,3.17,8.06,'bead']];
const film=t=>({a:t,b:t,k:0}),route=t=>{const r=ROUTE.find(r=>t<r[1]);if(!r)return film(t);const u=P(t,r[0],r[1]);return r[4]?{a:r[2],b:r[3],k:SOFT(u),how:r[4]}:film(lerp(r[2],r[3],u))};
const along=(m,f)=>m.k<=0?f(m.a):m.k>=1?f(m.b):lerp(f(m.a),f(m.b),m.k); // any number that follows the film
const shut=(c,k)=>k<.02?null:{...c,ax:c.ax*k,ay:c.ay*k,r:c.r*k,d:c.d*k}; // the holes in a plate, closing
const BACK=i=>S([0,0,-.03-.01*i],[.32,.36,.016],.010,CTR,{rc:.05}); // three spare plates, out of sight behind a housing
function morph(m){if(m.k<=0)return pose(m.a);if(m.k>=1)return pose(m.b);
  const X=pose(m.a),Y=pose(m.b),A=X.a,B=Y.a,k=m.k,o=pack(),G=mixN(X.G,Y.G,k),liquid=lerp(X.liquid,Y.liquid,k),glow=mix3(X.glow||[0,0,0],Y.glow||[0,0,0],k);let cut=null;
  const turn=s=>({...s,r:[0,0,0]}),fit=s=>({...s,rb:Math.min(s.rb,Math.min(...s.h)*.998)});
  if(m.how=='open'){ // the bead squares up into the red key; the board opens behind it and the other keys spread out from it
    for(let j=1;j<NS;j++){const d=j>=9?0:.10+.02*j,e=SOFT(P(k,d,d+.72));o[j]=e<.01?hid():fit(blend({...B[j],p:[0,0,j>=9?-.03:.02],h:[.02,.02,.008],rb:.007},B[j],e))}
    o[0]=fit(blend(turn(A[0]),B[0],k));cut=shut(Y.cut,smooth(P(k,.35,1)))}
  else if(m.how=='rails'){ // the keys line up into three rails
    for(let j=0;j<9;j++)o[j]=fit(blend(A[j],B[j],k,k*1.6));for(let j=9;j<12;j++){const v=P(k,.80,1);o[j]=v>0?{...B[j],p:[B[j].p[0],B[j].p[1],lerp(.05,B[j].p[2],v)],h:B[j].h.map(x=>Math.max(x*v,.0045)),rb:B[j].rb*v,e:B[j].e*v}:A[j]}
    o[PLATE]=blend(A[PLATE],B[PLATE],k);cut={};for(const n in X.cut)cut[n]=lerp(X.cut[n],Y.cut[n],k)}
  else if(m.how=='cards'){ // the housing thins into a card, the rails settle into print, and the rest of the hand fans out
    for(let j=0;j<8;j++)o[j]=fit(blend(A[j],B[j],k,k*1.3));for(let j=9;j<12;j++){const v=1-P(k,0,.18);o[j]=v>0?{...A[j],p:[A[j].p[0],A[j].p[1],lerp(.05,A[j].p[2],v)],h:A[j].h.map(x=>Math.max(x*v,.0045)),rb:A[j].rb*v,e:A[j].e*v}:blend(BACK(j-9),B[j],P(k,.18,1))}
    o[PLATE]=blend(A[PLATE],B[PLATE],k,P(k,.25,.85));const e=smooth(P(k,.45,1));o[8]={...B[8],p:mix3([-.17,-.36,-.01],B[8].p,e),h:mix3([.02,.02,.012],B[8].h,e),c:o[PLATE].c};cut={};for(const n in X.cut)cut[n]=lerp(X.cut[n],Y.cut[n],k)}
  else if(m.how=='voice'){ // the hand folds away behind the red tile while the tiles stretch out into Sutra's voice
    for(let j=0;j<9;j++)o[j]=fit(blend(A[j],B[j],SOFT(P(k,.04*Math.abs(SEAT[j]),.84+.04*Math.abs(SEAT[j])))));for(let j=9;j<NS;j++){const e=P(k,0,.86);o[j]=e>=1?hid():fit(blend(A[j],{...A[j],p:[0,0,-.02],h:[.045,.045,.008],rb:.007,rc:.02,r:[0,0,0]},e))}
    cut=o[PLATE].h[0]>.004?shut(X.cut,1-P(k,0,.45)):null}
  else{o[0]=fit(blend(A[0],turn(B[0]),k));for(let j=1;j<9;j++)o[j]=k>.5?hid():{...A[j],h:A[j].h.map(v=>v*(1-k)),rb:A[j].rb*(1-k)}} // nine become one again
  return{a:o,cut,liquid,glow,G}}
"""
# builds breathe and follow the pointer a little
sub("function solids(t){const wa=","function pose(t){const wa=")
sub("const hx=heroX(t),ty=heroY(t),dz=","{const sw=smooth(P(t,H.sutra-.2,H.sutra+.2))*(1-smooth(P(t,H.breath-.1,H.breath+.1)));G=[...G];G[3]+=sw*(.045*sin(W*.55)+PTR[0]*.12);G[4]+=sw*(.028*sin(W*.43+1)-PTR[1]*.07);G[1]+=sw*.012*sin(W*.8)}\n  return{...st,G}}\n"+TOUR+"function solids(m){const st=morph(m),G=st.G,t=m.k<1?m.a:m.b,hx=along(m,heroX),ty=along(m,heroY),dz=")
cut("// ------------------------------------------------------------------ type: masked","// the string: how much of it shows")
sub("lerp(XF-2.0,XF+2.2,","lerp(XF-7,XF+7,")
# renderer: no text texture, any canvas size
sub("const cv=document.getElementById('stage'),gl=cv.getContext('webgl2',{antialias:false,preserveDrawingBuffer:true,alpha:false,powerPreference:'high-performance'});","let gl;")
sub("uniform sampler2D uObj,uSha,uTxt;","uniform sampler2D uObj,uSha;")
sub("float near=0.;for(int i=0;i<8;i++){float a=float(i)*.785;near=max(near,texture(uTxt,vec2(uv.x,1.-uv.y)+vec2(cos(a),sin(a))*vec2(20.)/uRes).a);}c+=uCtr*(cross*.16*(1.-near)","c+=uCtr*(cross*.11")
cut("vec4 tx=texture(uTxt","// solids, with"); sub("*(1.-tx.a)*(1.-ob.a)","*(1.-ob.a)"); sub("smoothstep(.35,1.35,vg)*(1.-tx.a)","smoothstep(.35,1.35,vg)")
sub("let prog={},fbo={},txt;","let prog={},fbo={};")
sub("fbo={obj:target(w,h,true),acc:target(w,h,true),sha:target(VW/4,VH/4,true)}","fbo={obj:target(w,h,true),h0:target(VW,VH,true),h1:target(VW,VH,true),sha:target(Math.ceil(VW/4),Math.ceil(VH/4),true)};fresh=true")
cut("const F_ACC=","const F_OUT=","""// clean edges: every frame looks through a slightly different point, and is blended into the last picture
const F_ACC=`#version 300 es
precision highp float;uniform sampler2D uCur,uHis,uMov;uniform vec4 uA;uniform float uK;uniform vec2 uRes;out vec4 o;
void main(){vec2 uv=gl_FragCoord.xy/uRes,at=(uv-uA.xy)/uA.zw;ivec2 i=ivec2(floor(at)),top=textureSize(uCur,0)-1;vec4 c=vec4(0),a=vec4(1e3),b=-a,m=vec4(0,0,-1e3,0);float ws=0.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){ivec2 q=clamp(i+ivec2(x,y),ivec2(0),top);vec4 s=texelFetch(uCur,q,0),v=texelFetch(uMov,q,0);vec2 d=vec2(q)+.5-at;float w=exp(-2.2*dot(d,d));c+=s*w;ws+=w;a=min(a,s);b=max(b,s);if(v.w>0.&&v.z>m.z)m=v;}c/=ws; // the nearest shape decides, so its whole edge moves with it
 vec2 was=uv-m.xy;bool off=any(lessThan(was,vec2(0)))||any(greaterThan(was,vec2(1))); // the same spot on the same shape, one frame ago
 o=mix(clamp(texture(uHis,was),a,b),c,off?1.:uK);}`;
const JIT=Array.from({length:16},(_,i)=>[2,3].map(b=>{let f=1,r=0,n=i+1;while(n){f/=b;r+=f*(n%b);n=Math.floor(n/b)}return r-.5}));let fr=0,fresh=true,before=null;
// how each shape moved since the last frame: a spot p on it now was at turn*p+shift then
function moved(sc){const T=[],B=[];sc.list.forEach((s,i)=>{if(i&&!(s.h[0]>.004))return;const o=before?before.sc.list[i]:s,f=s.h.map((v,k)=>v>.004&&o.h[k]>.004?cl(o.h[k]/v,.5,2):1),m=s.m,A=mul(o.m.map((v,k)=>v*f[k%3]),[m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]]),q=mv(A,s.p);T.push(A[0],A[3],A[6],A[1],A[4],A[7],A[2],A[5],A[8]);B.push(o.p[0]-q[0],o.p[1]-q[1],o.p[2]-q[2])});return[new Float32Array(T),new Float32Array(B)]}
""")
# the solids also write down how far each spot moved on screen, so smooth edges stay smooth while things move
sub("uniform vec2 uJit;","uniform vec2 uJit;uniform mat3 uTurn[N];uniform vec3 uShift[N];uniform vec4 uCam0;")
sub("uniform float uSat,uGl,uPs;out vec4 o;","uniform float uSat,uGl,uPs;layout(location=0) out vec4 o;layout(location=1) out vec4 mov;")
sub("rd=normalize(vec3(u,-D));o=vec4(0);","rd=normalize(vec3(u,-D));o=vec4(0);mov=vec4(0);")
sub("alb/=ws;em/=ws;","alb/=ws;em/=ws;\n {vec3 b=uTurn[id]*p+uShift[id];vec2 s=rot(uCam0.w)*((b.xy-uCam0.xy)*D/(D-b.z))*uCam0.z;mov=vec4((gl_FragCoord.xy+uJit-.5*uRes-s*.5*uRes.y)/uRes,p.z,1);}")
sub("for(const k in fbo){gl.deleteTexture(fbo[k].t);","for(const k in fbo){gl.deleteTexture(fbo[k].t);if(fbo[k].mov)gl.deleteTexture(fbo[k].mov);")
sub("fresh=true}\nfunction common","{const O=fbo.obj,t=O.mov=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA16F,O.w,O.h,0,gl.RGBA,gl.HALF_FLOAT,null);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);gl.bindFramebuffer(gl.FRAMEBUFFER,O.f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT1,gl.TEXTURE_2D,t,0);gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1])}fresh=true}\nfunction common")

i=js.index("function renderAt(")
js=js[:i]+r"""function renderAt(p,m){const O=fbo.obj,c=camera(p,m),sc=solids(m),t=m.k<1?m.a:m.b,beady=along(m,x=>isBead(x)?1:0),q=prog.obj.u;gl.disable(gl.BLEND);
  common(prog.obj,O.w,O.h,c,sc,along(m,grooveAt));gl.uniform1f(q.uSat,lerp(.30,.78,beady));gl.uniform1f(q.uGl,along(m,glint)+.08*sin(W*.6));gl.uniform1f(q.uPs,t>H.jira-LEAD.jira&&t<H.jira?lerp(1,.18,smooth(P(t,H.jira-.10,H.jira))):.18);gl.uniform3f(q.uGlow,...sc.glow);gl.uniform3fv(q.uAcc,COL.accent);gl.uniform2f(q.uJit,JIT[fr%16][0],JIT[fr%16][1]);gl.uniform3f(q.uTnt,...LOOK.tint);gl.uniform3f(q.uFill,...LOOK.fill);if(fresh)before=null;{const[T,B]=moved(sc),k=before?before.c:c;gl.uniformMatrix3fv(q.uTurn,false,T);gl.uniform3fv(q.uShift,B);gl.uniform4f(q.uCam0,k.x,k.y,k.z,k.roll)}before={sc,c};draw(O);
  common(prog.sha,fbo.sha.w,fbo.sha.h,c,sc,0);draw(fbo.sha);
  const A=fbo['h'+fr%2],B=fbo['h'+(fr+1)%2],w=prog.acc.u;gl.useProgram(prog.acc.p);gl.viewport(0,0,VW,VH);tex(0,O.t,w.uCur);tex(1,B.t,w.uHis);tex(2,O.mov,w.uMov);gl.uniform2f(w.uRes,VW,VH);gl.uniform4f(w.uA,JIT[fr%16][0]/O.w,JIT[fr%16][1]/O.h,1/O.w,1/O.h);gl.uniform1f(w.uK,fresh?1:.14);draw(A);fresh=false;fr++;
  const u=prog.out.u;common(prog.out,VW,VH,c,sc,0);tex(0,A.t,u.uObj);tex(1,fbo.sha.t,u.uSha);
  const s0=string(m.a),s1=string(m.b),s={tent:mixN(s0.tent,s1.tent,m.k),stand:mixN(s0.stand,s1.stand,m.k),idle:lerp(s0.idle,s1.idle,m.k)},hx=along(m,heroX);gl.uniform1f(u.uT,t+W);gl.uniform1f(u.uGrain,C.finish.grain);gl.uniform1f(u.uVig,LOOK.vig);gl.uniform4f(u.uLook,LOOK.floor,LOOK.lineK,LOOK.dust,LOOK.shade);gl.uniform1f(u.uLight,1+.12*sin(W*1.3)+along(m,x=>[H.strike,H.sutra,H.jira,H.kernos,H.reddit,H.final].reduce((q,h)=>q+(x>=h?.16*exp(-5*(x-h)):0),0)));
  gl.uniform3fv(u.uBg,COL.canvas);gl.uniform3fv(u.uEdge,COL.canvasEdge);gl.uniform3fv(u.uThr,COL.thread);gl.uniform3fv(u.uCtr,COL.counter);gl.uniform3f(u.uTent,...s.tent);gl.uniform4f(u.uStand,...s.stand);gl.uniform1f(u.uIdle,s.idle);
  gl.uniform3f(u.uHero,(hx-c.x)*c.z,(TY()-c.y)*c.z,0);gl.uniform2f(u.uAb,0,0);gl.uniform2f(u.uSpan,Math.max(spanStart(t),EDGE==null?-99:lerp(c.x-1.2*VW/VH/c.z,c.x+EDGE/c.z,smooth(P(p,H.leave,H.leave+.3))*(1-smooth(P(p,7.45,7.85))))),90);
  gl.uniform4f(u.uRec,along(m,x=>x<H.breath?recess(x):1-P(x,H.shoot-.04,H.shoot)),99,hx,C.finish.stringRecess);
  gl.uniform2f(u.uBore,hx,t<H.release?sc.list[0].h[0]*beady:0);gl.uniform1f(u.uFrame,Math.round((t+W)*60)%997);draw(null)}
// ------------------------------------------------------------------ what the page uses
export const HIT=H,LAYOUT=L;
export const OFFSET=[[0,0],[.27,0],[.37,.06],[.36,.035]]; // where each build sits next to the bead's track
export function setup(canvas,keep){gl=canvas.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:!keep,preserveDrawingBuffer:!!keep});if(!gl)throw Error('no WebGL2');
  if(!gl.getExtension('EXT_color_buffer_float')&&!gl.getExtension('EXT_color_buffer_half_float'))throw Error('no float targets');gl.getExtension('OES_texture_float_linear');
  prog={obj:mk(F_OBJ),acc:mk(F_ACC),sha:mk(F_SHA),out:mk(F_OUT.replace('${TYV}',TY().toFixed(6)))};gl.bindVertexArray(gl.createVertexArray())}
export function theme(o){for(const k in o.color)COL[k]=lin(o.color[k]);ACC=COL.accent;INK=COL.ink;PLT=COL.plate;CTR=COL.counter;LOOK={...LOOK,...o.look}}
export function size(w,h,scale){VW=w;VH=h;OS=scale;gl.canvas.width=w;gl.canvas.height=h;sizeTargets()}
export function paint(t,o){W=o.live;PTR=o.pointer;VIEW=o.view;EDGE=o.edge;M.fall=o.fall;const p=cl(t,0,C.video.duration-1e-4);renderAt(p,o.tour?route(p):film(p))} // t is film time, or page time on the tour
export const ORDER=[2,1,3,0],STOPS=[[3.58,4.36],[4.82,5.24],[5.72,6.42],[6.90,7.40]]; // the tour: which build, and when it holds
const one4=new Uint8Array(4);export const flush=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,one4); // waits for the picture to be done
"""
# themes: every colour, and the tint of the studio light, comes from the page
sub("COL=Object.fromEntries(Object.entries(C.color).map(([k,v])=>[k,lin(v)]));","COL=Object.fromEntries(Object.entries(C.color).map(([k,v])=>[k,lin(v)]));let LOOK={tint:[1,1,1],fill:[1,1,1],vig:C.finish.vignette,floor:.26,lineK:.11,dust:.2,shade:.62};")
sub("const ACC=COL.accent,INK=COL.ink,PLT=COL.plate,CTR=COL.counter,","let ACC=COL.accent,INK=COL.ink,PLT=COL.plate,CTR=COL.counter;const ")
sub("uniform vec3 uGlow,uAcc;uniform float uSat","uniform vec3 uGlow,uAcc,uTnt;uniform vec3 uFill;uniform float uSat")
sub("vec3 c=mix(vec3(.012,.030,.026),vec3(.10,.17,.15),smoothstep(-.35,1.,r.y));","vec3 c=mix(vec3(.012,.030,.026),vec3(.10,.17,.15),smoothstep(-.35,1.,r.y))*uFill;")
sub("c+=vec3(.55,1.05,.88)*mix(","c+=vec3(.55,1.05,.88)*uTnt*mix(")
sub("+vec3(.30,.39,.35)*(.60+.40*n.y)*ao+vec3(.030,.040,.034)*max(-n.y,0.))","+vec3(.30,.39,.35)*uFill*(.60+.40*n.y)*ao+vec3(.030,.040,.034)*uFill*max(-n.y,0.))")
sub("c+=vec3(.50,.95,.80)*rim","c+=vec3(.50,.95,.80)*uTnt*rim")
sub("uniform float uT,uGrain,uVig,uLight;","uniform float uT,uGrain,uVig,uLight;uniform vec4 uLook;")
sub("vec3 c=mix(uEdge,uBg,.26+.70*pool);","vec3 c=mix(uEdge,uBg,uLook.x+(.96-uLook.x)*pool);")
sub("c+=uCtr*(cross*.11+big*.018)*fade*(.35+.65*pool);","c=mix(c,uCtr,clamp((cross*uLook.y+big*uLook.y*.16)*fade*(.35+.65*pool),0.,1.));")
sub("float shade=mix(1.,sh.x,.62)*mix(1.,sh.y,.38);","float shade=mix(1.,sh.x,uLook.w)*mix(1.,sh.y,.61*uLook.w);")
sub("c+=uCtr*(.20-.05*fk)*smoothstep(rad,rad*.35,d)*(1.-ob.a)*(.4+.6*sin(uT*2.+h*40.)*.5+.3)*pool;","c=mix(c,uCtr,clamp(uLook.z*(1.-.25*fk)*smoothstep(rad,rad*.35,d)*(1.-ob.a)*(.4+.6*sin(uT*2.+h*40.)*.5+.3)*pool,0.,1.));")
js=re.sub(r"[ \t]*;?PLATE=12,S=",lambda m:m.group(0),js)
out="// Bead, string and builds from Mohit's intro film. Generated by tools/make_stage.py, do not edit by hand.\nconst CONFIG="+cfg+";\n"+js.strip()+"\n"
open("site/assets/stage.js","w",encoding="utf8",newline="\n").write(out)
print(len(out)); print([w for w in ["drawText","tc.","uTxt","X.","U)","setFont","px("] if w in re.sub(r"uniform.*","",out)])
