"""ep016.scene.js + ep015의 사람(person)에 웃는 입을 더해 ep016.html을 만든다. 장면은 ep016.scene.js를 고치고 python3 ep016.mk.py"""
src=open('ep015.html').read().split('\n')
g=lambda a,b:'\n'.join(src[a:b]);i0=next(i for i,l in enumerate(src) if l.startswith('const TG='));i1=next(i for i,l in enumerate(src) if l.startswith('return{P,HB'))+1
P=g(i0,i1)
def rp(a,b):
    global P;assert P.count(a)==1,(a,P.count(a));P=P.replace(a,b)
rp('pf=0,rd=0){const k=[mo,pr,br,pf,rd]','pf=0,rd=0,sm=0){const k=[mo,pr,br,pf,rd,sm]')
rp('my=-.056-.006*mo','my=-.056-.006*mo+sm*(7.5*Math.min(x*x,.0030)-.0016)')
rp('.007*mo,.021,.0045)','.007*mo,.021+.012*sm,.0045)');rp('.012*mo,.018,.005)','.012*mo,.018+.012*sm,.005)');rp('my,.021,.0016+.011*mo)','my,.021+.014*sm,.0016+.0004*sm+.011*mo)')
rp('+AGE*(','+.0055*sm*(g(x,y,-.05,-.022,.02,.016)+g(x,y,.05,-.022,.02,.016))-.0035*sm*(g(x,y,-.043-.006*sm,-.045,.006,.011)+g(x,y,.043+.006*sm,-.045,.006,.011))+AGE*(')
rp('limb(A.f,el,w,.037)','limb(A.f,el,w,.046)');rp('limb(A.m,el,q,.036)','limb(A.m,el,q,.045)');rp('add(SP(.039,20),sk','add(SP(.046,20),sk');rp('limb(l.f,n,a,.055)','limb(l.f,n,a,.07)');rp('add(SP(.055,20),sk','add(SP(.07,20),sk')
rp('limb(A.u,m,q,.056)','limb(A.u,m,q,.05)');rp('limb(l.u,h.clone().lerp(n,.8),h,.082)','limb(l.u,h.clone().lerp(n,.9),h,.076)')
css='''@font-face{font-family:P;src:url(font.woff2);font-weight:45 920}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:P;word-break:keep-all;letter-spacing:-.04em;color:#fff;background:#000}
.a{position:absolute}canvas{position:absolute;left:0;top:0;width:1080px;height:1920px}#bk,#fl{position:absolute;inset:0}#bk{background:#000}#fl{background:#fff;opacity:0}
#ti{left:0;right:0;top:215px;text-align:center;font-weight:780;font-size:70px;line-height:1.22;text-shadow:0 4px 34px #000,0 0 14px #000c}#ti b{display:block;font-size:124px;font-weight:900;letter-spacing:-.055em;color:#ff9fcb}
#cp{left:0;right:0;top:1335px;text-align:center;font-size:76px;font-weight:840;letter-spacing:-.045em;-webkit-text-stroke:15px #07090c;paint-order:stroke fill;line-height:1.2}#cp.X{color:#ff6b6b;font-size:94px}#cp.V{color:#8ff0e0}
#en{left:0;right:0;top:1290px;text-align:center;font-size:66px;font-weight:840;line-height:1.3;-webkit-text-stroke:14px #07090c;paint-order:stroke fill;opacity:0}#en b{color:#ff9fcb}
.lb{left:44px;font-size:44px;font-weight:800;padding:8px 24px;border-radius:40px;background:#07090cc8;display:none}#l1{top:236px;color:#ff9fcb}#l2{top:1000px;color:#9fe8d4}'''
html=f'''<!doctype html><meta charset=utf-8><style>
{css}
</style><canvas id=c width=648 height=1152></canvas><canvas id=sp width=648 height=1152></canvas><div id=fl></div><div id=bk></div><div id=l1 class="a lb">화면 속 나</div><div id=l2 class="a lb">나</div><div id=ti class=a>화면 속 내가 먼저 웃으면<b>나가세요</b></div><div id=cp class=a></div><div id=en class=a>첫 번째 컷을 다시 보세요<br><b>누가 먼저 웃었을까요?</b></div>
<script src=three.min.js></script><script src=cine.js></script><script src=ep016.t.js></script><script>
'''+g(9,12)+'\n'+open('ep016.scene.js').read().replace('/*PERSON*/',P)+'\n</script>\n'
open('ep016.html','w').write(html)
