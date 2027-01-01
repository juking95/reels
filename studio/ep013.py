"""python3 ep013.py [work/ep013_raw.mp4 out.mp4]  음악은 거의 없이 정적, 초침, 심장, 이명, 숨소리로 만든다."""
import sys,json,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
s=open('ep013.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);S={x[4]:x[0] for x in TT};E={x[4]:x[0]+x[1] for x in TT};W=np.load('ep013.voice.npz');sr=48000;END=round(E['g2']+.25,2);N=int(END*sr);r=np.random.default_rng(13)
tt=lambda d:np.arange(int(d*sr))/sr;sin=lambda p:np.sin(2*np.pi*p);ns=lambda d:r.normal(size=int(d*sr));flt=lambda x,a,k='lp',o=2:sosfilt(butter(o,a,k,fs=sr,output='sos'),x)
amb=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros((N,2));t=np.arange(N)/sr
def put(b,at,x,g=1,pan=0,itd=True):
    i=int(at*sr);x=x[:max(0,N-i)]
    for c in(0,1):
        q=pan if c else -pan;d=int(sr*.0006*max(0,-q)) if itd else 0;m=min(len(x),N-i-d)
        if m>0:b[i+d:i+d+m,c]+=x[:m]*g*(1+.7*q)/1.15
env=lambda *k:np.interp(t,[a for a,_ in k],[b for _,b in k])
SIL=E['b2']+.12;JAW=S['n7']-.38;GG=S['_g'];D1=S['_d1'];D2=S['_d2'];BLK=E['n3']+1.2
# 생활 소음: 공기, 바깥 차, 냉장고. 가위에 눌리면 멀어지고, 엄마를 부른 순간 완전히 끊긴다
air=flt(r.normal(size=N),[90,900],'bp')*.02;car=flt(r.normal(size=N),220)*.05*(.55+.45*sin(.06*t+.2));fr=(sin(60*t)+.5*sin(120*t))*.0035
L=env((0,1),(S['n3'],1),(BLK,.1),(S['m1'],.16),(SIL-.02,.16),(SIL,0),(GG,0),(GG+.35,0),(GG+.42,1.25),(S['b6'],1),(E['b8']+5,.6),(S['n9'],.25),(E['n13'],.1),(E['n13']+.8,0),(END,0))
amb+=((air+car+fr)*L)[:,None];amb[:,1]+=np.roll(car,4000)*L*.5
def tick(h):x=tt(.05);return (sin((2600 if h else 2050)*x)*np.exp(-x*190)+flt(ns(.05),[1800,7000],'bp')*np.exp(-x*240)*1.2+.5*sin(420*x)*np.exp(-x*120))
k=0.
while k<END:
    if not SIL<k<GG+.3 and k<E['n13']+.4:put(fx,k,tick(int(k)%2),.05 if k<S['n3'] else .15 if BLK-.3<k<S['k1']+.5 else .085 if k<SIL else .05,-.5)
    k+=1
# 음산한 낮은 울림: 정적이 무거워지는 곳에서만
dr=(sin(41*t+.5*sin(.09*t))+.6*sin(43.4*t)+.25*sin(61.3*t+.3*sin(.17*t)));amb+=(dr*.03*env((0,0),(S['k1'],0),(S['k3'],.5),(S['m1'],.2),(SIL,.2),(SIL+.02,0),(S['_h']+2,.0),(S['g1']-.4,.8),(S['g1']-.1,0),(E['g1'],.0),(S['k5'],.6),(JAW,.75),(E['k11'],.9),(D1,.5),(S['k12'],.8),(D2+9.6,1.0),(GG,1.1),(GG+.05,0),(E['b8'],.0),(E['b8']+4.5,.9),(S['n9']-.1,0),(S['n11'],.2),(S['n13'],.8),(E['n13']+.8,0),(END,0)))[:,None]
# 높은 현 소리 아주 작게
st=(sin(1180*t+1.5*sin(.31*t))+sin(1251*t+1.2*sin(.27*t)))*.0035;amb+=(st*env((0,0),(S['_h']+2.5,0),(S['g1']-.3,1),(S['g1']-.1,0),(S['n11'],0),(E['n13'],1.3),(E['n13']+.7,0),(END,0)))[:,None]
# 이명
amb+=(sin(6200*t)*.006*env((0,0),(S['b3'],0),(E['k11'],1.5),(D1+.2,.35),(S['k12'],.6),(GG,1.2),(GG+.06,0),(END,0)))[:,None]
# 심장: 점점 빨라지다가 멀어진다
hb=lambda:sin(45*tt(.24)+1.8*(1-np.exp(-tt(.24)*40)))*np.exp(-tt(.24)*17)
k=E['g1']+.2
while k<GG:
    u=(k-E['g1'])/(E['k11']-E['g1']);g=.3 if k<S['k9'] else .3*max(.1,1-(k-S['k9'])/(E['k11']-S['k9'])*.8)
    if k>D1:g=.11+.12*max(0,(k-D2)/(GG-D2))
    put(fx,k,hb(),g);put(fx,k+.2,hb(),g*.6);k+=np.interp(k,[E['g1'],S['k7'],S['n7'],S['k9'],E['k11'],D1,D2,GG],[.8,.66,.5,.48,.9,1.15,1.0,.72])
# 숨소리
def breath(d,inh=True,a=500,b=3200,seed=0):
    x=tt(d);e=np.sin(np.pi*np.clip(x/d,0,1)**(.75 if inh else .5))**1.4;return flt(flt(ns(d),[a,b],'bp')*e,[a,b],'bp')*1.0
k=.6
while k<BLK-.4:put(fx,k,breath(1.3,True,350,2200),.03,.1);put(fx,k+1.7,breath(1.4,False,250,1500),.035,.1);k+=3.7
k=S['k1']-.6
while k<SIL:put(fx,k,breath(.9,True,400,2600),.045);put(fx,k+1.1,breath(.9,False,300,1700),.045);k+=2.35
k=E['g1']+.1
while k<S['k8']:put(fx,k,breath(.45,True,500,3500),.05);put(fx,k+.5,breath(.45,False,400,2400),.04);k+=1.05
put(fx,E['k8']-.25,breath(1.45,True,450,4200)*np.linspace(.3,1.3,int(1.45*sr)),.2)  # 크게 들이마시다가
i0,i1=int((JAW-.005)*sr),int((JAW+.35)*sr);fx[i0:i1]*=np.exp(-np.arange(i1-i0)/sr*60)[:,None]
x=tt(.4);put(fx,JAW,sin(np.cumsum(70+90*np.exp(-x*40))/sr)*np.exp(-x*13)*1.1+flt(ns(.4),[700,3800],'bp')*np.exp(-x*75)*1.2,.75)  # 턱!
for j,k in enumerate(np.arange(S['b3']-.5,E['k10'],.62)):put(fx,k,breath(.24,True,900,2600)*(1+.5*sin(38*tt(.24))),.07*(1-.06*j))  # 막힌 코
# 머리카락 스치는 소리
for a,d,g in [(S['_h']+1.9,1.8,.022),(S['_h']+3.2,2.6,.04),(S['n12']+1.2,3.0,.022)]:x=tt(d);put(fx,a,flt(ns(d),[2500,9000],'bp')*np.sin(np.pi*x/d)**2*(1+.6*sin(5.3*x)),g,.2)
# 강아지: 발톱 소리, 귀 터는 소리, 이불
def claw():x=tt(.045);return sin(3100*x)*np.exp(-x*170)+flt(ns(.045),[2000,8000],'bp')*np.exp(-x*160)*1.5+.8*sin(240*x)*np.exp(-x*90)
def rus(d=.3,a=300,b=2600):x=tt(d);return flt(ns(d),[a,b],'bp')*np.sin(np.pi*x/d)**1.5
kk=S['n2']-.1+1.15;put(fx,kk,rus(.35),.3,-.2);put(fx,kk+.08,sin(75*tt(.2))*np.exp(-tt(.2)*20),.4,-.2)
for j,k in enumerate(np.arange(kk+.42,kk+2.3,.085)):put(fx,k,claw()*(.8+.4*r.random()),.09*(1-.02*j),.1+.03*j)
put(fx,D1+.8,rus(.18,1200,6000),.12,.3);put(fx,D1+1.0,rus(.14,1200,6000),.08,.3);put(fx,D1+3.35,rus(.4),.14,.3)
for j,k in enumerate(np.arange(D1+3.75,D1+6.25,.155)):put(fx,k,claw()*(.85+.3*r.random()),.09+.16*min(1,j/9),.5-.035*j)
put(fx,D1+6.38,rus(.2),.2,.2);put(fx,D1+6.78,sin(62*tt(.25))*np.exp(-tt(.25)*18)*.8+rus(.25)*.5,.45,.1)
for k in np.arange(D2+.05,D2+5.1,.21):put(fx,k,rus(.17,250,1900),.16+.05*r.random(),.25*np.sin((k-D2-1)*4.6))
for j in range(6):
    k=D2+7.25+j*.604;put(fx,k,rus(.34,220,1500),.12+.03*j,.35*(-1)**j)
b=D2+9.35+.67;x=tt(.5);put(fx,b,sin(np.cumsum(58+40*np.exp(-x*25))/sr)*np.exp(-x*9)+flt(ns(.5),600)*np.exp(-x*30)*1.5,.85)  # 툭!
# 벌떡: 숨을 한꺼번에
g=breath(1.25,True,500,5200)*np.concatenate([np.linspace(.6,1.4,int(.95*sr)),np.linspace(1.4,0,int(1.25*sr)-int(.95*sr))]);rv=sin(150*tt(1.25)+.8*sin(6*tt(1.25)))*.0;put(fx,GG+.42,g,.5);put(fx,GG+.5,rus(.4),.35)
for j in range(7):put(fx,GG+1.95+j*.82,breath(.36,False,350,2600),.2*(1-.07*j));put(fx,GG+2.35+j*.82,breath(.36,True,500,3600),.16*(1-.07*j))
ow=S['b6']-.4
for j in range(4):x=tt(.16);put(fx,ow+j*.42,sin(78*x)*np.exp(-x*32)+flt(ns(.16),500)*np.exp(-x*40),.3,.1)
for j in range(4):x=tt(.16);put(fx,S['b7']+.1+j*.45,sin(74*x)*np.exp(-x*32)+flt(ns(.16),500)*np.exp(-x*40),.24,.2)
for j in range(5):x=tt(.16);put(fx,S['b8']+1.0+j*.62,sin(74*x)*np.exp(-x*32)+flt(ns(.16),500)*np.exp(-x*40),.15,.3*(-1)**j)
# 낮은 충격: 정적이 시작될 때, 신발이 없을 때
def sub(d=2.6):x=tt(d);return sin(np.cumsum(36+26*np.exp(-x*5))/sr)*np.exp(-x*1.5)*np.minimum(1,x*80)
put(fx,S['g1']-.02,sub(1.8),.12);put(fx,E['b8']+2.7+1.9,sub(),.42);put(fx,S['n11']-.1,sub(),.1)
# 목소리
def lev(x,g):return x/np.sqrt(np.mean(x[np.abs(x)>.15*np.abs(x).max()]**2))*.14*g
def room(x,d=.35,g=.25,lo=3500):L=int(d*3*sr);ir=r.normal(size=L)*np.exp(-np.arange(L)/sr*3/d);ir=flt(ir/np.sqrt((ir**2).sum()),lo);return np.concatenate([x,np.zeros(L-1)])+g*fftconvolve(x,ir)
for a,d,c,w,n in TT:
    if w=='_':continue
    x=W[n].astype(float)
    if w=='N':put(vo,a,lev(x,1.0),1)
    elif w=='K':put(vo,a,room(lev(flt(x,5200),1.05),.25,.22),1)   # 속마음: 머릿속 울림
    elif w=='C':put(vo,a,room(lev(x,1.0),.3,.2),1)
    elif w=='B':put(vo,a,lev(x,.5 if n!='b3' else .75),1)
    elif w=='M':put(vo,a,room(lev(flt(x,520,'lp',4),1.0),.5,.9,700),.62,.55)        # 문밖에서 웅얼거리는 소리
    elif w=='G':
        y=lev(x,1.0);near=y+.35*flt(y,[2500,9000],'bp');x0=room(near,.12,.1)
        if n=='g1':put(vo,a,x0,1.1,-.25);put(vo,a+.011,x0,.35,.6)       # 머리 바로 위
        else:put(vo,a,x0,1.35,.95)                                         # 귀 바로 옆
ev=np.convolve(np.abs(vo).max(1),np.ones(7200)/7200,'same');dk=1-.45*np.clip(ev*14,0,1);y=amb*dk[:,None]+fx*(1-.35*np.clip(ev*14,0,1))[:,None]+vo
for a,b_ in[(SIL,SIL+1.6),(E['n13']+.85,S['g2'])]:  # 완전한 정적
    y*=(1-np.clip((t-a)/.02,0,1)*np.clip((b_-t)/.02,0,1))[:,None]
y=np.tanh(y*1.25)/1.25;y*=.86/np.abs(y).max();y[-int(.03*sr):]*=np.linspace(1,0,int(.03*sr))[:,None]
with wave.open('work/m13.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
import subprocess as sp;print(END,sp.run('ffmpeg -hide_banner -i work/m13.wav -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Int|True|LRA)"',shell=True,capture_output=True,text=True).stdout)
for n in S:
    a,b_=int(S[n]*sr),int(E[n]*sr);q=lambda z:20*np.log10(np.sqrt((z[a:b_]**2).mean())+1e-9)
    if n[0]!='_':print(n,round(q(vo),1),round(q(y-vo) if 0 else q(amb+fx),1),end=' | ')
if len(sys.argv)>2:sp.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m13.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%s,alimiter=limit=.84:level=0'%(sys.argv[3] if len(sys.argv)>3 else '1'),'-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
