"""python3 ep016.py [work/ep016_raw.mp4 out.mp4]  네온 웅웅거림, 사진 기계 소리, 셔터, 커튼. 거꾸로 된 세상에서는 기계 소리도 낮고 느리게 뒤집힌다."""
import sys,json,subprocess as sp,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
s=open('ep016.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);S={x[4]:x[0] for x in TT};E={x[4]:x[0]+x[1] for x in TT};W=np.load('ep016.voice.npz');sr=48000;END=round(E['_e']+.4,2);N=int(END*sr);r=np.random.default_rng(16)
tt=lambda d:np.arange(int(d*sr))/sr;sin=lambda p:np.sin(2*np.pi*p);ns=lambda d:r.normal(size=int(d*sr));flt=lambda x,a,k='lp',o=2:sosfilt(butter(o,a,k,fs=sr,output='sos'),x)
amb=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros((N,2));t=np.arange(N)/sr;env=lambda *k:np.interp(t,[a for a,_ in k],[b for _,b in k])
def put(b,at,x,g=1,pan=0):
    i=int(at*sr)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)]
    for c in(0,1):
        q=pan if c else -pan;d=int(sr*.0006*max(0,-q));m=min(len(x),N-i-d)
        if m>0:b[i+d:i+d+m,c]+=x[:m]*g*(1+.7*q)/1.15
def room(x,d=.35,g=.25,lo=3500):L=int(d*3*sr);ir=r.normal(size=L)*np.exp(-np.arange(L)/sr*3/d);ir=flt(ir/np.sqrt((ir**2).sum()),lo);return np.concatenate([x,np.zeros(L-1)])+g*fftconvolve(x,ir)
F1=E['c1']+.32;F2=E['c2']+.32;W0=E['c3']+.22;FS=S['first']+1.0;RE=E['first']+.25;X1=S['x1'];RUN=S['run']-.15;REV=S['rev']-.25;ST=S['strip']-.15;X2=S['x2'];PD=S['_b']-.05;BY=S['bye']-.35;EN=S['_e']-.1
# 바탕: 부스 안 환풍기와 네온. 밖에서는 네온이 커지고, 거꾸로 된 세상에서는 먹먹해진다
fan=flt(r.normal(size=N),[90,520],'bp');air=flt(r.normal(size=N),[900,3200],'bp');buz=np.tanh(3*sin(120*t))*.3+sin(240*t)*.5+.3*sin(360*t)
k_=env((0,1),(W0,1),(W0+1.4,.25),(FS,.0),(RE,.0),(RUN,.0),(RUN+.1,1),(REV-.05,.9),(REV,.35),(ST,.35),(X2-.2,.12),(PD,.1),(BY,1),(EN,.7),(EN+1.3,.5),(EN+1.35,.06),(END,.05))
amb+=(fan*.07*k_)[:,None];amb+=(air*.007*k_)[:,None];out=env((E['hook']+.18,0),(E['hook']+.22,1),(S['rule']+1.9,1),(S['rule']+1.95,.25),(RUN,.2),(RUN+.1,1),(REV,1.1),(ST,.8),(X2-.2,.2),(BY-.02,.2),(BY,1),(EN,.2),(END,0));amb+=(buz*.012*out*(.8+.2*np.sign(sin(7.3*t)*sin(1.1*t)+.6)))[:,None]
dr=sin(43*t+.5*sin(.09*t))+.6*sin(45.3*t)+.3*sin(64*t+.3*sin(.17*t))
amb+=(dr*.05*env((0,.7),(S['c1'],.35),(S['c2'],.5),(S['c3'],.8),(W0,1.0),(FS-.5,1.5),(FS-.35,0),(FS,0),(FS+.1,.6),(RE,.8),(X1-.4,1.5),(X1-.3,0),(E['x1'],.1),(RUN,.9),(E['run'],.3),(REV,.2),(S['rev']+1.0,.2),(E['rev'],.5),(ST+2.6,.8),(X2-.4,1.5),(X2-.25,0),(E['x2'],.2),(PD+.1,1.3),(BY-.25,1.4),(BY-.05,0),(BY+1.5,.4),(EN,.8),(EN+1.3,1.2),(END,.2)))[:,None]
st=(sin(1180*t+1.5*sin(.31*t))+sin(1251*t+1.2*sin(.27*t)))*.005;amb+=(st*env((0,0),(W0,0),(FS-.4,1.5),(FS-.35,0),(E['rev'],0),(ST+2.5,1.1),(X2-.3,0),(PD,0),(BY-.1,1.6),(BY-.05,0),(EN,0),(END-1,1),(END,0)))[:,None]
def sub(d=2.4,f=38,a=40):x=tt(d);return sin(np.cumsum(f+a*np.exp(-x*6))/sr)*np.exp(-x*1.7)*np.minimum(1,x*80)
def bell(f,d=.5,k=7):x=tt(d);return (sin(f*x)+.3*sin(2*f*x)+.12*sin(3*f*x))*np.exp(-x*k)*np.minimum(1,x*300)
def breath(d,inh=True,a=500,b=3200):x=tt(d);e_=np.sin(np.pi*np.clip(x/d,0,1)**(.75 if inh else .45))**1.4;return flt(flt(ns(d),[a,b],'bp')*e_,[a,b],'bp')
def shutter(at,g=1):
    for d,q in[(0,1),(.075,.7)]:x=tt(.06);put(fx,at+d,flt(ns(.06),[900,7000],'bp')*np.exp(-x*75)+.5*sin(190*x)*np.exp(-x*60),.42*q*g,.05)
    x=tt(.9);put(fx,at+.1,sin(np.cumsum(2400+2600*x)/sr)*np.exp(-x*3)*.5,.022*g,.1);put(fx,at-.01,sub(.5,60,50),.18*g)
hb=lambda:sin(46*tt(.24)+1.8*(1-np.exp(-tt(.24)*40)))*np.exp(-tt(.24)*17)
put(fx,0,sub(1.2),.22)
# 숫자 세기 삑 소리와 셔터
for a,f,z in[(S['c1']-.1,F1,988),(S['c2']-.1,F2,988),(W0,W0+1.5,932)]:
    for j in range(3):put(fx,a+(f-a)*j/3,bell(z,.22,16),.055,.15)
shutter(F1);shutter(F2)
for j,f in enumerate([784,988,1175]):put(fx,S['rule']-.42+j*.09,bell(f,.5,8),.045,.1)   # 안내음
# 기다림: 심장
k=S['c3']+.2
while k<FS-.45:u=(k-S['c3'])/(FS-S['c3']);put(fx,k,hb(),.16+.3*u);put(fx,k+.19,hb(),.1+.18*u);k+=np.interp(u,[0,1],[.95,.6])
put(fx,FS,sub(2.2,36,60),.36);x=tt(1.4);put(fx,FS,(sin(311*x+2*sin(5*x))+sin(329*x)+.6*sin(466*x))*np.exp(-x*2.2)*np.minimum(1,x*120),.05)
put(fx,RE+.05,breath(.4,True,600,4500),.4)
for j in range(2):put(fx,RE+.45+j*.42,hb(),.4);put(fx,RE+.62+j*.42,hb(),.25)
# 커튼, 발소리, 숨
def cur(at,g=1):
    x=tt(.5);put(fx,at,flt(ns(.5),[500,4200],'bp')*np.sin(np.pi*np.clip(x/.5,0,1)**.5)**1.5,.42*g)
    for j in range(7):x=tt(.05);put(fx,at+.02+j*.036,sin((2300+90*j)*x)*np.exp(-x*85),.07*g,-.3+.1*j)
def steps(a,b,d,g):
    k,j=a,0
    while k<b:x=tt(.2);put(fx,k,sin(74*x)*np.exp(-x*30)+flt(ns(.2),[500,2600],'bp')*np.exp(-x*52)*.55,g,.15*(-1)**j);k+=d;j+=1
cur(RUN-.06,.8);steps(RUN+.3,RUN+1.2,.29,.17);
for k in(RUN+.9,RUN+1.55):put(fx,k,breath(.45,False,350,2600),.2);put(fx,k+.32,breath(.3,True,600,3600),.12)
# 거꾸로: 안내음이 거꾸로, 낮게
q=np.concatenate([bell(f*.5,.6,5)[::-1]*.8 for f in(1175,988,740)]);put(fx,S['rev']+.95,room(q,.8,.8,2200),.05);put(fx,S['rev']+1.0,sub(2.2,34,40),.25)
# 사진이 나온다
x=tt(1.15);put(fx,ST+.05,(np.sign(sin(96*x))*.3+flt(ns(1.15),[400,2400],'bp'))*(.6+.4*np.sign(sin(13*x)))*np.minimum(1,x*20)*np.minimum(1,(1.15-x)*20),.085,.2)
for j in range(4):put(fx,ST+.35+j*.55,sub(.6,50-3*j,20),.12+.06*j)
# 유리를 두드린다(안쪽이라 먹먹하게), 밖에서는 아주 작게
def thump(a,b,d,g,lo):
    k,j=a,0
    while k<b:x=tt(.22);put(fx,k,flt(sin(120*x)*np.exp(-x*32)+flt(ns(.22),1400)*np.exp(-x*45),lo),g*(.85+.3*r.random()),.3*(-1)**j);k+=d;j+=1
thump(PD+.15,BY-.15,.175,.5,1200);thump(EN+.2,EN+1.9,.225,.20,500);thump(EN+2.0,END-.5,.34,.11,350)
cur(BY+.0,.8);steps(BY+.4,BY+2.0,.62,.26)
for j,f in enumerate([784,988,1175]):put(fx,BY-.0+j*.09,bell(f,.5,8),.05,.1)
x=tt(.3);put(fx,EN+1.05,flt(ns(.3),[300,2000],'bp')*np.exp(-x*40)+.6*sin(55*x)*np.exp(-x*14),.5);put(fx,EN+1.05,sub(2.4,34,46),.4)   # 불이 꺼진다
# 목소리
lev=lambda x,g:x/np.sqrt(np.mean(x[np.abs(x)>.15*np.abs(x).max()]**2))*.14*g
for a,d,c,w,n in TT:
    if w=='_':continue
    x=W[n].astype(float)
    if w=='N':put(vo,a,lev(x,1.0))
    elif w=='V':put(vo,a,room(lev(flt(x,[240,5600],'bp'),1.25),.16,.2),1,.05)
    elif w=='X':y=lev(x,1.0);put(vo,a,room(y+.3*flt(y,[2500,9000],'bp'),.12,.1),1.45,-.5 if n=='x1' else .5)
ev=np.convolve(np.abs(vo).max(1),np.ones(7200)/7200,'same');q=np.clip(ev*14,0,1);y=amb*(1-.5*q)[:,None]+fx*(1-.4*q)[:,None]+vo
for a,b_,g in[(FS-.42,FS-.02,.05),(X1-.32,X1-.02,.03),(X2-.3,X2-.03,.03),(BY-.16,BY-.02,0)]:y*=(1-(1-g)*np.clip((t-a)/.03,0,1)*np.clip((b_-t)/.02,0,1))[:,None]
y=np.tanh(y*1.3)/1.3;y*=.86/np.abs(y).max();y[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))[:,None]
with wave.open('work/m16.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
for n in S:
    if n[0]!='_':a,b_=int(S[n]*sr),int(E[n]*sr);l=lambda z:20*np.log10(np.sqrt((z[a:b_]**2).mean())+1e-9);print(n,round(l(vo),1),round(l(amb*(1-.5*q)[:,None]+fx*(1-.4*q)[:,None]),1),end=' | ')
if len(sys.argv)>2:sp.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m16.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-15:TP=-2,alimiter=limit=.68:level=0','-maxrate','9M','-bufsize','18M','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
