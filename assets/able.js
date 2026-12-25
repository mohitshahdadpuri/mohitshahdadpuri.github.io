// Everyone gets still pictures first. These are the quick reasons to stay with them, before the 3D scene is even downloaded.
export const SLOW=14; // ms for the test drawing. A 2024 phone takes 3 to 4, a budget phone from 2020 about 29
const note='pictures';
const small=(navigator.deviceMemory||8)<=4; // likely a budget phone
export function no(){if(matchMedia('(prefers-reduced-motion: reduce)').matches)return'asked for less motion';if(navigator.connection?.saveData)return'asked for less data';if(small)return'4 GB of memory or less';if(new URLSearchParams(location.search).has('still'))return'asked for stills';const ms=speed();return ms>SLOW?'speed test '+ms.toFixed(1)+' ms':''}
function speed(){try{if(sessionStorage.getItem(note)=='still')return Infinity}catch{}const v=test();if(v>SLOW)try{sessionStorage.setItem(note,'still')}catch{}return v} // the answer lasts for this visit
function test(){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('webgl2',{antialias:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:true});if(!g)return Infinity;
  const p=g.createProgram(),add=(k,s)=>{const h=g.createShader(k);g.shaderSource(h,'#version 300 es\nprecision highp float;'+s);g.compileShader(h);g.attachShader(p,h)};
  add(g.VERTEX_SHADER,'void main(){gl_Position=vec4(vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.,0,1);}');
  add(g.FRAGMENT_SHADER,'uniform float k;out vec4 o;void main(){vec3 p=vec3(gl_FragCoord.xy*.01,k);float d=0.;for(int i=0;i<360;i++){p=abs(p.yzx)*1.01-vec3(.31,.17,.23);d+=length(max(p,0.))+min(p.x,p.y);}o=vec4(fract(d));}');
  g.linkProgram(p);g.useProgram(p);const u=g.getUniformLocation(p,'k'),px=new Uint8Array(4),t=[];g.bindVertexArray(g.createVertexArray());
  for(let i=0;i<5;i++){const a=performance.now();g.uniform1f(u,i*.1);g.drawArrays(g.TRIANGLES,0,3);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);t.push(performance.now()-a);if(i==2&&Math.min(t[1],t[2])>SLOW*1.5)break}
  g.getExtension('WEBGL_lose_context')?.loseContext();return Math.min(...t.slice(1))}
