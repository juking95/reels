const P=require('./phys.js'),fs=require('fs'),R=P.rng(7),FPS=60,SUB=6,dt=1/(FPS*SUB),r=19.5;
const H=[];for(let i=0;i<220;i++){const t=i/220*Math.PI*2;H.push([540+28.6*16*Math.sin(t)**3,800-28.6*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))])}
const inside=(x,y)=>{let c=0;for(let i=0,j=H.length-1;i<H.length;j=i++){const a=H[i],b=H[j];if((a[1]>y)!=(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
let B=[{x:560,y:560,vx:260,vy:-80,r,cd:0,t0:0}],E=[],F=[],t=0,fail=0,full=0;
for(let f=0;f<60*40;f++){F.push(B.map(b=>[Math.round(b.x*4),Math.round(b.y*4)]));
 for(let s=0;s<SUB;s++){t+=dt;const add=[];for(const b of B){b.pp=0;b.vy+=900*dt;b.vx*=.9996;b.vy*=.9996;b.x+=b.vx*dt;b.y+=b.vy*dt}
  const G=new Map(),k=(x,y)=>x*1000+y;B.forEach((b,i)=>{const q=k(Math.floor(b.x/40),Math.floor(b.y/40));(G.get(q)||G.set(q,[]).get(q)).push(i)});
  for(let it=0;it<2;it++)B.forEach((b,i)=>{const cx=Math.floor(b.x/40),cy=Math.floor(b.y/40);for(let X=cx-1;X<=cx+1;X++)for(let Y=cy-1;Y<=cy+1;Y++)for(const j of G.get(k(X,Y))||[])if(j>i){const q=P.pair(b,B[j],.6);if(q>25)b.pp=q}});
  for(const b of B){let hit=0;for(let i=0;i<H.length;i++){const a=H[i],c=H[(i+1)%H.length];if(Math.abs(a[0]-b.x)<60&&Math.abs(a[1]-b.y)<60)hit=Math.max(hit,P.seg(b,a,c,.86))}
   if((hit>40||b.pp>25)&&t-b.cd>(B.length<8?.2:.62)&&!full){b.cd=t;const n=B.length+add.length;if(1){const a=Math.atan2(700-b.y,540-b.x)+(R()-.5)*1.6;let ok=0;for(let q=0;q<10&&!ok;q++){const d=40+q*9,x=b.x+Math.cos(a+q*.5)*d,y=b.y+Math.sin(a+q*.5)*d;if(inside(x,y)&&!B.some(o=>Math.hypot(o.x-x,o.y-y)<r*1.75)){ok=1;const v=420+260*R();add.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-160,r,cd:t+.1,t0:t})}}if(ok){E.push([+t.toFixed(3),'n',n+1]);fail=0}else fail++}}}
  B.push(...add)}
 // 꽉 차 가면 빈자리에 채워 넣는다
 if(B.length>300&&!full){let ok=0;for(let q=0;q<400&&!ok;q++){const x=90+R()*900,y=330+R()*900;if(inside(x,y)&&!B.some(o=>Math.hypot(o.x-x,o.y-y)<r*1.62)&&!H.some(o=>Math.hypot(o[0]-x,o[1]-y)<r*.95)){ok=1;B.push({x,y,vx:0,vy:0,r,cd:t+9,t0:t});E.push([+t.toFixed(3),'n',B.length])}}if(!ok){full=t;console.log('full',t.toFixed(2),B.length)}}
 if(full&&t>full+3.2)break}
if(!full)console.log('no full',B.length);
fs.writeFileSync('heart.js','const D='+JSON.stringify({H:H.map(p=>p.map(v=>+v.toFixed(1))),r,F,E,full,T0:B.map(b=>+b.t0.toFixed(2)),end:full+3.2})+';');fs.writeFileSync('heart.json',JSON.stringify({E,full,end:full+3.2}));
const m=[];for(let q=0;q<F.length;q+=60)m.push(F[q].length);console.log(m.join(' '))
