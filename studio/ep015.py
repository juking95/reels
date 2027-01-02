"""python3 ep015.py [work/ep015_raw.mp4 out.mp4]  터널 울림, 이음매 소리, 참은 숨의 심장 소리. 음악은 낮은 울림만."""
import sys,json,subprocess as sp,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
s=open('ep015.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);S={x[4]:x[0] for x in TT};E={x[4]:x[0]+x[1] for x in TT};W=np.load('ep015.voice.npz');sr=48000;END=round(E['_e']+.4,2);N=int(END*sr);r=np.random.default_rng(15)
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
BR=S['_b']+1.55;STOP=S['nav']-.1;SL=STOP-1.6;FAR=S['far'];TURN=S['x1']-.55;END0=S['_e']-.05
# 차 안 소리: 바람, 바퀴, 엔진. 밖 장면에서는 커지고, 무서운 곳에서는 멀어진다
ex=env((0,1),(E['hook']+.18,1),(E['hook']+.22,1.7),(S['hold']-.17,1.7),(S['hold']-.13,.8),(FAR,.8),(S['ask'],.55),(S['seat'],.45),(S['talk'],.35),(TURN,.3),(S['x1'],.1),(E['x2'],.08),(SL,.1),(STOP,0),(END,0))
L0=flt(r.normal(size=N),[60,420],'bp');L1=flt(r.normal(size=N),[60,420],'bp');hi=flt(r.normal(size=N),[700,2600],'bp')
pu=.75+.25*np.cos(2*np.pi*15/7*t);amb[:,0]+=L0*.10*ex*pu;amb[:,1]+=L1*.10*ex*pu;amb+=(hi*.010*ex*pu)[:,None];amb+=((sin(52*t+.3*sin(.4*t))+.5*sin(104*t))*.016*ex)[:,None]
k=.2
while k<SL:  # 길 이음매: 덜컹
    x=tt(.16);g=.20*np.interp(k,t[::4800],ex[::4800]);q=sin(64*x)*np.exp(-x*34)+flt(ns(.16),420)*np.exp(-x*45);put(fx,k,q,g,-.1);put(fx,k+.17,q,g*.7,.1);k+=.94
# 낮은 울림과 얇은 현
dr=sin(41*t+.5*sin(.09*t))+.6*sin(43.4*t)+.3*sin(61.3*t+.3*sin(.17*t))
amb+=(dr*.045*env((0,.9),(S['rule'],.35),(S['hold'],.3),(S['cnt'],.5),(FAR-.05,.1),(FAR,1.2),(S['ask'],.6),(S['fog'],.8),(S['talk'],1.1),(TURN-.35,1.2),(TURN-.3,0),(TURN+.3,.0),(S['x1'],.2),(E['x1'],.35),(E['x1']+.4,1.0),(S['x2'],.6),(E['x2'],.9),(BR-.25,1.5),(BR-.2,0),(S['nav'],0),(END0,0),(END0+.1,1.3),(END-.4,1),(END,0)))[:,None]
st=(sin(1180*t+1.5*sin(.31*t))+sin(1251*t+1.2*sin(.27*t)))*.005;amb+=(st*env((0,0),(S['seat'],0),(S['talk'],.6),(TURN-.35,1.4),(TURN-.3,0),(E['x1'],.0),(BR-.3,1.5),(BR-.2,0),(END0+.5,0),(END-1,1),(END,0)))[:,None]
# 참은 숨: 심장이 점점 빨라진다
hb=lambda:sin(46*tt(.24)+1.8*(1-np.exp(-tt(.24)*40)))*np.exp(-tt(.24)*17);k=S['hold']+.3
while k<BR-.25:
    u=(k-S['hold'])/(BR-S['hold']);g=(.16+.34*u)*(.55 if S['x1']-.1<k<E['x1']+.1 or S['x2']-.1<k<E['x2']+.1 else 1);put(fx,k,hb(),g);put(fx,k+.19,hb(),g*.6);k+=np.interp(u,[0,.5,1],[.95,.68,.42])
def breath(d,inh=True,a=500,b=3200):x=tt(d);e=np.sin(np.pi*np.clip(x/d,0,1)**(.75 if inh else .45))**1.4;return flt(flt(ns(d),[a,b],'bp')*e,[a,b],'bp')
put(fx,S['hold']-.25,breath(.42,True,600,4500),.42)          # 흡! 하고 참는다
def sub(d=2.4,f=38,a=40):x=tt(d);return sin(np.cumsum(f+a*np.exp(-x*6))/sr)*np.exp(-x*1.7)*np.minimum(1,x*80)
put(fx,.0,sub(1.2),.2);put(fx,FAR,sub(1.6),.34)
x=tt(1.6);put(fx,FAR-.02,flt(ns(1.6),[200,1800],'bp')*np.sin(np.pi*np.clip(x/1.6,0,1)**.4)**2,.2)   # 출구가 빨려 나간다
n0,n1=S['cnt']+.4,S['cnt']+.9
for k in np.arange(n0,n1,.07):x=tt(.05);put(fx,k,sin(1900*x)*np.exp(-x*90),.05,.1)
for j,k in enumerate(np.arange(FAR+.15,E['far'],.075)):x=tt(.05);put(fx,k,sin((1500-22*j)*x)*np.exp(-x*80),.055,.1)
for k in(S['not']+.05,S['not']+.35,S['not']+.63):x=tt(.22);put(fx,k,flt(ns(.22),[400,2600],'bp')*np.sin(np.pi*x/.22)**2,.13)   # 고개 젓는 옷 소리
put(fx,S['seat']-.05,flt(ns(.6),[300,2000],'bp')*np.sin(np.pi*tt(.6)/.6)**2,.12)
x=tt(1.5);put(fx,S['fog']+.1,flt(ns(1.5),[1800,7000],'bp')*np.sin(np.pi*x/1.5)**2*(1+.5*sin(7*x)),.07,-.6)
# 기사의 숨: 앞에서부터 아주 작게 깔려 있다(단서)
k=S['seat']
while k<S['x2']+1.6:
    g=np.interp(k,[S['seat'],S['fog'],S['talk'],TURN,S['x1']],[.03,.07,.11,.13,.10]);put(fx,k,breath(.55,True,500,3000),g*.7,-.5);put(fx,k+.62,breath(.7,False,300,2100),g,-.5);k+=1.5
# 처음부터 하던 말이 되풀이된다
for n,a,g,p in[('hook',S['talk']+.15,.34,-.8),('good',S['talk']+.75,.30,.8),('ask',S['talk']+1.55,.34,-.6)]:
    q=flt(W[n].astype(float),[350,2600],'bp');q=q/np.sqrt(np.mean(q[np.abs(q)>.15*np.abs(q).max()]**2))*.1;put(fx,a,room(q,.7,1.1,2400),g,p)
# 돌아보는 목: 가죽 시트 삐걱
x=tt(1.1);put(fx,TURN+.1,np.sign(sin(np.cumsum(120+60*x+30*sin(3.3*x)+20*r.normal(size=len(x)).cumsum()/900)/sr))*flt(np.abs(ns(1.1)),700)*np.sin(np.pi*x/1.1),.07,-.3);put(fx,TURN+.12,sub(.8,36,26),.3)
for j in range(4):x=tt(.2);put(fx,S['x2']+.0+j*.34,sin(90*x)*np.exp(-x*26)+flt(ns(.2),[900,3000],'bp')*np.exp(-x*60)*.6,.22-.03*j,.4*(-1)**j)  # 등이 차례로 꺼진다
# 터져 나온 숨
put(fx,BR-.02,breath(.95,False,350,4200),.95);q=flt(W['hook'][:10]*0+0,1000) if 0 else None
put(fx,BR+.9,breath(.5,True,500,4500),.5)
x=tt(1.5);put(fx,SL,flt(ns(1.5),[1200,3600],'bp')*np.sin(np.pi*np.clip(x/1.5,0,1)**.6)*.5,.08)
b=tt(.9);ding=lambda f:(sin(f*b)+.35*sin(2*f*b))*np.exp(-b*6)*np.minimum(1,b*300);put(fx,S['nav']-.34,ding(988),.12);put(fx,S['nav']-.17,ding(1319),.12)
x=tt(.35);put(fx,END0+.02,sub(3,34,50),.75)
for j,k in enumerate([END0+.35,END0+.52]):x=tt(.18);put(fx,k,sin(150*x)*np.exp(-x*38)+flt(ns(.18),900)*np.exp(-x*50),.5,.3+.2*j)   # 유리에 손바닥
for j,k in enumerate(np.arange(END0+1.55,END0+2.9,.3)):x=tt(.25);put(fx,k,sin(84*x)*np.exp(-x*22)+flt(ns(.25),[800,2600],'bp')*np.exp(-x*50)*.5,.34,.5*(-1)**j)
put(fx,END0+1.2,breath(1.3,False,300,1900),.09,.5)
# 목소리
lev=lambda x,g:x/np.sqrt(np.mean(x[np.abs(x)>.15*np.abs(x).max()]**2))*.14*g
for a,d,c,w,n in TT:
    if w=='_':continue
    x=W[n].astype(float)
    if w=='N':put(vo,a,lev(x,1.0))
    elif w=='D':put(vo,a,room(lev(x,1.3),.2,.22),1,-.2)
    elif w=='V':put(vo,a,room(lev(flt(x,[260,5200],'bp'),1.25),.12,.15),1,.1)
    elif w=='X':y=lev(x,1.0);put(vo,a,room(y+.3*flt(y,[2500,9000],'bp'),.12,  .1),1.4,-.5 if n=='x1' else .6)
ev=np.convolve(np.abs(vo).max(1),np.ones(7200)/7200,'same');q=np.clip(ev*14,0,1);y=amb*(1-.5*q)[:,None]+fx*(1-.4*q)[:,None]+vo
for a,b_,g in[(TURN-.32,TURN+.08,.04),(BR-.22,BR-.02,0),(END0-.3,END0,.1),(FAR-.16,FAR-.02,.15)]:y*=(1-(1-g)*np.clip((t-a)/.03,0,1)*np.clip((b_-t)/.02,0,1))[:,None]
y=np.tanh(y*1.3)/1.3;y*=.86/np.abs(y).max();y[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))[:,None]
with wave.open('work/m15.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
for n in S:
    if n[0]!='_':a,b_=int(S[n]*sr),int(E[n]*sr);l=lambda z:20*np.log10(np.sqrt((z[a:b_]**2).mean())+1e-9);print(n,round(l(vo),1),round(l(amb*(1-.5*q)[:,None]+fx*(1-.4*q)[:,None]),1),end=' | ')
if len(sys.argv)>2:sp.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m15.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-15:TP=-2,alimiter=limit=.74:level=0','-maxrate','9M','-bufsize','18M','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
