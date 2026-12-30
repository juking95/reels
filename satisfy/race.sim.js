const P=require('./phys.js'),fs=require('fs'),FPS=60,SUB=8,dt=1/(FPS*SUB),r=33,GOAL=6560;
const W=[[[50,-400],[50,6150]],[[1030,-400],[1030,6150]]],PG=[],SP=[];
for(let j=0;j<8;j++)for(let i=0;i<(j%2?5:6);i++)PG.push([140+i*160+(j%2?80:0),620+j*140,17]);
[[1,1880],[0,2130],[1,2380],[0,2630]].forEach(([l,y])=>W.push(l?[[50,y],[720,y+150]]:[[1030,y],[360,y+150]]));
[[310,3130],[770,3130],[540,3480],[270,3830],[810,3830]].forEach(([x,y],i)=>SP.push([x,y,165,(i%2?1:-1)*(1.7+.25*i)]));
for(let j=0;j<7;j++)for(let i=0;i<(j%2?4:5);i++)PG.push([160+i*190+(j%2?95:0),4330+j*165,j%3==1?34:20]);
W.push([[50,5620],[400,5900]],[[1030,5620],[680,5900]],[[50,6150],[430,6330]],[[1030,6150],[650,6330]],[[430,6330],[430,6500]],[[650,6330],[650,6500]]);
function run(seed,keep){const R=P.rng(seed),B=Array.from({length:6},(_,i)=>({x:165+i*150,y:330+R()*20,vx:(R()-.5)*160,vy:0,r,id:i,done:0}));const F=[],E=[],O=[];let t=0,lead=[];
 for(let f=0;f<60*45;f++){if(keep)F.push(B.map(b=>[Math.round(b.x),Math.round(b.y)]));for(let s=0;s<SUB;s++){t+=dt;if(t<1.3)continue;for(const b of B){if(b.done)continue;b.vy+=1050*dt;const v=Math.hypot(b.vx,b.vy);if(v>1150){b.vx*=1150/v;b.vy*=1150/v}b.x+=b.vx*dt;b.y+=b.vy*dt}
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(!B[i].done&&!B[j].done)P.pair(B[i],B[j],.6);
  for(const b of B){if(b.done)continue;let h=0;for(const w of W)if(b.y>Math.min(w[0][1],w[1][1])-50&&b.y<Math.max(w[0][1],w[1][1])+50)h=Math.max(h,P.seg(b,w[0],w[1],.45));for(const p of PG)if(Math.abs(p[1]-b.y)<90){const q=P.peg(b,p,.62);if(q>30){b.vx+=(R()-.5)*90}h=Math.max(h,q)}
   for(const [x,y,L,w] of SP)if(Math.abs(y-b.y)<230)for(const k of [0,1]){const a=w*t+k*Math.PI/2,c=Math.cos(a),z=Math.sin(a),dx=b.x-x,dy=b.y-y;h=Math.max(h,P.seg(b,[x-c*L,y-z*L],[x+c*L,y+z*L],.4,-w*dy,w*dx))}
   if(h>90&&keep&&t-(b.lh||0)>.05){b.lh=t;E.push([+t.toFixed(3),'h',b.id,Math.round(b.x),Math.round(b.y),Math.round(h)])}
   if(b.y>GOAL-90){b.done=t;O.push([b.id,+t.toFixed(2)])}}}
  if(f%30==0)lead.push(B.slice().sort((a,b)=>(b.done?1e6-b.done:b.y)-(a.done?1e6-a.done:a.y)).map(b=>b.id));
  if(O.length&&t>O[0][1]+3.4)break;if(t>30)return null}
 return O.length?{F,E,O,t,lead}:null}
let best;for(let s=1;s<4000;s++){const z=run(s);if(!z)continue;const w=z.O[0][0],n=z.lead.length,at=q=>z.lead[Math.floor(n*q)].indexOf(w),T=z.O[0][1];if(T<15||T>23)continue;const ch=z.lead.reduce((a,l,i)=>a+(i&&l[0]!=z.lead[i-1][0]),0),g=z.O[1]?z.O[1][1]-T:3;const sc=at(.35)*2+at(.55)*3+at(.7)*2+ch*.8-Math.min(3,g)*2.5+(z.O.length>=3?2:0);if(!best||sc>best[0]){best=[sc,s];console.log(s,sc.toFixed(1),'time',T,'winner',w,'pos',at(.35),at(.55),at(.7),'changes',ch,'gap',g.toFixed(2))}}
const z=run(best[1],1);const o={F:z.F,E:z.E,O:z.O,W,PG,SP,r,GOAL,end:z.O[0][1]+3.2};fs.writeFileSync('race.js','const D='+JSON.stringify(o)+';');fs.writeFileSync('race.json',JSON.stringify({E:z.E,O:z.O,end:o.end}));console.log(z.O)
