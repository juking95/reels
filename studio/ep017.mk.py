# ep014의 머리와 몸을 여러 명이 쓸 수 있는 person()으로 바꿔 ep017.html을 만든다
src=open('ep014.html').read().split('\n')
def grab(a):
    i=[k for k,l in enumerate(src) if l.startswith(a)];assert len(i)==1,(a,len(i));return src[i[0]]
head='\n'.join(src[1:8]).replace('내가 잘 때<b>절대 오지 않던 강아지</b>','숨 쉬면<b>못 나가는 터널 2탄</b>')
head=head.replace('*{box-sizing','@font-face{font-family:Pen;src:url(pen.woff2)}*{box-sizing')
head=head.replace('#cp.K{color:#a9cdf0}#cp.B,#cp.C{color:#ffe3a0}#cp.G{color:#ff6b6b;font-size:104px}','#cp.M{color:#ffd48a}#cp.X{color:#ff6b6b;font-size:92px}#cp.V{color:#8ff0e0}#en{left:0;right:0;top:255px;text-align:center;font-size:70px;font-weight:840;line-height:1.3;-webkit-text-stroke:14px #07090c;paint-order:stroke fill;opacity:0}#en b{color:#ffd48a}')
head=head.replace('<div id=cp class=a></div>','<div id=cp class=a></div><div id=en class=a>처음 내비에서<br><b>탑승 인원을 보세요</b></div>')
util='\n'.join(src[9:10]+src[13:15])
fh=grab('const HB=G(0,0,0),hg').replace('const HB=G(0,0,0)','const HB=G(0,0,0,P)')
fc1=grab("let fk='';function face");fc2=grab('d=-.011*so');fc3=grab('p[i]=x;p[i+1]=y')
fc1=fc1.replace('function face(mo,pr=0,br=0){const k=mo.toFixed(3)+pr.toFixed(3)+br.toFixed(3);','function face(mo,pr=0,br=0,pf=0,rd=0){const k=[mo,pr,br,pf,rd].map(q=>q.toFixed(3)).join();')
fc2=fc2.replace('+.002*fr;','+.002*fr+.03*pf*(g(x,y,-.05,-.046,.027,.027)+g(x,y,.05,-.046,.027,.027))+.006*pf*g(x,y,0,-.05,.05,.02)+AGE*(-.0045*(g(x,y,-.044,-.05,.010,.03)+g(x,y,.044,-.05,.010,.03))-.003*(g(x,y,-.034,-.012,.018,.011)+g(x,y,.034,-.012,.018,.011)));if(pf){x+=Math.sign(x)*.013*pf*Math.exp(-(((Math.abs(x)-.062)/.03)**2+((y+.046)/.032)**2))}')
fc2=fc2.replace('const eb=.25*so;','const eb=(.25+.5*AGE)*so;').replace('B_*=1-eb*.35;','B_*=1-eb*.35;const rr=rd*(.35+.65*Math.min(1,g(x,y,-.055,-.03,.04,.035)+g(x,y,.055,-.03,.04,.035)+nt));G_*=1-.42*rr;B_*=1-.5*rr;')
ey1=grab('const EY=[-1,1]');ey2=grab('const c=new X.CatmullRomCurve3([V3(k*.015');eyf=grab('function eyes(')
hair=grab('{const cap=add(new X.SphereGeometry(.1085').replace('st=V3(Math.sin(a)*Math.sin(b)*.1,','_=0;if(HAIR==`short`||HAIR==`cap`&&b<1.3)continue;const st=V3(Math.sin(a)*Math.sin(b)*.1,')
wet=grab('const wet=M(')
tg=grab('const TG=').split('tee.side=X.DoubleSide;const TS=')[0]
bod=grab('const TG=').split('tee.side=X.DoubleSide;')[1]
import re
addp=lambda s:re.sub(r'add\((UC\([^)]*\)|SP\([^)]*\)|TG),(tee|sk|sho),0,0,0\)',r'add(\1,\2,0,0,0,P)',s)
bod=addp(bod).replace('hand(sk,nl)','hand(sk,nl,P)').replace('if(i==0)h.scale.x=-1','if(i==1)h.scale.x=-1').replace('ft:G(0,0,0)','ft:G(0,0,0,P)')
foot=grab('LG.forEach((l,i)=>{const k=i?1:-1;const a=add(SP(.042)')
b1=grab('function body(p)');b2=grab('const sh=[-1,1].map');b3=grab('LG.forEach((l,i)=>{const k=i?1:-1,h=')
person=f'''{tg}
const limb=(o,a,b,ra,rb=ra)=>{{const d=V3().subVectors(b,a),l=d.length();o.position.copy(a).addScaledVector(d,.5);o.quaternion.setFromUnitVectors(V3(0,1,0),d.multiplyScalar(1/l));o.scale.set(ra,l,rb)}},UC=(a=1,b=1)=>new X.CylinderGeometry(b,a,1,24,1);
{grab('function hand(')}
{grab('g.curl=')}
const wet=M('#dff0ff',{{roughness:.02,transparent:true,opacity:.55,clearcoat:1,metalness:.1}});
function person(c,AGE,HAIR){{const P=G(0,0,0);const sk=M(c.skin,{{roughness:.52,...FX.plaster(3,.35),clearcoat:.18,clearcoatRoughness:.45,...FX.soft(c.rim)}}),skV=sk.clone();skV.vertexColors=true;const nl=M('#e8c8b4',{{roughness:.3}}),tee=c.top,sho=c.leg,hrM=M(c.hair,{{roughness:.62,clearcoat:.12,clearcoatRoughness:.5}});tee.side=X.DoubleSide;
{fh}
{fc1}
{fc2}
{fc3}
const eyM=M(c.eye||'#e9e6e2',{{roughness:.08,clearcoat:1}}),irM=M(c.iris||'#1c0f0a',{{roughness:.08,clearcoat:1}}),lsh=M('#0a0808',{{roughness:.6}});
{ey1}
{ey2}
{eyf}
if(HAIR){hair}
{wet.split(',SW=')[0] and 'const SW='+wet.split(',SW=')[1]}
{bod}
{foot}
{b1}
{b2}
{b3}
return{{P,HB,face,eyes,EY,SW,TR,HN,SHO,AR,LG,TS,sk,body,tee}}}}'''
open('ep017.html','w').write('<!doctype html><meta charset=utf-8><style>\n'+head+'\n<script src=three.min.js></script><script src=cine.js></script><script src=ep017.t.js></script><script>\n'+util+'\n'+open('ep017.scene.js').read().replace('/*PERSON*/',person)+'\n</script>\n')
