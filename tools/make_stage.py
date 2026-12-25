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
cut("function camera(t){","// ------------------------------------------------------------------ the string","""function camera(t){ // VIEW: [{a,b,x,y,z}] hold between a and b, glide in between. x and y are in half-heights from the centre
  const k=VIEW;let i=0;while(i<k.length-1&&t>=k[i+1].a)i++;let{x,y,z}=k[i];const n=k[i+1];if(n&&t>k[i].b){const u=SOFT(P(t,k[i].b,n.a));x=lerp(x,n.x,u);y=lerp(y,n.y,u);z=exp(lerp(Math.log(z),Math.log(n.z),u))}
  z*=exp(lerp(.95,0,SOFT(P(t,.30,1.15)))+[H.sutra,H.jira,H.kernos,H.core,H.reddit].reduce((s,h)=>s+kick(t,h,.011,18,9),0));
  const pz=lerp(6/(6-.12),6/(6.08),P(t,H.release,H.final)),roll=[[H.jira,-.008],[H.kernos,.008],[H.reddit,-.007]].reduce((s,[h,a])=>s+a*sin(PI*P(t,h-.35,h+.25)),0);
  return{x:heroX(t)-x/(z*pz),y:TY()-y/z,z,roll}}
""")
# Sutra keeps talking while you read
sub("const a=pack(),k=SOFT(P(t,H.leave+.06,H.sutra-.08)),up=smooth(P(t,H.sutra-.20,H.sutra+.02)),e=envelope(t);","const a=pack(),k=SOFT(P(t,H.leave+.06,H.sutra-.08)),up=smooth(P(t,H.sutra-.20,H.sutra+.02)),q=t+W,e=Math.max(envelope(t),(.16+.62*Math.abs(sin(W*1.9)*sin(W*.71+.6)))*smooth(P(t,H.sutra,H.sutra+.12)));")
sub("n=.5+.5*sin(t*15+i*2.3)*cos(t*8.5-i*1.27)","n=.5+.5*sin(q*9+i*2.3)*cos(q*5.5-i*1.27)")
sub(".030*sin(t*4.4+i*.8)**2","0.030*sin(q*4.4+i*.8)**2"); sub("cos(i*.55+t*1.6)","cos(i*.55+q*1.6)")
# builds breathe and follow the pointer a little
sub("const hx=heroX(t),ty=heroY(t),dz=","{const sw=smooth(P(t,H.sutra-.2,H.sutra+.2))*(1-smooth(P(t,H.breath-.1,H.breath+.1)));G=[...G];G[3]+=sw*(.045*sin(W*.55)+PTR[0]*.12);G[4]+=sw*(.028*sin(W*.43+1)-PTR[1]*.07);G[1]+=sw*.012*sin(W*.8)}\n  const hx=heroX(t),ty=heroY(t),dz=")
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
precision highp float;uniform sampler2D uCur,uHis;uniform vec4 uA;uniform float uK;uniform vec2 uRes;out vec4 o;
void main(){vec2 uv=gl_FragCoord.xy/uRes;vec4 c=texture(uCur,uv-uA.xy),a=c,b=c;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec4 s=texture(uCur,uv+vec2(x,y)*uA.zw);a=min(a,s);b=max(b,s);}
 o=mix(clamp(texture(uHis,uv),a,b),c,uK);}`;
const JIT=Array.from({length:16},(_,i)=>[2,3].map(b=>{let f=1,r=0,n=i+1;while(n){f/=b;r+=f*(n%b);n=Math.floor(n/b)}return r-.5}));let fr=0,fresh=true;
""")
i=js.index("function renderAt(")
js=js[:i]+r"""function renderAt(t){const O=fbo.obj,c=camera(t),sc=solids(t),q=prog.obj.u;gl.disable(gl.BLEND);
  common(prog.obj,O.w,O.h,c,sc,grooveAt(t));gl.uniform1f(q.uSat,isBead(t)?.78:.30);gl.uniform1f(q.uGl,glint(t)+.08*sin(W*.6));gl.uniform1f(q.uPs,t>H.jira-LEAD.jira&&t<H.jira?lerp(1,.18,smooth(P(t,H.jira-.10,H.jira))):.18);gl.uniform3f(q.uGlow,...sc.glow);gl.uniform3fv(q.uAcc,COL.accent);gl.uniform2f(q.uJit,JIT[fr%16][0],JIT[fr%16][1]);gl.uniform3f(q.uTnt,...LOOK.tint);gl.uniform3f(q.uFill,...LOOK.fill);draw(O);
  common(prog.sha,fbo.sha.w,fbo.sha.h,c,sc,0);draw(fbo.sha);
  const A=fbo['h'+fr%2],B=fbo['h'+(fr+1)%2],w=prog.acc.u;gl.useProgram(prog.acc.p);gl.viewport(0,0,VW,VH);tex(0,O.t,w.uCur);tex(1,B.t,w.uHis);gl.uniform2f(w.uRes,VW,VH);gl.uniform4f(w.uA,JIT[fr%16][0]/O.w,JIT[fr%16][1]/O.h,1/O.w,1/O.h);gl.uniform1f(w.uK,fresh?1:.14);draw(A);fresh=false;fr++;
  const u=prog.out.u;common(prog.out,VW,VH,c,sc,0);tex(0,A.t,u.uObj);tex(1,fbo.sha.t,u.uSha);
  const s=string(t),hx=heroX(t);gl.uniform1f(u.uT,t+W);gl.uniform1f(u.uGrain,C.finish.grain);gl.uniform1f(u.uVig,LOOK.vig);gl.uniform4f(u.uLook,LOOK.floor,LOOK.lineK,LOOK.dust,LOOK.shade);gl.uniform1f(u.uLight,1+.12*sin(W*1.3)+[H.strike,H.sutra,H.jira,H.kernos,H.reddit,H.final].reduce((q,h)=>q+(t>=h?.16*exp(-5*(t-h)):0),0));
  gl.uniform3fv(u.uBg,COL.canvas);gl.uniform3fv(u.uEdge,COL.canvasEdge);gl.uniform3fv(u.uThr,COL.thread);gl.uniform3fv(u.uCtr,COL.counter);gl.uniform3f(u.uTent,...s.tent);gl.uniform4f(u.uStand,...s.stand);gl.uniform1f(u.uIdle,s.idle);
  gl.uniform3f(u.uHero,(hx-c.x)*c.z,(TY()-c.y)*c.z,0);gl.uniform2f(u.uAb,0,0);gl.uniform2f(u.uSpan,Math.max(spanStart(t),EDGE==null?-99:lerp(-99,c.x+EDGE/c.z,t>H.leave+.2&&t<H.breath?1:0)),90);
  gl.uniform4f(u.uRec,t<H.breath?recess(t):1-P(t,H.shoot-.04,H.shoot),99,hx,C.finish.stringRecess);if(t>=H.breath&&t<H.shoot)gl.uniform4f(u.uRec,1,-lerp(0,3.4,SOFT(P(t,H.breath+.08,H.shoot-.02))),hx,C.finish.stringRecess);
  gl.uniform2f(u.uBore,hx,isBead(t)&&t<H.release?sc.list[0].h[0]:0);gl.uniform1f(u.uFrame,Math.round((t+W)*60)%997);draw(null)}
// ------------------------------------------------------------------ what the page uses
export const HIT=H,LAYOUT=L;
export const OFFSET=[[0,0],[.27,0],[.37,.06],[.36,.035]]; // where each build sits next to the bead's track
export function setup(canvas,keep){gl=canvas.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:!keep,preserveDrawingBuffer:!!keep});if(!gl)throw Error('no WebGL2');
  if(!gl.getExtension('EXT_color_buffer_float')&&!gl.getExtension('EXT_color_buffer_half_float'))throw Error('no float targets');gl.getExtension('OES_texture_float_linear');
  prog={obj:mk(F_OBJ),acc:mk(F_ACC),sha:mk(F_SHA),out:mk(F_OUT.replace('${TYV}',TY().toFixed(6)))};gl.bindVertexArray(gl.createVertexArray())}
export function theme(o){for(const k in o.color)COL[k]=lin(o.color[k]);ACC=COL.accent;INK=COL.ink;PLT=COL.plate;CTR=COL.counter;LOOK={...LOOK,...o.look}}
export function size(w,h,scale){VW=w;VH=h;OS=scale;gl.canvas.width=w;gl.canvas.height=h;sizeTargets()}
export function paint(t,o){W=o.live;PTR=o.pointer;VIEW=o.view;EDGE=o.edge;M.fall=o.fall;renderAt(cl(t,0,C.video.duration-1e-4))}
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
