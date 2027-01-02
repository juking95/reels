"""python3 ep017.py [work/ep017_raw.mp4 out.mp4]  터널 울림, 이음매 소리, 참은 숨의 심장 소리, 유리에 글씨 쓰는 소리, 빈자리의 숨소리. 음악은 낮은 울림만."""
import sys,json,subprocess as sp,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
s=open('ep017.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);S={x[4]:x[0] for x in TT};E={x[4]:x[0]+x[1] for x in TT};W=np.load('ep017.voice.npz');sr=48000;END=round(E['_e']+.4,2);N=int(END*sr);r=np.random.default_rng(17)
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
WR=S['wr']+.25;WD=1.75;GH=E['fog']-.05;GD=1.15;FAR=S['far'];OLD=S['old']-.3;END0=S['_e']-.05;SLAM=END0+1.6;X2=S['x2']-.35
# 차 안 소리. 밖 장면에서 커지고, 숨을 참으면 멀어지고, 기사가 나타나면 거의 사라진다
ex=env((0,.8),(S['mine']-.14,.8),(S['mine']-.1,1.1),(S['pas']-.14,1.2),(S['pas']-.1,.8),(S['ok'],.6),(FAR,.8),(S['who'],.4),(GH,.15),(OLD,.0),(OLD+.5,.18),(X2,.1),(S['nav'],.1),(END0,.3),(SLAM,.35),(SLAM+.05,0),(END,0))
L0=flt(r.normal(size=N),[60,420],'bp');L1=flt(r.normal(size=N),[60,420],'bp');hi=flt(r.normal(size=N),[700,2600],'bp')
pu=.75+.25*np.cos(2*np.pi*15/7*t);amb[:,0]+=L0*.10*ex*pu;amb[:,1]+=L1*.10*ex*pu;amb+=(hi*.010*ex*pu)[:,None];amb+=((sin(52*t+.3*sin(.4*t))+.5*sin(104*t))*.016*ex)[:,None]
amb+=((sin(120*t)+.5*sin(240*t)+.25*sin(1920*t))*.0035*(1+.5*(np.sin(2*np.pi*7.3*t)>.6))*env((0,1),(OLD-.05,1),(OLD,0),(END,0)))[:,None]   # 형광등
k=.2
while k<GH:
    x=tt(.16);g=.18*np.interp(k,t[::4800],ex[::4800]);q=sin(64*x)*np.exp(-x*34)+flt(ns(.16),420)*np.exp(-x*45);put(fx,k,q,g,-.1);put(fx,k+.17,q,g*.7,.1);k+=.94
dr=sin(39*t+.5*sin(.09*t))+.6*sin(41.3*t)+.3*sin(58.3*t+.3*sin(.17*t))
amb+=(dr*.045*env((0,1),(S['rule'],.4),(S['ok'],.4),(S['cnt'],.5),(FAR-.05,.1),(FAR,.75),(S['who'],.55),(S['fog'],.5),(GH,1.2),(GH+GD,1.4),(OLD-.35,1.5),(OLD-.3,0),(OLD,0),(OLD+.05,.5),(E['old'],.45),(E['old']+.1,.9),(S['x1']-.2,.5),(S['x1'],.2),(E['x1'],.3),(X2,1.0),(S['x2'],.3),(E['x2'],.4),(E['x2']+.05,0),(S['nav'],0),(E['nav'],.0),(END0,1.0),(SLAM-.3,1.4),(SLAM-.25,0),(SLAM,0),(SLAM+.03,1.3),(END-.3,1),(END,0)))[:,None]
st=(sin(1180*t+1.5*sin(.31*t))+sin(1251*t+1.2*sin(.27*t)))*.005;amb+=(st*env((0,0),(S['who'],0),(GH,.7),(OLD-.35,1.6),(OLD-.3,0),(E['x1'],0),(X2+.3,1),(S['x2'],.2),(END0+.2,0),(SLAM-.3,1.2),(SLAM-.25,0),(END,0)))[:,None]
# 출구가 가까워질 때만 들리는 밝은 화음
ch=sum(sin(f*t+.4*sin(.5*t+f)) for f in(392,494,587,784))*.006;amb+=(ch*env((0,0),(S['cnt'],0),(FAR-.25,1.5),(FAR-.14,0),(END,0)))[:,None]
hb=lambda:sin(46*tt(.24)+1.8*(1-np.exp(-tt(.24)*40)))*np.exp(-tt(.24)*17);k=S['ok']+.35
while k<OLD-.3:
    if FAR-.35<k<FAR:k=FAR+.1
    u=(k-S['ok'])/(OLD-S['ok']);g=.17+.3*u;put(fx,k,hb(),g);put(fx,k+.19,hb(),g*.6);k+=np.interp(u,[0,.35,.6,1],[.9,.52,.66,.44])
def breath(d,inh=True,a=500,b=3200):x=tt(d);e=np.sin(np.pi*np.clip(x/d,0,1)**(.75 if inh else .45))**1.4;return flt(flt(ns(d),[a,b],'bp')*e,[a,b],'bp')
def sub(d=2.4,f=38,a=40):x=tt(d);return sin(np.cumsum(f+a*np.exp(-x*6))/sr)*np.exp(-x*1.7)*np.minimum(1,x*80)
put(fx,0,sub(1.2),.3);put(fx,E['hook']+.02,breath(.3,True,600,4500),.25)
# 시동, 줄에서 빠져나오는 바퀴
x=tt(.7);put(fx,S['mine']-.05,flt(ns(.7),[90,900],'bp')*(1+.9*np.sign(sin(13*x)))*np.sin(np.pi*x/.7)**.6,.16,.3);x=tt(2.4);put(fx,S['mine']+.5,(sin(np.cumsum(58+34*np.clip(x/2.0,0,1))/sr)+.5*sin(2*np.cumsum(58+34*np.clip(x/2.0,0,1))/sr)+flt(ns(2.4),300)*.5)*np.sin(np.pi*x/2.4)**.7,.075)
# 유리에 손가락으로 쓰는 소리
def squeak(at,f,d,g,pan):x=tt(d);w=np.cumsum(f*(1+.25*np.sin(np.pi*x/d))*(1+.01*r.normal(size=len(x)).cumsum()/60))/sr;put(fx,at,(sin(w)*.35+flt(ns(d),[1500,5200],'bp')*.8)*np.sin(np.pi*x/d)**.7*(1+.6*sin(41*x)),g,pan)
for j,k in enumerate(np.linspace(WR+.02,WR+WD-.22,9)):squeak(k,[900,1150,820,1240,980,1100,860,1300,940][j],.15+.05*(j%3),.085,-.35)
put(fx,S['ok']-.12,breath(.42,True,600,4500),.45)
for j,k in enumerate(np.arange(S['cnt']+.3,FAR-.3,.11)):x=tt(.05);put(fx,k,sin((1500+14*j)*x)*np.exp(-x*90),.045,.1)
put(fx,FAR,sub(1.0),.26);x=tt(1.6);put(fx,FAR-.02,flt(ns(1.6),[200,1800],'bp')*np.sin(np.pi*np.clip(x/1.6,0,1)**.4)**2,.15)
for j,k in enumerate(np.arange(FAR+.1,FAR+1.55,.075)):x=tt(.05);put(fx,k,sin((1600-24*j)*x)*np.exp(-x*80),.05,.1)
for k in(S['who']+.05,S['who']+.35,S['who']+.65):x=tt(.22);put(fx,k,flt(ns(.22),[400,2600],'bp')*np.sin(np.pi*x/.22)**2,.12)
# 빈자리의 숨: 손님이 타던 때부터 왼쪽 뒤에서 아주 작게(단서) → 창문에 김이 서릴 때 또렷해진다
k=S['pas']+1.6
while k<OLD-1.3:
    if not(FAR-.9<k<FAR+.4):g=np.interp(k,[S['pas'],S['ok'],S['who'],S['fog'],GH],[.03,.045,.08,.19,.36]);put(fx,k,breath(.6,True,500,3000),g*.7,-.8);put(fx,k+.68,breath(.8,False,300,2100),g,-.8)
    k+=1.7
for j,k in enumerate(np.linspace(GH+.02,GH+GD-.16,8)):squeak(k,[700,860,640,920,760,690,880,620][j],.17,.12,-.5)
# 기사가 나타난다
put(fx,OLD+.12,sub(1.6,34,50)*np.exp(-tt(1.6)*2.2),.85);x=tt(.12)
for k in(OLD+.12,OLD+.55,OLD+.62):put(fx,k,np.sign(sin(120*x))*ns(.12)*np.exp(-x*22),.10)
x=tt(1.3);put(fx,OLD+.12,(sin(311*x)+sin(329*x)+sin(466*x))*np.exp(-x*2.6)*np.minimum(1,x*40),.045)
put(fx,S['x1']-.45,breath(.4,True,500,3600),.16,-.3);put(fx,E['x1']+.1,breath(.7,False,300,2200),.14,-.3)
x=tt(1.1);put(fx,X2+.05,np.sign(sin(np.cumsum(115+55*x+30*sin(3.1*x)+20*r.normal(size=len(x)).cumsum()/900)/sr))*flt(np.abs(ns(1.1)),700)*np.sin(np.pi*x/1.1),.07,-.3)
put(fx,E['x2']+.15,breath(.5,True,500,4500),.20,.2)
b=tt(.9);ding=lambda f:(sin(f*b)+.35*sin(2*f*b))*np.exp(-b*6)*np.minimum(1,b*300);put(fx,S['nav']-.34,ding(988),.12);put(fx,S['nav']-.17,ding(1319),.12);put(fx,S['nav']+.55,sub(1.0,42,30),.22)
# 옆 창문: 이번엔 내 숨
put(fx,END0+.05,breath(.55,True,500,4200),.26,.3);put(fx,END0+.66,breath(.75,False,300,2600),.34,.3)
x=tt(.3);put(fx,SLAM,sub(2.2,34,60),.9,.3);put(fx,SLAM,sin(150*x)*np.exp(-x*30)+flt(ns(.3),1400)*np.exp(-x*40),.75,.4);put(fx,SLAM+.01,flt(ns(.2),[2500,7000],'bp')*np.exp(-tt(.2)*45),.2,.4)
# 목소리
lev=lambda x,g:x/np.sqrt(np.mean(x[np.abs(x)>.15*np.abs(x).max()]**2))*.14*g
for a,d,c,w,n in TT:
    if w=='_':continue
    x=W[n].astype(float)
    if w=='N':put(vo,a,lev(x,1.0))
    elif w=='M':put(vo,a,room(lev(x,1.2),.2,.2),1,0)
    elif w=='D':put(vo,a,room(lev(x,1.3),.2,.22),1,-.2)
    elif w=='V':put(vo,a,room(lev(flt(x,[260,5200],'bp'),1.25),.12,.15),1,.1)
    elif w=='X':y=lev(x,1.0);put(vo,a,room(y+.3*flt(y,[2500,9000],'bp'),.12,  .1),1.4,-.45 if n=='x1' else .15)
ev=np.convolve(np.abs(vo).max(1),np.ones(7200)/7200,'same');q=np.clip(ev*14,0,1);y=amb*(1-.5*q)[:,None]+fx*(1-.5*q)[:,None]+vo*1.12
for a,b_,g in[(OLD-.34,OLD+.1,.02),(FAR-.16,FAR-.02,.12),(SLAM-.28,SLAM-.01,.03)]:y*=(1-(1-g)*np.clip((t-a)/.03,0,1)*np.clip((b_-t)/.02,0,1))[:,None]
y=np.tanh(y*1.3)/1.3;y*=.86/np.abs(y).max();y[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))[:,None]
with wave.open('work/m17.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
for n in S:
    if n[0]!='_':a,b_=int(S[n]*sr),int(E[n]*sr);l=lambda z:20*np.log10(np.sqrt((z[a:b_]**2).mean())+1e-9);print(n,round(l(vo),1),round(l(amb*(1-.5*q)[:,None]+fx*(1-.4*q)[:,None]),1),end=' | ')
if len(sys.argv)>2:sp.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m17.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-15:TP=-2,alimiter=limit=.74:level=0','-maxrate','9M','-bufsize','18M','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
