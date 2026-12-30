import json
b=json.load(open('work/ep9base.json'));h=b['head']
def r(a,c):
    global h
    assert h.count(a)==1,a;h=h.replace(a,c)
r('AI가 내일 일기를<b>써 주는 집 2</b>','거짓말하면<b>내려가는 엘리베이터</b>');r('아침 장면,<br>다시 보세요<small>창문 옆에 누가 있어요</small>','거짓말한 건<br>누구였을까요?<small>전화 속 목소리를 다시 들어 보세요</small>')
r('ep008.t.js','ep009.t.js');r("w=='R'?1:w=='G'?2:0","w=='M'?1:w=='X'?2:w=='K'?3:0");r('#cp.g{','#cp.k{color:#ffe07a}#cp.g{')
kid=b['kid'].split('\n');kid='\n'.join(kid)
kid=kid.replace("k.l=[-1,1].map","k.ph=G(0,-.7,.06,k.a[1]);add(RB(.23,.46,.045,.03),gl('#20242f'),0,0,0,k.ph);k.ps=add(PL(.2,.42),new X.MeshBasicMaterial({color:'#bfe9ff',toneMapped:false}),0,0,.026,k.ph);k.ps.castShadow=false;k.l=[-1,1].map",1)
S=r'''
key.shadow.mapSize.set(2048,2048);key.shadow.camera.near=.6;key.shadow.camera.far=30;
// 전화 속 '엄마'인 척하는 것: 창백한 얼굴과 긴 머리
{const hm=M('#17141f',{roughness:.5,side:X.DoubleSide}),dm=M('#9fb0bd',{roughness:.95,side:X.DoubleSide});KG.l.forEach(g=>g.visible=false);[1,2,3,4].forEach(k=>KG.b.children[k].visible=false);[1,2,4,5,6,7,8,9,14,15,17,18].forEach(k=>KG.h.children[k].visible=false);KG.b.children[0].material=dm;{const p=new X.Shape();p.moveTo(-.27,.1);p.quadraticCurveTo(0,-.05,.27,.1);p.quadraticCurveTo(.17,-.24,0,-.25);p.quadraticCurveTo(-.17,-.24,-.27,.1);const g=new X.ShapeGeometry(p,24),q=g.attributes.position;for(let i=0;i<q.count;i++)q.setZ(i,-.55*q.getX(i)**2);const o=add(g,new X.MeshBasicMaterial({color:'#0a0206',side:X.DoubleSide}),0,.22,.478,KG.h);o.rotation.x=.42;o.castShadow=false;KG.gm=o}KG.a.forEach(g=>g.children[0].material=dm);
const cy=(a,b,h,s,l,y,p,m)=>add(new X.CylinderGeometry(a,b,h,48,6,true,s,l),m,0,y,0,p);cy(.3,.62,1.75,0,6.3,-.1,KG.b,dm);add(new X.SphereGeometry(.575,48,32,0,6.3,0,1.75),hm,0,.47,-.05,KG.h).rotation.x=-.3;
const hc=cy(.565,.6,1.75,.62,5.04,-.36,KG.h,hm),q=hc.geometry.attributes.position;for(let i=0;i<q.count;i++){const y=q.getY(i),a=Math.atan2(q.getX(i),q.getZ(i));if(y<-.8)q.setY(i,y+.13*Math.sin(a*9)+.07*Math.sin(a*23));q.setX(i,q.getX(i)*(1+.02*Math.sin(a*17)));}hc.geometry.computeVertexNormals();
[[-.3,.5,.36,-.1,.62],[-.42,.2,.34,.02,.9],[.33,.52,.36,.14,.5],[.44,.2,.32,-.02,.9]].forEach(([x,y,z,r,h])=>{const m=add(CP(.06,h),hm,x,y,z,KG.h);m.rotation.z=r;m.scale.z=.5})}
// 엘리베이터 안
const EV=G(0,0,0),br=TX(512,512,(x,w,h)=>{x.fillStyle='#b9bcc9';x.fillRect(0,0,w,h);for(let i=0;i<900;i++){x.fillStyle=`rgba(${R()>.5?'255,255,255':'60,65,85'},${.03+R()*.06})`;x.fillRect(R()*w,0,1+R()*2,h)}});
const st=M('#c4c6d4',{map:br,roughness:.42,metalness:.35}),stD=M('#d3d5e0',{map:br,roughness:.36,metalness:.4}),trim=M('#6d7084',{roughness:.4,metalness:.5});
const bx=(w,h,d,m,x,y,z,p=EV)=>add(RB(w,h,d,.02),m,x,y,z,p);
const efl=TX(512,512,(x,w,h)=>{x.fillStyle='#5b5a72';x.fillRect(0,0,w,h);for(let i=0;i<5000;i++){x.fillStyle=['#7b7a96','#47465c','#8f8dab'][i%3];x.globalAlpha=.5;x.fillRect(R()*w,R()*h,2,2)}});
bx(3.1,.12,3.4,M('#fff',{map:efl,roughness:.5}),0,-.06,0);const WL=G(0,0,0,EV),WR=G(0,0,0,EV),WB=G(0,0,0,EV),FG=G(0,0,0,EV);bx(.1,3.8,3.4,st,-1.55,1.85,0,WL);bx(.1,3.8,3.4,st,1.55,1.85,0,WR);bx(3.1,3.8,.1,st,0,1.85,1.65,WB);bx(3.1,.1,3.4,trim,0,3.75,0);
[-1,0,1].forEach(x=>bx(.03,3.7,.03,trim,x*.75,1.85,1.59,WB));[-1,1].forEach(s=>[-.8,0,.8].forEach(z=>bx(.03,3.7,.03,trim,s*1.49,1.85,z,s<0?WL:WR)));
[-1,1].forEach(s=>{const o=add(CY(.045,.045,2.6),M('#e6e8f2',{metalness:.7,roughness:.25}),s*1.4,1.25,.1,s<0?WL:WR);o.rotation.x=Math.PI/2});{const o=add(CY(.045,.045,2.6),M('#e6e8f2',{metalness:.7,roughness:.25}),0,1.25,1.52,WB);o.rotation.z=Math.PI/2}
bx(.6,3.8,.12,st,-1.25,1.85,-1.65,FG);bx(.6,3.8,.12,st,1.25,1.85,-1.65,FG);bx(1.92,.8,.12,st,0,3.4,-1.65,FG);
const dr=[-1,1].map(s=>{const g=G(s*.48,1.5,-1.68,FG);bx(.96,3,.07,stD,0,0,0,g);bx(.02,3,.09,trim,-s*.47,0,0,g);return g});
const lm=new X.MeshBasicMaterial({color:'#fff',toneMapped:false});[-.72,.72].forEach(x=>{const o=add(RB(1.05,.04,2.2,.02),lm,x,3.68,.1,EV);o.castShadow=false});const el=new X.PointLight('#fff',14,9,1.5);el.position.set(0,3.35,-.1);EV.add(el);
// 층 표시
let fT='';const FD=TX(512,256,()=>{}),fd=(s,a,c='#ff9d3c')=>{const k=s+a+c;if(k==fT)return;fT=k;FD.re((x,w,h)=>{x.fillStyle='#0b0a10';x.fillRect(0,0,w,h);x.fillStyle=c;x.shadowColor=c;x.shadowBlur=26;x.font='900 200px P';x.textAlign='center';x.textBaseline='middle';x.fillText(s,300,138);if(a){x.beginPath();const y=128,d=a>0?1:-1;x.moveTo(52,y+34*d);x.lineTo(132,y+34*d);x.lineTo(92,y-38*d);x.fill()}})};
const dsp=add(PL(1.0,.5),new X.MeshBasicMaterial({map:FD,toneMapped:false}),0,3.36,-1.575,FG);dsp.castShadow=false;bx(1.1,.6,.05,M('#1a1822'),0,3.36,-1.61,FG);
// 버튼판
bx(.42,1.75,.05,trim,1.22,1.72,-1.575,FG);const BT=['5','4','3','2','1','B1','B2'].map((s,i)=>{const mk=on=>TX(128,128,x=>{x.fillStyle=on?'#ffb14d':'#ece9f4';x.beginPath();x.arc(64,64,62,0,7);x.fill();x.fillStyle=on?'#3a1500':'#3b3850';x.font='900 '+(s.length>1?56:72)+'px P';x.textAlign='center';x.textBaseline='middle';x.fillText(s,64,68)});const o=add(new X.CircleGeometry(.092,32),new X.MeshBasicMaterial({map:mk(0),color:'#cfcbdc'}),1.22,2.42-i*.225,-1.54,FG);o.castShadow=false;o.on=mk(1);o.of=o.material.map;return o});
const btn=n=>BT.forEach((o,i)=>{o.material.map=i==n?o.on:o.of;o.material.color.set(i==n?'#fff':'#a9a6ba')});
// 없는 층의 복도
const CO=G(0,0,-1.75);const cw=M('#6f7c84',{roughness:1});{const f=add(PL(3.2,16),M('#4b5058',{roughness:.35}),0,0,-8,CO);f.rotation.x=-Math.PI/2;[-1,1].forEach(s=>{const w=add(PL(16,4),cw,s*1.6,2,-8,CO);w.rotation.y=-s*Math.PI/2;for(let i=0;i<5;i++){bx(.08,2.7,1.2,M('#39444d'),s*1.57,1.35,-1.8-i*2.7,CO);add(SP(.05),gl('#c9b36a'),s*1.5,1.25,-1.4-i*2.7,CO)}});add(PL(3.2,16),M('#3b4046'),0,3.6,-8,CO).rotation.x=Math.PI/2;add(PL(3.2,4),cw,0,2,-15.9,CO)}
const cl=new X.PointLight('#b9d8d0',0,11,1.6);cl.position.set(0,3.1,-7.6);CO.add(cl);const cll=add(RB(.9,.05,.3,.02),new X.MeshBasicMaterial({color:'#dff5ee'}),0,3.55,-7.6,CO);cll.castShadow=false;
// 승강로 단면
const SX=60,FH=4.6,SH=G(SX,0,0),con=M('#4a4a63',{roughness:1}),FN=['3','2','1','B1','B2','B3','B4','B5','B6','B7'];const flY=k=>-(k-2)*FH; // 1층=0
FN.forEach((s,k)=>{const y=flY(k),no=k>4;[-1,1].forEach(q=>{bx(5.4,FH-.3,.3,M(no?'#1d1b2a':['#5b567d','#645d86','#6d648f','#4a476a','#403e5c'][k]),q*4.75,y+FH/2-.15,-1.6,SH);bx(5.4,.3,3.6,con,q*4.75,y-.15,0,SH);bx(.22,FH,3.6,con,q*2.05,y+FH/2-.15,0,SH)});
if(!no)[-1,1].forEach(q=>{[3.1,5].forEach((x,j)=>{const o=add(PL(1.1,1.5),new X.MeshBasicMaterial({color:(k*3+j+q)%3?'#ffcf8a':'#7d86c8'}),q*x,y+2.2,-1.42,SH);o.castShadow=false;bx(.06,1.5,.05,con,q*x,y+2.2,-1.4,SH);bx(1.1,.06,.05,con,q*x,y+2.2,-1.4,SH)})});
const t=TX(256,160,x=>{x.fillStyle=no?'#2a0c10':'#14121d';x.fillRect(0,0,256,160);x.fillStyle=no?'#ff4b4b':'#ffb14d';x.font='900 120px P';x.textAlign='center';x.textBaseline='middle';x.fillText(s,128,88)});const o=add(PL(1.25,.78),new X.MeshBasicMaterial({map:t,toneMapped:false}),2.95,y+.62,1.0,SH);o.castShadow=false;bx(1.35,.88,.08,con,2.95,y+.62,.94,SH)});
bx(4.2,80,.2,M('#23222f',{roughness:1}),0,-18,-2,SH);[-1.7,1.7].forEach(x=>bx(.1,80,.1,M('#8a8ca0',{metalness:.5}),x,-18,-1.7,SH));
const CAR=G(0,0,0,SH);bx(3.3,.16,3,trim,0,-.08,0,CAR);bx(3.3,.16,3,trim,0,3.55,0,CAR);bx(3.3,3.6,.1,st,0,1.75,-1.45,CAR);[-1,1].forEach(s=>bx(.1,3.6,3,st,s*1.6,1.75,0,CAR));add(RB(2,.05,1.2,.02),lm,0,3.44,.3,CAR).castShadow=false;[-.25,.25].forEach(x=>add(CY(.035,.035,60,8),M('#9a9cb0'),x,33.6,0,CAR));bx(1.2,.3,.6,trim,0,3.75,0,CAR);const cp=new X.PointLight('#fff',22,9,1.5);cp.position.set(0,3,1);CAR.add(cp);
// 휴대폰 화면(손에 든 큰 화면)
const HP=G(0,0,-1.15,cam);const PT=TX(720,1440,()=>{});add(RB(.42,.84,.04,.05),gl('#20242f'),0,0,-.022,HP);{const o=add(PL(.385,.79),new X.MeshBasicMaterial({map:PT,toneMapped:false}),0,0,.003,HP);o.castShadow=false}{const k=M('#f3c6a5');add(SP(.13),k,.1,-.42,-.07,HP).scale.set(1.3,.9,.6);add(CP(.034,.12),k,.225,-.22,-.005,HP).rotation.z=.12;[-.02,-.11,-.2].forEach((y,i)=>add(CP(.028,.06),k,-.215,-.16+y,-.01,HP).rotation.z=1.35);add(CP(.13,.6),M('#3fae93',{roughness:.95}),.2,-.82,-.12,HP).rotation.z=.28}
let pk='';const scr=(m,s)=>{const k=m+s;if(k==pk)return;pk=k;PT.re((x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,m==2?'#2b1420':'#1d2747');g.addColorStop(1,'#0d0f1d');x.fillStyle=g;x.fillRect(0,0,w,h);x.textAlign='center';x.textBaseline='alphabetic';const c=(y,q,col,f=1)=>{x.fillStyle=col;x.font=`800 ${q}px P`;return y};const tx=(s,y,q,col)=>{c(0,q,col);x.fillText(s,w/2,y)},ci=(X0,y,q,col)=>{x.fillStyle=col;x.beginPath();x.arc(X0,y,q,0,7);x.fill()};
if(m==1){tx('오후 11:48',110,40,'#9aa6d0');tx('전화가 왔어요',330,52,'#b9c4ea');tx('엄마',500,170,'#fff');ci(w/2,790,150,'#f2a08c');x.fillStyle='#fff';x.font='900 150px P';x.fillText('♥',w/2,845);ci(180,1230,84,'#ff5b52');ci(540,1230,84,'#3ddc84')}
else{x.fillStyle='#ffffff14';x.beginPath();x.roundRect(40,90,640,330,44);x.fill();tx('통화 중 '+s,185,50,'#b9c4ea');tx('엄마',350,140,'#8f99bd');x.fillStyle='#fff';x.beginPath();x.roundRect(40,520,640,660,54);x.fill();tx('새 전화가 왔어요',650,56,'#5b5f78');tx('엄마',860,190,'#d3202f');ci(200,1045,84,'#ff5b52');ci(520,1045,84,'#25c26a')}})};
const READY=(async()=>{await document.fonts.load('900 100px P','엄마 전화가 왔어요 통화 중 새 오후 B1234567');fd('1',0);scr(1,'')})();
'''+b['look'].replace('0,-135,1080,1920)','0,oy,1080,1920)').replace('const look','let oy=-135;const look')+r'''
// 표정과 자세
const EAR=[.3,0,-2.72],EA2=[.3,0,-2.72];
function me(o){pose({k:KD,ry:Math.PI,z:.45,ar:EAR,al:[0,0,.1],mo:.35,...o})}
function mood(c,q,kI=26,dk=1){el.color.set(c);el.intensity=15*q;lm.color.set(c).multiplyScalar(Math.max(.06,q));key.color.set(c);key.intensity=kI*q;hm.intensity=.42*dk;hm.color.set('#aeb9e6');hm.groundColor.set('#2b2740');S.environmentIntensity=.22*dk;moon.intensity=0;cp.color.set(c);cp.intensity=24*q}
const flick=t=>{const n=Math.sin(t*37)*Math.sin(t*23.3)*Math.sin(t*9.1);return n>.18?.12:n<-.35?.55:1};
function draw(t){let i=0;while(i<T.length-2&&t>=T[i+1])i++;const u=t-T[i],L=T[i+1]-T[i],p=u/L,V=k=>VO[k][0];
EV.visible=WL.visible=WR.visible=WB.visible=FG.visible=true;SH.visible=CO.visible=HP.visible=false;KD.o.visible=true;KG.o.visible=false;KG.gm.visible=false;KG.m.visible=true;KG.o.scale.setScalar(1);KD.ph.visible=true;KD.ps.visible=false;KG.ph.visible=true;KG.ps.visible=true;cl.intensity=0;eye.intensity=0;cll.visible=true;dsp.visible=true;let op=0,dark=0,sk=.5,red=0,vg='8';oy=-135;
S.background.set('#07070d');S.fog.density=0;r.toneMappingExposure=1.05;mood('#fff2dc',1);key.position.set(.3,3.6,-1.2);key.target.position.set(0,1,.6);key.angle=.8;key.shadow.radius=9;key.shadow.normalBias=.09;btn(4);
const F=(z,x=0,y=1.95,tx=0,ty=1.75,f=47,ro=0)=>(FG.visible=false,look)([x,y,z],[tx,ty,.45],f,ro,t,sk);
const shaft=(y,q=1,c='#fff2dc')=>{EV.visible=false;SH.visible=true;CAR.position.y=y;KD.o.visible=true;key.position.set(SX+5,y+9,14);key.target.position.set(SX,y+1.5,0);mood(c,q,150);hm.intensity=.8;S.background.set('#0b0a16')};
if(i==0||i==1){const a=C((t-.25)/2.15),y=i==0?-FH*3*io(a):mn(-FH*3,-FH*1,io((u-.1)/1.5));shaft(y);me({ry:.25,x:SX,z:.35,t,mo:.3,ar:[0,0,-.1],br:-.2,y});KD.ph.visible=false;const cy=y+1.1+(i==0?1.0*Math.sin(a*3.14):-1.0*Math.sin(C(u/1.6)*3.14));look([SX+1.6-.5*p,cy+1.1,16.2-.8*p],[SX+.75,cy,0],40,0,t);vg='5'}
if(i==2){fd(t<V(2)+.5?'2':'1',t<V(2)+.5?-1:0);if(u<1.35){me({t,ar:[-1.15,0,.25],hx:.28,mo:.3});KD.ps.visible=true;{FG.visible=false;look([1.0,2.35,-2.9],[.05,1.55,.45],46,-.03,t)}}else{HP.visible=true;KD.o.visible=false;scr(1,'');HP.position.set(Math.sin(t*46)*.004,mn(.04,.09,out((u-1.35)/.3)),-1.15);HP.rotation.set(-.06,.1,.03);HP.scale.setScalar(.8);look([0,2.4,-.9],[0,.9,1.4],47,0,t)}}
if(i==3){me({t,hy:-.1,hx:-.04,br:-.1});{FG.visible=WL.visible=false;look([-2.75,2.2,-1.75+u*.08],[.02,1.8,.42],42,.03,t)}}
if(i==4){me({t,mo:.35+.5*Math.abs(Math.sin(u*13))*(u<.95),br:.12,hz:.05});F(-2.55+u*.1,.15,2.1,.02,1.88,42)}
if(i==5){const q=t>V(5)+1.02;fd(q?'B1':'1',-1);KD.o.visible=false;sk=1.6;look([-.25,2.6,1.25-u*.15],[.02,2.95,-1.65],44,-.02,t);oy=-100}
if(i==6){fd('B1',0);me({t,x:-.1,hx:.05,br:-.2});{FG.visible=WR.visible=false;look([2.9,2.7,-1.3-u*.08],[-.08,1.75,.42],42,-.03,t)}}
if(i==7){fd('B1',0);me({t,mo:.35+.5*Math.abs(Math.sin(u*13))*(u<1.15),br:.05,hz:-.05});F(-2.3+u*.1,-.1,2.05,0,1.95,37)}
if(i==8){fd('B2',u<.35?-1:0);btn(6);KD.o.visible=false;mood('#f3ecd2',.85);sk=1.2;u<1.05?look([.25,2.6,1.15-u*.12],[.02,2.95,-1.65],44,.02,t):look([.75,1.45,.35-u*.05],[1.08,1.1,-1.6],37,.04,t);oy=u<1.05?-100:-135}
if(i==9){fd('B2',0);mood('#e8ecd8',.8);me({t,hx:.12,br:-.35});{FG.visible=false;look([.9,3.5,-1.9],[0,1.45,.45],47,.08,t)}}
if(i==10){const w=t-V(10);mood('#e4ecd9',w>.85?flick(t):.8,24,.8);me({t,mo:.35+.45*Math.abs(Math.sin(w*13))*(w<.85),br:-.3,bx:0});F(-1.75+u*.1,.04,2.08,0,2.02,34)}
if(i==11){fd('B3',0,'#ff4b4b');btn(-1);CO.visible=true;op=io((t-V(11)-.45)/1.15);mood('#d6e6da',.62,14,.55);KG.o.visible=true;KG.ps.visible=true;KG.o.scale.set(1,1.14,1);pose({k:KG,x:.3,z:-6.3,ry:0,ar:EA2,al:[0,0,.06],hz:.16,gr:1.2});cl.intensity=17*(Math.sin(t*31)*Math.sin(t*12.7)>.35?.15:1);eye.color.set('#bfe9ff');eye.position.set(.95,2.35,-5.75);eye.intensity=.9;me({t:1,z:.3,x:-.52});{WB.visible=false;look([.42,2.5,3.7-u*.2],[.1,2.08,-3.2],45,0,t,.6)}}
if(i==12){const w=t-V(12);fd('B3',0,'#ff4b4b');CO.visible=true;op=1;mood('#d6e6da',.6*(flick(t)*.4+.6),20,.6);me({t,x:Math.sin(t*43)*.006,mo:.35+.5*Math.abs(Math.sin(w*12))*(w<1.8),br:-.45,hx:.05});F(-2.5+u*.2,.12,2.05,.02,1.9,40)}
if(i==13){const y=mn(-FH*3,-FH*.95,io((u-.05)/1.7));shaft(y);me({ry:.1,x:SX,z:.35,t,br:-.1,y});look([SX-.6,y+1.6,15.6],[SX+.75,y+1.3-.8*Math.sin(p*3.14),0],40,0,t);vg='5'}
if(i==14){const w=t-V(14),a=io((w-1.35)/1.2);fd('B1',w>2.55?-1:1);mood('#fff2dc',w>2.45?flick(t+.3)*.8:1);me({t,br:mn(.1,-.45,a),mo:w<1.3?.5:.3,hx:mn(-.05,.02,a)});F(-2.6+u*.12,.05,2.05,0,1.9,mn(43,34,a))}
if(i==15){const y=mn(-FH*.95,-FH*6,io((u-.15)/1.7));shaft(y,flick(t)*.5+.5,'#ff9a86');me({ry:0,x:SX,z:.35,t,br:-.45,y,hx:-.1});look([SX+1.8,y+3.6,15.6],[SX+.75,y+1.6+1.1*Math.sin(p*3.14),0],40,.03,t,3);vg='7';red=.1}
if(i==16){const w=t-V(16),a=io((w-.8)/.6);fd('B4',-1,'#ff4b4b');mood('#ff9f8c',.62*(flick(t)*.3+.7),20,.6);me({t,x:Math.sin(t*41)*.006,br:-.45,mo:.3,ar:[mn(.3,-1.2,a),0,mn(-2.72,.2,a)],hx:.25*a});KD.ps.visible=a>.2;F(-2.7+u*.15,.1,2.15,0,1.8,43,.03);red=.08}
if(i==17){fd('B4',-1,'#ff4b4b');mood('#ff9f8c',.6,16,.6);KD.o.visible=false;HP.visible=true;const s=Math.floor(t-7.4);scr(u>.5?2:2,'00:'+String(s).padStart(2,'0'));const z=Math.sin(t*50)*.006*(Math.sin(t*6)>-.2);HP.position.set(z,.09,-1.15+.12*p);HP.rotation.set(-.05,-.08,-.02+z);HP.scale.setScalar(.8);look([0,2.4,-.9],[0,.9,1.4],47,0,t)}
if(i==18||i==19){const w=t-T[18],rs=T[20]-1.12,q=C((t-rs)/1.05),run=t>rs,k=t-V(19);fd('B4',0,'#ff4b4b');CO.visible=true;KD.o.visible=false;op=out((w-.1)/.4)-.42*io((t-V(19)-.1)/1.9);mood('#ff8f7c',run?.3*(Math.sin(t*61)>-.1?1:.15):.34,8,.42);
const z=mn(-9.2,-.35,q*q*.55+q*.45),bob=run?Math.sin((t-rs)*34):0;KG.o.visible=true;KG.o.scale.set(1,1.12,1);KG.ph.visible=!run;cll.visible=!run||Math.sin(t*47)>0;cl.intensity=(run?20:17)*(run?(Math.sin(t*47)>0?1:.1):(Math.sin(t*31)*Math.sin(t*12.7)>.35?.2:1));
pose({k:KG,x:.05+bob*.16*(1-q*.7),z,ry:bob*.1,y:run?Math.abs(bob)*.12:0,ar:run?[-1.5-.35*bob,0,-.02]:EA2,al:run?[-1.5+.35*bob,0,.02]:[0,0,.06],hz:run?.22+bob*.16:.1+.45*io(k/.35)*(i==19),hx:run?-.1:.05,bx:run?.22:0,gr:1.2+(i==19?1.5*C(k/.5):0)+(run?1.3*q:0)});if(run){KG.m.visible=false;KG.gm.visible=true;KG.gm.scale.set(.75+.17*q,.45+.45*q,1);KG.e.forEach(m=>m.scale.set(1.35+.3*q,1.9+.3*q,.5))}
eye.color.set('#cfeaff');eye.position.set(.75*(1-q),2.3,z+1.0+.3*q);eye.intensity=run?2.4+2*q:1.0;sk=run?1+7*q:.5;const zo=run?0:.5*io(k/1.0)*(i==19);look([.05+(run?Math.sin(t*71)*.03*q:0),2.35,1.45+.12*q],[.05,mn(2.0,2.25,q),-4],mn(43,38,zo)+q*10,.03+(run?Math.sin(t*39)*.035*q:0),t);red=run?.05+.12*q:.05}
if(i>=20)dark=1;
dr.forEach((g,k)=>g.position.x=(k?1:-1)*(.48+.92*op));hands();
r.shadowMap.needsUpdate=true;if(!dark)r.render(S,cam);$('#bk').style.display=dark?'block':'none';$('#bk').querySelector('small').style.opacity=C((u-.7)/.3);$('#ti').style.visibility=dark?'hidden':'visible';
$('#vg').style.background=`radial-gradient(110% 70% at 50% 55%,#0000 45%,#000${vg} 100%)`+(red?`,rgba(255,20,30,${red})`:'');
let cs='',cr=0;VO.forEach(([a,d,c,w])=>{if(t>=a-.05&&t<a+d+.35){const n=c.reduce((s,x)=>s+x.length,0);let z=a;c.forEach((x,k)=>{const e=z+d*x.length/n;if(t>=z-.05&&(t<e-.05||k==c.length-1)){cs=x;cr=w;draw.k=t-z}z=e})}});if(t>=22.05&&t<T[12]-.03){cs='무서워?';cr=2;draw.k=t-22.05}if(dark)cs='';$('#cp').textContent=cs;$('#cp').className='a'+['',' r',' g',' k'][cr];$('#cp').style.transform=`translateY(${HP.visible||SH.visible?230:60}px) scale(${.88+.12*back(C(((draw.k||0)+.05)/.16))})`}
function hands(){}
</script>
'''
open('ep009.html','w').write(h+'\n'+kid+S)
