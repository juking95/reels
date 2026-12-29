"""이야기 롱폼용 소리 도구: 악기, 효과음, 믹스"""
import numpy as np,wave
sr=48000;r=np.random.default_rng(4);tt=lambda d:np.arange(int(d*sr))/sr;S=lambda p:np.sin(2*np.pi*p);f=lambda n:440*2**((n-69)/12);ns=lambda d:r.normal(size=int(d*sr))
def lp(x,k):w=np.hanning(k+2);return np.convolve(x,w/w.sum(),'same')
def cel(n,d=1.7):x=tt(d);w=f(n);return(S(w*x)+.35*S(4*w*x)*np.exp(-x*9)+.12*S(9.1*w*x)*np.exp(-x*22))*np.exp(-x*3.1)*np.minimum(1,x*900)
def piz(n,d=.5):x=tt(d);w=f(n);return(S(w*x)+.5*S(2*w*x)*np.exp(-x*12)+.25*S(3*w*x)*np.exp(-x*20))*np.exp(-x*9)*np.minimum(1,x*500)
def pad(ns_,d):
    x=tt(d);o=0
    for n in ns_:
        for k in(-.06,.05):w=f(n+k);o=o+S(w*x+.3*S(.23*x))+.3*S(2*w*x)+.12*S(3*w*x)
    return o/len(ns_)*np.minimum(1,x/.9)*np.minimum(1,(d-x)/.9)
def bass(n,d=.45):x=tt(d);return np.tanh(1.6*S(f(n)*x))*np.exp(-x*5)*np.minimum(1,x*300)
def fxs(k,a=1.0):
    if k=='pop':x=tt(.13);return S(np.cumsum(420+900*np.exp(-x*45)*a)/sr)*np.exp(-x*32)*.8
    if k=='thunk':x=tt(.5);return S(np.cumsum(60+90*np.exp(-x*40))/sr)*np.exp(-x*9)+.25*lp(ns(.5),16)*np.exp(-x*40)
    if k=='tick':x=tt(.05);return S(2100*x)*np.exp(-x*110)*.5
    if k=='key':x=tt(.07);return(lp(ns(.07),5)*1.4+.4*S(1500*x))*np.exp(-x*70)
    if k=='bigkey':x=tt(.35);return S(np.cumsum(90+160*np.exp(-x*50))/sr)*np.exp(-x*14)+lp(ns(.35),6)*np.exp(-x*55)*1.3
    if k=='swish':x=tt(.32);return lp(ns(.32),9)*np.sin(np.pi*x/.32)**2*1.6
    if k=='rev':x=tt(2.5);return(lp(ns(2.5),14)*1.4+.35*S(np.cumsum(180+900*(x/2.5)**2)/sr)*(np.sin(2*np.pi*(6+14*x)*x)>0))*(x/2.5)**1.6*np.minimum(1,(2.5-x)*18)
    if k=='birth':
        o=np.zeros(int(3*sr))
        for i,n in enumerate([72,76,79,84,88,91,96]):c=cel(n,2.4);j=int(i*.055*sr);o[j:j+len(c)]+=c
        x=tt(3);return o*.55+S(np.cumsum(70+60*np.exp(-x*8))/sr)*np.exp(-x*4)*.8
    if k=='rise':x=tt(2.6);return(S(np.cumsum(180+720*(x/2.6)**2.2)/sr)*.5+lp(ns(2.6),10)*.6)*(x/2.6)**1.7*(.65+.35*S((6+7*x)*x))*np.minimum(1,(2.6-x)*40)
    if k=='boing':x=tt(.6);return S(np.cumsum(230+130*np.sin(2*np.pi*11*x)*np.exp(-x*5)+120*np.exp(-x*9))/sr)*np.exp(-x*6)
    if k=='pen':x=tt(1.0);return(ns(1)-lp(ns(1),5))*np.abs(S(4.5*x))**2*np.sin(np.pi*x)*.35
    if k=='stamp':x=tt(.6);return S(np.cumsum(70+140*np.exp(-x*35))/sr)*np.exp(-x*8)*1.2+lp(ns(.6),12)*np.exp(-x*30)
    if k=='ding':return cel(96,1.2)
    if k=='rain':x=tt(5);w=ns(5);return((w-lp(w,8))*.3+lp(w,40)*.9)*np.minimum(1,x*3)*np.minimum(1,(5-x)*1.5)
    if k=='off':x=tt(.9);return S(np.cumsum(420*np.exp(-x*3.2)+40)/sr)*np.exp(-x*3)*.6
def add(b,t,x,g,p=0):
    a=int(max(0,t)*sr);x=x[:max(0,len(b)-a)];b[a:a+len(x)]+=g*np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.3
def mix(mu,fx,vo,N,path):
    vb=np.zeros_like(mu)
    for t,v in vo:v=v/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*.17;add(vb,t,np.tanh(v*1.5)/1.35,1)
    ev=np.convolve(np.abs(vb).max(1),np.ones(9600)/9600,'same');dk=np.clip(ev*22,0,1);mu=mu*(1-.5*dk)[:,None];fx=fx*(1-.5*dk)[:,None]
    L=int(1.8*sr);ir=r.normal(size=(L,2))*np.exp(-np.arange(L)/sr*3.6)[:,None];ir/=np.sqrt((ir**2).sum(0));Q=len(mu)+L
    w=np.fft.irfft(np.fft.rfft(mu+.5*fx+.12*vb,Q,axis=0)*np.fft.rfft(ir,Q,axis=0),Q,axis=0)[:len(mu)]
    y=(mu+fx+vb+.17*w)[:N];e=int(.5*sr);y[-e:]*=np.linspace(1,0,e)[:,None];y=np.tanh(y*1.15);y/=np.abs(y).max()/.88
    with wave.open(path,'wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((y*32767).astype('<i2').tobytes())
