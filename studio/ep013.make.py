"""ep012.html의 무대(접수대, 통로, 선반, 손님)를 가져와 컬러 웹툰판 ep013.html을 만든다."""
s=open('ep012.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a));s=s.replace(a,b)
R("roughness:.5,...FX.plaster(2,.5),...FX.soft('#bfe8e0')}),palV=pal.clone()","roughness:1,...FX.soft('#bfe8e0')}),palV=pal.clone()")
R("k=E*eyeD*9+O*mo*.75}","k=eyeD>.03?Math.min(.97,E*1.5+O*1.5*C(mo*2)):E*eyeD*6+O*mo*.9}");R("Math.min(.72,k*w)","Math.min(.93,k*w)")
R("limb(h.s[0],sh.lerp(cf,-.0),cf,.062)","limb(h.s[0],sh,cf,z>-.3?.046:.062)")
R("knit=M('#3aa98d'","knit=M('#2a9076'");R("cuff=M('#2f8f78'","cuff=M('#1f715c'")
R('ep012.t.js','ep013.t.js');R('<script src=cine.js></script>','<script src=cine.js></script><script src=ink.js></script>')
R("const X=THREE,C=","FX.grime=c=>({color:c});FX.plaster=()=>({});FX.knit=()=>({});FX.soft=()=>({});FX.wood=()=>({});\nconst X=THREE,C=")
R("VEND,+(VEND+2.7).toFixed(2)]","VEND,+(VEND+3.2).toFixed(2)]")
R('<i>A</i>상자를 준다','<i>A</i>얼굴을 돌려준다');R('<i>B</i>끝까지 숨긴다','<i>B</i>모른 척한다');R('<h1>당신의 선택은?</h1>','<h1>당신이라면?</h1>')
a=s.index('<div id=bk');b=s.index('</div>',a)+6;s=s[:a]+'<div id=bk class=a>지금 쓰고 있는<br>그 얼굴,<br><b>당신 것 맞나요?</b><small>A와 B, 댓글로 알려 주세요</small></div>'+s[b:]
R('padding-top:330px;font-size:92px','padding-top:300px;font-size:100px')
# 장부 두 쪽
R("x.fillText('주인에게만',w/2,340);x.fillText('돌려준다',w/2,475)","x.fillText('특징을 맞히면',w/2,340);x.fillText('돌려준다',w/2,475)")
R("x.fillText('어기면 책임지지 않음',w/2,610)});","x.fillText('예외 없음',w/2,610)}),led2=TX(900,700,(x,w,h)=>{x.fillStyle='#e9dcbc';x.fillRect(0,0,w,h);x.strokeStyle='#8c7a5566';x.lineWidth=4;[130,250,560].forEach(y=>{x.beginPath();x.moveTo(40,y);x.lineTo(w-40,y);x.stroke()});x.fillStyle='#a3312a';x.textAlign='center';x.font='900 66px P';x.fillText('보관 장부',w/2,98);x.textAlign='left';x.fillStyle='#8a7a60';x.font='800 64px P';x.fillText('5   여행 가방',70,212);x.fillText('9   곰 인형',70,650);x.fillStyle='#241a12';x.font='900 92px P';x.fillText('7   얼굴',70,356);x.font='900 74px P';x.fillText('왼쪽 눈 밑에 점',150,448);x.fillStyle='#a3312a';x.font='800 50px P';x.fillText('가져간 사람: 야간 직원',150,528)});")
R("{const p=add(PL(.34,.265),M('#fff',{map:led,roughness:.95}),0,.0195,0,LD);p.rotation.x=-Math.PI/2}","LD.p=add(PL(.34,.265),M('#fff',{map:led,roughness:.95}),0,.0195,0,LD);LD.p.rotation.x=-Math.PI/2;const ring=add(new X.TorusGeometry(.5,.012,8,60),BM('#c8281e'),-.012,.021,.001,LD);ring.rotation.x=-Math.PI/2;ring.scale.set(.285,.085,.1);ring.castShadow=false;")
# 직원증: 나 / 손님
R("x.fillText('야간 근무',w/2,565)});","x.fillText('야간 근무',w/2,565)}),idt2=TX(480,640,(x,w,h)=>{x.drawImage(idt.image,0,0);x.save();x.beginPath();x.rect(70,124,340,370);x.clip();x.fillStyle='#b9cfd6';x.fillRect(70,124,340,370);x.fillStyle='#121014';x.beginPath();x.roundRect(118,230,244,300,40);x.fill();x.fillStyle='#39424a';x.beginPath();x.ellipse(240,530,150,100,0,0,7);x.fill();x.fillStyle='#f0c4a2';x.fillRect(208,390,64,60);x.beginPath();x.ellipse(240,318,92,112,0,0,7);x.fill();x.fillStyle='#4a3b33';x.beginPath();x.ellipse(240,236,158,26,0,0,7);x.fill();x.beginPath();x.roundRect(152,140,176,96,30);x.fill();x.fillStyle='#1c1411';[200,280].forEach(a=>{x.beginPath();x.ellipse(a,322,11,16,0,0,7);x.fill();x.fillRect(a-22,286,44,8)});x.fillStyle='#3a1d12';x.beginPath();x.arc(292,362,10,0,7);x.fill();x.strokeStyle='#8a2f2c';x.lineWidth=7;x.beginPath();x.moveTo(200,384);x.quadraticCurveTo(240,418,280,384);x.stroke();x.restore()});")
R("add(PL(.15,.2),M('#fff',{map:idt,roughness:.35,clearcoat:.6}),0,.108,.0,ID);","ID.p=add(PL(.15,.2),M('#fff',{map:idt,roughness:.6}),0,.108,.0,ID);")
# 상자 눈은 쓰지 않음. 거울
R("// ── 손\n","""ey.forEach(g=>g.visible=false);
const mt=new X.WebGLRenderTarget(1260,1000,{type:X.HalfFloatType,samples:4});const mir=add(PL(.246,.196),new X.MeshBasicMaterial({map:mt.texture}),0,-.0015,-.11,lid);mir.rotation.set(Math.PI/2,0,0);mir.castShadow=false;{const q=mir.geometry.attributes.uv;for(let i=0;i<q.count;i++)q.setY(i,1-q.getY(i))}bx(.27,.004,.22,brs,0,.0015,-.11,lid,.002);
// ── 손
""")
# 얼굴 부품과 나
R("if(0)0;const du=","""
function feats(p,z0=.19){const g=G(0,0,0,p),ink=BM('#17100f');const Z=(x,y)=>.204*Math.sqrt(Math.max(0,1-(x/.2)**2-(y/.248)**2));g.e=[-1,1].map(s=>{const q=G(s*.07,.02,Z(.07,.02)-.004,g);q.rotation.y=s*.33;const w=add(SP(.03),M('#fdf8ee',{roughness:.4}),0,0,0,q);w.scale.set(1.05,.78,.4);const i=G(0,0,0,q);add(SP(.017),BM('#3a2214'),0,0,.0045,i).scale.set(1,1.1,.55);add(SP(.005),BM('#ffffff'),.006,.007,.0135,i);const l=add(new X.TorusGeometry(.031,.0042,8,24,2.5),ink,0,-.003,.006,q);l.rotation.z=.32;l.scale.y=.85;q.i=i;const b=add(CP(.0062,.045),ink,s*.072,.075,Z(.072,.075)+.002,g);b.rotation.set(-.25,s*.3,1.57);b.b=s;q.b=b;[w,l,b].forEach(m=>m.castShadow=false);return q});
add(SP(.0085),BM('#2a130c'),.082,-.032,Z(.082,-.032)+.001,g).scale.z=.5;const n=add(CP(.008,.02),M('#e2ab88'),0,-.035,Z(0,-.035)+.003,g);n.rotation.x=.2;
g.m=(k)=>{if(g.mm)g.remove(g.mm);const y=-.115,w=.036+.018*Math.max(0,k),P=[-1,-.5,0,.5,1].map(a=>new X.Vector3(a*w,y+k*.022*a*a,Z(a*w,y)+.002));g.mm=add(new X.TubeGeometry(new X.CatmullRomCurve3(P),16,.0042,6),BM('#7a2a26'),0,0,0,g);g.mm.castShadow=false};g.m(0);return g}
const fv=feats(VH);fv.visible=false; // 손님이 돌려받은 얼굴
const hoodM=M('#237f68',{side:X.DoubleSide,roughness:1}),skin=M('#f3c7a6',{roughness:.6}),hairB=M('#1c1411',{roughness:.6});
function meFig(p,blank){const o=G(0,0,0,p);{const pts=[[.46,-.9],[.4,-.3],[.35,.2],[.33,.4],[.26,.53],[.13,.6],[.1,.62]].map(([a,b])=>new X.Vector2(a,b));const c=add(new X.LatheGeometry(pts,48),hoodM,0,.9,0,o);c.scale.z=.72;const r_=add(new X.TorusGeometry(.16,.05,14,36),hoodM,0,1.5,.0,o);r_.rotation.x=1.35;[-1,1].forEach(s=>add(CP(.007,.16),M('#fff'),s*.06,1.34,.2,o).rotation.x=-.3);o.nk=add(CY(.075,.08,.2),blank?pal:skin,0,1.5,0,o)}
const h=o.h=G(0,1.74,0,o);const hm_=new X.SphereGeometry(.2,64,48);hm_.scale(1,1.24,1.02);{const q=hm_.attributes.position;for(let i=0;i<q.count;i++)q.setX(i,q.getX(i)*(1-.13*C((-q.getY(i)-.02)/.23)));hm_.computeVertexNormals()}add(hm_,blank?pal:skin,0,0,0,h);
if(blank){const g=new X.SphereGeometry(.245,48,32,Math.PI/2+.8,Math.PI*2-1.6,.0,2.5);g.scale(1,1.2,1.08);add(g,hoodM,0,.015,-.02,h);const c=new X.SphereGeometry(.245,48,12,0,6.2832,0,.62);c.scale(1,1.2,1.08);add(c,hoodM,0,.015,-.02,h)}
else{[-1,1].forEach(s=>add(SP(.035),skin,s*.2,-.01,0,h).scale.set(.5,1.2,1));const g=new X.SphereGeometry(.212,48,30,0,6.2832,0,1.5);g.scale(1,1.26,1.04);add(g,hairB,0,.01,-.012,h).rotation.x=-.3;[-.15,-.1,-.045,.015,.075,.13].forEach((x,i)=>{const y=.118-x*x*2.2,q=add(new X.ConeGeometry(.045,.1,20),hairB,x,y,.2*Math.sqrt(Math.max(.05,1-(x/.2)**2-(y/.25)**2))+.012,h);q.scale.z=.45;q.rotation.set(Math.PI+.18,0,x*1.6+(i%2?.18:-.12))});o.f=feats(h)}return o}
const ME=meFig(S,true);ME.position.set(0,0,-1.34);ME.visible=false;
// 거울 속
const S2=new X.Scene();S2.background=new X.Color('#2b211a');S2.environment=S.environment;S2.environmentIntensity=.15;const MM=meFig(S2,false);{const k=new X.DirectionalLight('#ffd9a0',2.4);k.position.set(.6,2.6,2);S2.add(k,k.target);k.target.position.set(0,1.7,0);S2.add(new X.HemisphereLight('#9fd8d0','#4a3020',.7));bx(3,3,.1,M('#15383a'),0,1.5,-1.9,S2);[-.9,-.3,.3,.9].forEach(x=>bx(.05,3,.06,M('#7a4a2c'),x,1.5,-1.8,S2))}
const VC=VH.clone();VC.children.forEach(o=>{if(o.type=='Group'&&o.children.length>8&&!o.children.some(q=>q.geometry&&q.geometry.type=='LatheGeometry'))o.visible=false});VC.visible=true;S2.add(VC);const cam2=new X.PerspectiveCamera(30,1.26,.05,20);cam2.position.set(0,1.76,1.25);cam2.lookAt(0,1.75,0);
const du=""")
R("[led,idt,ex].forEach","[led,led2,idt,idt2,ex].forEach");R("'근무규칙","'특징을맞히예외없음보관장부여행가방곰인형얼굴왼쪽눈밑에점사람직원59근무규칙")
i=s.index('function draw(t){');j=s.index('// 글자\n')
D=r"""function draw(t){let i=0;while(i<T.length-2&&t>=T[i+1])i++;const u=t-T[i],dark=i>=13,K=Object.fromEntries(VOX.map((x,j)=>[x[4],j]));const V=n=>v[K[n]],E_=n=>e[K[n]];
const z0=V('pick')+.05,tt=t<z0?t:t<V('gave')-.35?z0:t,tk=n=>tt>V(n)-.02&&tt<E_(n)?1:0;
const RV=E_('ask')+.08,TB=V('empty')-.55,OP=V('empty')+.45,FD=V('found')-.35,TF=V('mine')-.55,GV=V('gave')-.3,NX=V('next')-.32;
const part2=tt>=NX,rd=io((tt-V('rule')+.25)/.4)*(1-io((tt-V('what')+.3)/.35)),rd2=part2?0:io((tt-V('book')+.3)/.4)*(1-io((tt-TB+.25)/.3)),R_=Math.max(rd,rd2),tb=part2?0:io((tt-TB)/.42),tf=part2?0:io((tt-TF)/.36),bkk=tb*(1-tf),near=tt>TF&&!part2,mz=io((tt-V('mirror')+.45)/.8)*bkk;
let yaw=Math.PI*(tb+tf)+.02*Math.sin(tt*.9),pit=-.1+.012*Math.sin(tt*1.4),pos=[0,1.53,.74],fov=66;
pit=mn(pit,-.72,R_);pos=mix3(pos,[-.06,1.5-.1*rd2,.34-.07*rd2],R_);fov=mn(fov,60-6*rd2,R_);yaw+=.10*R_;fov-=6*io((tt-RV)/1.1)*(1-R_)*(1-tb)*(part2?0:1);
pos=mix3(pos,mix3([0,1.68,1.5],[0,1.765,2.04],mz),bkk);pit=mn(pit,mn(-.02,.06,mz),bkk);fov=mn(fov,50,bkk);if(tf>0){pit=mn(pit,.02,tf);pos=mix3(pos,[0,1.56,.84],tf)}
if(part2){const q=io((tt-NX)/2.2),z=io((tt-E_('last')-.25)/1.0);pos=mix3([0,1.56,.95],[0,1.53,.74],q);fov=mn(66,60,io((tt-V('last'))/1.5));yaw=.02*Math.sin(tt*.9);pit=-.1;pos=mix3(pos,[-.235,1.14,-.1],z);yaw=mn(yaw,.17,z);pit=mn(pit,-.12,z);fov=mn(fov,42,z)}
const ex_=(a,k)=>tt>a?Math.exp(-(tt-a)*k):0,shk=ex_(RV+.1,5)+.9*ex_(TF+.32,3.5)*(near?1:0)+.5*ex_(FD+.3,5)*(near?0:1);
cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(pos[0]+.01*Math.sin(tt*1.3)*(1-mz)+shk*.011*Math.sin(tt*71),pos[1]+.009*Math.sin(tt*1.9)*(1-mz)+shk*.009*Math.sin(tt*57),pos[2]);cam.rotation.set(pit,yaw,.01*Math.sin(tt*.8)*(1-mz)+.03*shk*Math.sin(tt*40)+.05*Math.sin(Math.PI*C((tt-TB)/.42))*(part2?0:1)-.05*Math.sin(Math.PI*C((tt-TF)/.36))*(part2?0:1));
const fl=(Math.sin(tt*37)+Math.sin(tt*23.7)>1.3||(tt>RV&&tt<RV+.14))?.3:1;tube.intensity=(near?3.5:6.5)*fl;tl[0].material.color.set('#d8fff6').multiplyScalar(fl*.9);tl[2].material.color.set('#d8fff6').multiplyScalar(Math.sin(tt*9)>.6?.3:.85);
// 손님
const rise=io((tt-RV)/.36),lean=io((tt-V('mole')+.1)/1.6)*.5,cl=out((tt-TF+.1)/.5),gv=part2?0:io((tt-GV)/.5),got=tt>GV+1.0&&!part2;
const nd=n=>tk(n)?Math.sin(tt*9)*.03:0,vis=!part2;
let hp=mix3(mix3([0,1.66,-1.26+.06*io(tt/1.6)],[0,1.77,-1.2],rise),[.03,1.72,-1.02],lean),hr=[mn(.62,-.24,rise)+nd('ask')+nd('mole')+.08*io((tt-V('what'))/.6),.1*Math.sin(tt*.7)*(1-rise),.13*io((tt-V('mole'))/.8)+.02*Math.sin(tt*1.1)];
if(near){hp=mix3([.1,1.74,-.75],[0,1.64+.01*Math.sin(tt*2.3),-.06],cl);hr=[.02+(tk('mine')?.03*Math.sin(tt*8):0),0,.3+.04*Math.sin(tt*1.7)];if(got){const q=io((tt-GV-1.0)/1.1);hp=[0,1.63,-.1-.1*q];hr=[-.02,0,.3*(1-q)-.1*q]}}
VH.position.set(...hp);VH.rotation.set(...hr);VB.position.z=near?-1.02:-1.34+.06*lean;const sp=n=>tk(n)?.3+.3*Math.abs(Math.sin((tt-V(n))*11)):0;
face(got?0:near?.045:.02,got?0:near?.35+.5*Math.abs(Math.sin((tt-V('mine'))*7))*tk('mine')+.25*gv:Math.max(sp('ask'),sp('mole')),1);palV.color.set(got?'#f0cbb0':'#d9ded6');
fv.visible=got;if(got){const q=io((tt-GV-1.35)/.7),b=tt>GV+1.0&&tt<GV+1.22?.12:1;fv.m(q*1.25);fv.e.forEach(g=>{g.scale.set(1,b,1);g.i.position.set(.002*Math.sin(tt*3),0,0)})}
limb(VN,V3(0,1.44,VB.position.z+.02),V3(hp[0]-Math.sin(-hr[2])*-.1,hp[1]-.12,hp[2]-.04),.07);
// 얼굴을 잃은 나 (첫 장면과 같은 자리, 같은 동작)
ME.visible=part2;const t2=part2?tt-NX:0,up=part2?io((tt-V('last')-.25)/.5):0;ME.h.position.set(0,1.66+.11*up,.08+.06*up+.05*io(t2/1.6));ME.h.rotation.set(mn(1.0,-.16,up)+(tk('last')?.025*Math.sin(tt*9):0),.04*Math.sin(tt*.8),.08*up);
const q0=part2?tt-NX-.5:tt,tap=Math.sin(Math.PI*C((q0-.06)/.26))+Math.sin(Math.PI*C((q0-.42)/.26)),bk=io((q0-.8)/.6);bell.k.position.y=.088-.008*C(tap);bell.b.position.y=.104-.008*C(tap);VA.forEach(h=>{h.s[0].material=part2?hoodM:coat});
if(!near){arm(1,mn(.24,.3,bk),mn(1.165,1.045,bk)-.018*tap,mn(-.57,-.6,bk),mn(-.05,.05,bk)-.12*tap,Math.PI+.12*bk,0);VA[1].curl([mn(.5,.16,bk),mn(.45,.13,bk),mn(.12,.13,bk)+.1*tap*(1-bk),mn(.5,.18,bk)]);const d=.05*Math.sin(tt*6);arm(0,-.12,1.045,-.6,.05,Math.PI-.15,0);VA[0].curl([.16+d,.13-d*.6,.14+d*.5,.18])}
else{const a=out((tt-GV)/.55)*(1-io((tt-GV-.85)/.45));if(0)0;arm(1,mn(mn(.3,.215,cl),.075,a),mn(mn(.9,1.3,cl),1.5,a),mn(mn(-.5,.16,cl),.5,a),mn(1.12,1.3,a),Math.PI-.15-.1*a,-.12+.1*a);VA[1].curl([.3,.22,.2,.3].map((x,j)=>(x+.06*Math.sin(tt*5+j))*(1-.5*a)),.12);arm(0,mn(-.27,-.1,a),mn(1.045,1.46,a),mn(-.36,.46,a),mn(.05,1.25,a),Math.PI-.15+.25*a,.1*a);VA[0].curl(.2-.08*a,.06)}VA[1].scale.x=-1;
// 내 손 (2부에서는 새 직원의 손)
const jump=ex_(RV+.1,4)*(part2?0:1);MH.forEach((g,k)=>{const s=k?1:-1;g.visible=bkk<.5&&(!part2||tt<E_('last')+.6);g.children.forEach(m=>{if(m.material==cuff||m.material==knit||m.mm){m.mm=m.mm||m.material;m.material=part2?coat:m.mm}});g.position.set(s*(.17+(near?.003:0))+s*.05*R_,1.035+.035*jump+(near?.02:0),.02+.05*jump+(near?.1:0));g.rotation.order='YXZ';g.rotation.set(.04+.15*jump,s*.25,0);if(rd2>0&&!k){g.position.x-=.06*rd2;g.position.z+=.1*rd2}if(rd2>0&&k){g.position.set(mn(g.position.x,.125,rd2),1.05,mn(g.position.z,.03,rd2));g.rotation.y=mn(.25,.72,rd2)}g.curl([.16,.14,.14,.2].map((a,j)=>a+.03*Math.sin(tt*2.1+j+k)+.35*jump+(near?.35:0)+(rd2&&k&&j!=0?.7*rd2:0)))});
LD.p.material.map=tt>V('what')&&!part2?led2:led;ring.visible=rd2>.5&&tt>V('book')+1.15;{const q=out((tt-V('book')-1.15)/.3);ring.scale.set(.285*(1.25-.25*q),.088*(1.25-.25*q),.1)}ID.p.material.map=part2?idt2:idt;
// 상자와 거울
const rt_=(tt>TB-.3&&tt<OP-.05)?1:0,op=Math.max(rt_*.13*Math.abs(Math.sin(tt*31)),1.53*back(C((tt-OP)/.5)));B7.rotation.y=rt_*.05*Math.sin(tt*47);B7.position.x=rt_*.008*Math.sin(tt*53);lid.rotation.x=part2?0:op;
if(bkk>.05){const f=io((tt-FD)/.75),w=Math.max(0,tt-V('mirror'));MM.h.rotation.set(.02*Math.sin(tt*2),.16*Math.sin(w*1.5)*(1-f)-.1*f,.1*Math.sin(w*1.1)*(1-f));MM.f.e.forEach((g,k)=>{const b=(w%2.3)>1.1&&(w%2.3)<1.22?.12:1+.25*f;g.scale.set(1+.12*f,b,1);g.i.position.x=.008*f;g.b.position.y=.075+.018*f});MM.f.m(-.35*f-.05);VC.position.set(mn(.62,.215,f),1.79-.02*Math.sin(tt*2),-.42);VC.rotation.set(.04,-.1,-.16*f);r.setRenderTarget(mt);r.render(S2,cam2);r.setRenderTarget(null)}
const ins=bkk>.5;if(ins){key.position.set(.35,2.75,1.0);key.target.position.set(0,1.45,2.5);key.intensity=mn(11,15,mz);key.angle=.62;lamp.position.set(.3,1.55,1.5);lamp.intensity=.5;hm.intensity=.34}else{key.position.set(.5,2.5,.35);key.target.position.set(-.05,1.1,-.6);key.intensity=near?6:mn(11.5,11,R_);key.angle=.85;lamp.position.set(near?.1:.4,near?1.35:1.3,near?.6:-.2);lamp.intensity=near?(got?1.2:.85):1.15;hm.intensity=near?.5:.4}key.target.updateMatrixWorld();
VH.visible=VB.visible=VN.visible=!ins&&vis;VA.forEach(h=>{h.visible=!ins;h.s.forEach(m=>m.visible=!ins)});du.tick(tt);bkl.intensity=ins?.55:0;KY.forEach((g,j)=>{g.visible=mz<.25;g.rotation.z=.12*Math.sin(tt*3.1+j*1.3)*(rt_?2:1)});
r.toneMappingExposure=1.15;r.shadowMap.needsUpdate=true;cam.updateMatrixWorld();
INK(r,S,cam,{mode:1,t:tt,lift:1.3,smooth:R_>.3||mz>.3||(part2&&tt>E_('last'))?1.6:3.5,line:2.3});
"""
s=s[:i]+D+s[j:]
k=s.index('// 글자\n');e_=s.index("$('#ti').style.opacity")
s=s[:k]+r"""// 글자
const qz=i==9;$('#qz').style.display=qz?'block':'none';$('#bk').style.display=dark?'block':'none';const dm=qz?.24*io(u/.35)*(1-io((u-(T[10]-T[9])+.25)/.25)):0,cut=!part2?io((tt-NX+.5)/.42):1-io((tt-NX)/.45);
$('#vg').style.background=(dm?`linear-gradient(rgba(4,6,9,${dm}) 0 50%,rgba(4,6,9,${Math.min(.9,dm*2)}) 62%)`:'linear-gradient(#0000,#0000)')+(cut>0?`,radial-gradient(75% 60% at 50% 42%,rgba(0,0,0,${cut*cut}) ${(1-cut)*90}%,rgba(0,0,0,${C(cut*1.6)}) ${(1-cut)*100+5}%)`:'')+(dark?`,linear-gradient(rgba(3,8,10,${.82*io(u/.4)}) 0 34%,#0000 46% 62%,rgba(3,8,10,${.8*io(u/.4)}) 70%)`:'');
$('#bk').style.opacity=io((u-.1)/.3);$('#bk').querySelector('small').style.opacity=io((u-1)/.3);
if(qz){const w=t-v[9],n=w-.75;[['#oa',.1],['#ob',.28]].forEach(([q,d])=>{const k=back(C((w-d)/.3));$(q).style.transform=`scale(${.8+.2*k})`;$(q).style.opacity=C((w-d)/.15)});$('h1').style.transform=`scale(${.85+.15*back(C((w+.2)/.25))})`;const c=3-Math.floor(Math.max(0,n)/.9);$('#nm').textContent=Math.max(1,c);$('#nm').style.opacity=C(n*8+.3);const f=C(n/2.7);$('#nm').style.backgroundImage=`conic-gradient(#ffc46b55 ${360*(1-f)}deg,#0000 0)`;$('#nm').style.transform=`scale(${1+.18*Math.exp(-((Math.max(0,n)%.9)*7))})`}
"""+s[e_:]
R("C((2.15-t)/.25)","C((2.0-t)/.2)")
R("a<v[8]&&t>=","li!=9&&t>=");R("[0,1,3,4].includes(ln)","[0,2,3,11,12].includes(ln)");R("X:'r'}","X:'r',Y:'r'}")
open('ep013.html','w').write(s)
I=open('ink.js').read()
if 'o.smooth' not in I:open('ink.js','w').write(I.replace("md>1.5?3:5","md>1.5?3:(o.smooth??4)"))
