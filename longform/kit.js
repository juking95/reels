// 2D 그림 도구 (longform 공용)
const W=1920,H=1080,cv=document.querySelector('canvas'),g=cv.getContext('2d');cv.width=W;cv.height=H;
const C=x=>Math.max(0,Math.min(1,x)),mn=(a,b,p)=>a+(b-a)*C(p),io=p=>{p=C(p);return p*p*(3-2*p)},out=p=>1-Math.pow(1-C(p),3),inn=p=>C(p)**3,back=p=>{p=C(p)-1;return 1+2.7*p*p*p+1.7*p*p},S=Math.sin,PI=Math.PI;
const seg=(t,a,b)=>C((t-a)/(b-a)),R=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const lg=(x0,y0,x1,y1,...s)=>{const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>q.addColorStop(i/(s.length-1),c));return q},rg=(x,y,r,...s)=>{const q=g.createRadialGradient(x,y,0,x,y,r);s.forEach((c,i)=>q.addColorStop(i/(s.length-1),c));return q};
const at=(x,y,f,sx=1,sy=sx,r=0)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(sx,sy);f();g.restore()},al=(a,f)=>{g.save();g.globalAlpha*=C(a);f();g.restore()},sh=(b,y,c,f)=>{g.save();g.shadowBlur=b;g.shadowOffsetY=y;g.shadowColor=c;f();g.restore()};
const fl=c=>{g.fillStyle=c;g.fill()},st=(c,w)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()};
const el=(x,y,a,b=a,r=0,s=0,e=7)=>{g.beginPath();g.ellipse(x,y,Math.abs(a),Math.abs(b),r,s,e)},rr=(x,y,w,h,r=10)=>{g.beginPath();g.roundRect(x,y,w,h,r)},bx=(c,x=0,y=0,w=W,h=H)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},ph=(d)=>{const p=new Path2D(d);return p},pf=(d,c)=>{g.fillStyle=c;g.fill(new Path2D(d))},ps=(d,c,w)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke(new Path2D(d))};
const glow=(x,y,r,c,a=1)=>{g.save();g.globalCompositeOperation='lighter';g.globalAlpha*=a;g.fillStyle=rg(x,y,r,c,'rgba(0,0,0,0)');g.fillRect(x-r,y-r,2*r,2*r);g.restore()};
const tx=(s,x,y,z,c,o={})=>{g.save();g.font=`${o.w||600} ${z}px ${o.f||'F'}`;g.textAlign=o.a||'center';g.textBaseline='middle';if(o.s){g.lineJoin='round';g.strokeStyle=o.s;g.lineWidth=o.sw||14;g.strokeText(s,x,y)}g.fillStyle=c;g.fillText(s,x,y);g.restore()};
const cam=(x,y,z,r,f)=>{g.save();g.translate(W/2,H/2);g.scale(z,z);g.rotate(r);g.translate(-x,-y);f();g.restore()};
// 종이 질감
const gr=document.createElement('canvas');gr.width=gr.height=512;{const q=gr.getContext('2d'),d=q.createImageData(512,512);for(let i=0;i<512*512;i++){const v=R(i)*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}q.putImageData(d,0,0)}
const finish=(t,v=.55)=>{g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=.2;const k=Math.floor(t*12);g.fillStyle=g.createPattern(gr,'repeat');g.translate(-R(k)*500,-R(k+9)*500);g.fillRect(0,0,W+520,H+520);g.restore();g.fillStyle=(()=>{const q=g.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,H*1.08);q.addColorStop(0,'rgba(6,4,22,0)');q.addColorStop(1,`rgba(6,4,22,${v})`);return q})();g.fillRect(0,0,W,H)};
// 주인공: 작은 빛
const spark=(x,y,r,o={})=>{const {lx=0,ly=0,b=1,m='smile',sq=1,a=1,brow=0,t=0,hue='#7ff5df',tilt=0}=o;g.save();g.globalAlpha*=a;glow(x,y,r*4.2,'rgba(70,230,205,.55)',.8+.1*S(t*5));g.translate(x,y);g.rotate(tilt);g.scale(1/Math.sqrt(sq),sq);
 g.beginPath();for(let i=0;i<=60;i++){const q=i/60*PI*2,w=r*(1+.025*S(q*3+t*3)+.02*S(q*5-t*4.2)),tip=Math.max(0,-S(q))**6*r*.42;g.lineTo(Math.cos(q)*w+S(t*3)*tip*.22,S(q)*w-tip)}g.closePath();sh(r*.5,0,'rgba(90,255,225,.9)',()=>fl(rg(-r*.25,-r*.35,r*1.7,'#f3fffb','#b5fff0',hue,'#23b7ab')));
 const e=(s)=>{at(s*r*.36+lx*r*.13,-r*.02+ly*r*.12,()=>{el(0,0,r*.15,r*.215*Math.max(.07,b));fl('#0c2436');if(b>.4){el(-r*.045,-r*.08,r*.055);fl('#fff');el(r*.05,r*.075,r*.026);fl('rgba(255,255,255,.75)')}if(brow){const brow=Math.abs(o.brow);g.beginPath();g.moveTo(-r*.15,-r*.33-s*brow*r*.07);g.lineTo(r*.15,-r*.33+s*brow*r*.07);st('#0f5a62',r*.055)}})};e(-1);e(1);
 at(lx*r*.13,r*.33+ly*r*.1,()=>{g.beginPath();if(m=='smile'){g.arc(0,-r*.09,r*.14,.35,PI-.35);st('#0c2436',r*.05)}else if(m=='o'){g.ellipse(0,0,r*.075,r*.1,0,0,7);fl('#0c2436')}else if(m=='big'){g.arc(0,-r*.07,r*.19,0,PI);g.closePath();fl('#0c2436');g.beginPath();g.ellipse(0,r*.055,r*.1,r*.05,0,0,7);fl('#ff8f86')}else if(m=='sad'){g.arc(0,r*.12,r*.13,PI+.5,-.5);st('#0c2436',r*.05)}else if(m=='flat'){g.moveTo(-r*.1,0);g.lineTo(r*.1,0);st('#0c2436',r*.05)}else if(m=='wob'){g.moveTo(-r*.15,0);for(let i=0;i<=8;i++)g.lineTo(-r*.15+i*r*.0375,(i%2?1:-1)*r*.032);st('#0c2436',r*.045)}});
 for(const s of[-1,1]){el(s*r*.6+lx*r*.1,r*.24,r*.115,r*.07);fl('rgba(255,140,150,.5)')}g.restore()};
// 서버실: on(깊이,줄)이 불빛 밝기
const hall=(t,on,o={})=>{const vx=o.vx||W/2,vy=o.vy||H*.44;bx(lg(0,0,0,H,'#0a0a26','#171545','#0b0a24'));const N=13,pz=z=>1/(1+z*.5);
 g.beginPath();g.moveTo(vx,vy);g.lineTo(-300,H+300);g.lineTo(W+300,H+300);g.closePath();fl(lg(0,vy,0,H,'#20205c','#2c2a78'));glow(vx,vy,430,o.end||'rgba(80,110,255,.5)',o.ea??1);
 for(let i=N;i>=0;i--){const a=pz(i+.93+(o.dz||0)),b=pz(Math.max(-1.2,i+(o.dz||0)));for(const s of[-1,1]){const P=(q,h)=>{const k=1/mn(1/b,1/a,q);return[vx+s*760*k,vy+(-640+h*1240)*k]};const f=C(1-i/N);
  g.beginPath();[[0,0],[1,0],[1,1],[0,1]].forEach(([q,h])=>g.lineTo(...P(q,h)));g.closePath();fl(`rgb(${22+f*20},${22+f*18},${66+f*44})`);
  g.beginPath();g.moveTo(...P(1,0));g.lineTo(...P(1,1));st('rgba(130,130,255,.22)',2);
  for(let r=0;r<12;r++){const h=.07+r*.073;g.beginPath();g.moveTo(...P(.07,h+.055));g.lineTo(...P(.93,h+.055));st('rgba(8,8,34,.65)',Math.max(1,9*b));for(let c=0;c<6;c++){const id=i*97+r*13+c+(s>0?5000:0),v=on(i,r,id);if(v<=.02)continue;const q=.13+c*.145,[x,y]=P(q,h+.018),k=1/mn(1/b,1/a,q),bl=v*(.35+.65*(S(t*(2+5*R(id))+R(id+1)*20)>-.25+R(id+4)*.5));g.globalAlpha=C(bl);const cl=['#6ff4dd','#6ff4dd','#8aa2ff','#ffb46b','#ff7f8e'][Math.floor(R(id+7)*5)];g.fillStyle=cl;g.fillRect(x-7*k,y-5*k,14*k,10*k);g.globalAlpha=1}}
  // 바닥 반사
  }}
 g.save();g.globalAlpha=.16;g.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const k=pz(i+.5+(o.dz||0));el(vx,vy+600*k,560*k,26*k);fl('#6d7cff')}g.restore()};
// 개발자 준 (앞모습, 허리 위) 원점=턱 아래
const june=(o={})=>{const {t=0,b=1,m='tired',lx=0,ly=0,hx=0,hr=0,lit='#7fe9ff',arms=1}=o;
 // 몸: 겨자색 가디건
 pf('M-215 470C-225 250-190 130-95 92L95 92C190 130 225 250 215 470Z',lg(-200,0,200,0,'#c98425','#e9a93b','#b97320'));pf('M-52 88L0 210L52 88L40 470L-40 470Z','#f2e9dc');pf('M-60 86L0 215L-26 470L-62 470C-70 320-80 180-95 92Z','rgba(110,55,10,.22)');
 for(let i=0;i<4;i++){el(-34,250+i*62,8);fl('#7a4712')}for(let i=0;i<7;i++){ps(`M${-190+i*6} ${200+i*40}q28 10 60 2`,'rgba(120,65,10,.18)',5)}
 pf('M-34 40L34 40L44 118C20 142-20 142-44 118Z','#c98a63');
 at(hx,-60,()=>{// 머리
  pf('M-150 -30C-170 -190-70 -238 5 -236C100 -234 172 -170 150 -10C150 70 128 100 112 112L-112 112C-130 98-150 60-150 -30Z','#241a3a');
  at(12,-262,()=>{el(0,0,74,62);fl('#2c2046');ps('M-48 -18q48 -34 96 6M-52 14q50 26 104 -6','#3c2e5c',7);g.save();g.rotate(-.5);rr(-92,-8,190,15,5);fl('#ffcf4d');pf('M98 -8l24 8l-24 7z','#f3d7b0');rr(-104,-8,18,15,4);fl('#ff8f86');g.restore()},1,1,.03*S(t*1.7));
  el(-124,14,24,34);fl('#d99a72');el(124,14,24,34);fl('#c4825c');
  pf('M-122 -40C-124 60-86 124 0 128C86 124 124 60 122 -40C116 -120 60 -150 0 -150C-60 -150-116 -120-122 -40Z',lg(-120,-60,120,60,'#efb58c','#e3a176','#c98359'));
  pf('M-126 -24C-120 -140-40 -172 10 -170C84 -168 130 -120 126 -20C104 -56 86 -88 58 -104C10 -78-70 -78-92 -92C-104 -72-116 -48-126 -24Z','#2c2046');ps('M-84 -112C-40 -140 20 -146 70 -128','#4a3a70',6);
  const ex=lx*9,ey=ly*7;for(const s of[-1,1]){at(s*52,6,()=>{el(0,0,30,27);fl('#fffaf2');g.save();el(0,0,30,27);g.clip();el(ex,ey+1,15,17);fl('#3a2354');el(ex-5,ey-5,5);fl('#fff');bx('#e0a076',-40,-40,80,40-27*mn(-.7,1,b)+14);g.restore();ps(`M-31 ${14-27*b*.9}Q0 ${4-34*b*.9} 31 ${14-27*b*.9}`,'#3a2354',5);ps('M-20 38Q0 46 20 38','rgba(130,70,90,.45)',5);rr(-43,-40,86,78,34);st('#ffe9b8',7);rr(-43,-40,86,78,34);fl('rgba(150,230,255,.13)')})}ps('M-10 0Q0 -7 10 0','#ffe9b8',6);
  ps(`M-82 ${-58-(m=='smile'?8:0)}Q-54 ${-72-(m=='smile'?10:0)} -28 -60M28 -60Q54 ${-72-(m=='smile'?10:0)} 82 ${-58-(m=='smile'?8:0)}`,'#2c2046',9);
  ps('M2 26Q-12 52 6 54','#b56f4a',6);el(-76,60,20,11);fl('rgba(240,100,90,.3)');el(76,60,20,11);fl('rgba(240,100,90,.25)');
  if(m=='smile')ps('M-30 80Q0 108 32 78','#7c3342',7);else if(m=='talk'){el(0,88,17,6+9*Math.abs(S(t*15)));fl('#7c3342')}else if(m=='o'){el(0,88,11,13);fl('#7c3342')}else ps('M-20 90Q0 84 22 90','#7c3342',7);
  g.save();g.clip(new Path2D('M-122 -40C-124 60-86 124 0 128C86 124 124 60 122 -40C116 -120 60 -150 0 -150C-60 -150-116 -120-122 -40Z'));g.globalCompositeOperation='soft-light';g.globalAlpha=.75;g.fillStyle=lg(0,160,0,-120,lit,'rgba(0,0,0,0)');g.fillRect(-170,-170,340,300);g.restore();
 },1,1,hr)};
