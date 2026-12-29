"""효과음과 음악. page의 SFX=[[초,종류],...]와 T로 만든다. mix(SFX,T,path,seed)"""
import numpy as np,wave
sr=48000
def mix(SFX,T,path,key=0,bpm=104,vo=()):
    # vo=[(시작초, 48kHz 음성, 크기)] 해설이 나오면 음악과 효과음을 낮춘다
    D=T[-1];N=int(D*sr);mu=np.zeros((N+sr*3,2));fx=np.zeros_like(mu);r=np.random.default_rng(5)
    def add(b,t,x,g,pan=0):
        a=int(t*sr)
        if a<0 or a>=N:return
        l,q=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);x=x[:len(b)-a];b[a:a+len(x)]+=g*np.stack([x*l,x*q],1)*1.3
    tt=lambda d:np.arange(int(d*sr))/sr;f=lambda n:440*2**((n+key-69)/12);S=lambda p:np.sin(2*np.pi*p)
    def mar(n,d=.7):x=tt(d);w=f(n);return (S(w*x)*np.exp(-x*6)+.45*S(3.93*w*x)*np.exp(-x*16)+.12*S(9.2*w*x)*np.exp(-x*38))*np.minimum(1,x*700)
    def bas(n,d=.42):x=tt(d);w=f(n);return (S(w*x)+.3*S(2*w*x))*np.exp(-x*4.5)*np.minimum(1,x*250)*np.minimum(1,(d-x)*60)
    def pad(ns,d):x=tt(d);return sum(S(f(n)*x+.0015*S(.7*x+n))+.3*S(f(n)*2.003*x) for n in ns)*np.minimum(1,x*3)*np.minimum(1,(d-x)*3)/len(ns)
    kx=tt(.24);kick=S(52*kx+7*(1-np.exp(-kx*32)))*np.exp(-kx*15);sx=tt(.09);n=r.normal(size=len(sx));shk=(n-np.convolve(n,np.ones(6)/6,'same'))*np.exp(-sx*48)*np.minimum(1,sx*180);cx=tt(.14);n=r.normal(size=len(cx));snp=(n-np.convolve(n,np.ones(14)/14,'same'))*np.exp(-cx*34)
    b=60/bpm;ch=[(48,[64,67,71,74]),(45,[64,67,72,76]),(53,[65,69,72,76]),(43,[65,67,71,74])];pat=[0,None,2,1,None,3,2,None,1,None,3,2,None,1,2,3];q=b/4;k=0
    while k*q<D-.4:
        s=k%16;t=k*q+(q*.16 if k%2 else 0);ro,no=ch[(k//16)%4];v=.85+.15*r.random()
        if s in(0,7,10):add(mu,t,bas(ro-12+(7 if s==10 else 0)),.34)
        if s in(0,8):add(mu,t,kick,.5)
        if s in(4,12):add(mu,t,snp,.10,.1)
        if k%2==0:add(mu,t,shk,.035*v,-.35)
        if pat[s] is not None:add(mu,t,mar(no[pat[s]]+(12 if (k//16)%8>3 and s in(5,10) else 0)),.17*v,.45*np.sin(k*1.3))
        if s==0:add(mu,t,pad(no,b*4),.05)
        k+=1
    def sw(a,c,d,e=8):x=tt(d);return S(np.cumsum(np.linspace(a,c,len(x)))/sr)*np.exp(-x*e)*np.minimum(1,x*500)
    for t,kind in SFX:
        if kind=='pop':add(fx,t,sw(380,980,.12,16),.33)
        elif kind=='plop':add(fx,t+.27,sw(820,330,.13,18),.33,.25)
        elif kind=='click':add(fx,t,sw(1900,900,.03,60),.4);add(fx,t+.07,sw(1500,700,.03,60),.25)
        elif kind=='thud':x=tt(.3);add(fx,t+.06,S(70*x+5*(1-np.exp(-x*30)))*np.exp(-x*15)+.15*r.normal(size=len(x))*np.exp(-x*60),.6,.2)
        elif kind=='bonk':add(fx,t,sw(620,190,.2,14),.5,.2);add(fx,t+.05,sw(300,1700,.42,6),.13,.5)
        elif kind=='sad':add(fx,t,sw(392,370,.3,4),.2);add(fx,t+.3,sw(330,262,.6,4),.22)
        elif kind=='ding':
            for j,n_ in enumerate([79,84]):add(fx,t+j*.09,mar(n_,1.2),.34,.2)
        elif kind=='tada':
            for j,n_ in enumerate([67,72,76,79,84]):add(fx,t+j*.085,mar(n_,1.5),.32,(j-2)*.25)
        elif kind=='whoosh':
            x=tt(.45);n_=r.normal(size=len(x));add(fx,t-.1,np.convolve(n_,np.ones(16)/16,'same')*np.sin(np.pi*x/.45)**2,.4)
        elif kind in('talk','hey'):
            u=t+.02;e=t+(.42 if kind=='hey' else .92);base=74
            while u<e:
                x=tt(.075);p=f(base+r.choice([0,2,4,5,7,9]))*(1+.05*S(9*x));ph=np.cumsum(p)/sr;add(fx,u,(S(ph)+.4*S(2*ph)+.25*S(3*ph))*np.sin(np.pi*x/.075)**.7,.12,-.2);u+=.088+(.05 if r.random()<.18 else 0)
    # 말하거나 효과음이 날 때 음악을 살짝 낮춘다
    en=np.convolve(np.abs(fx).max(1),np.ones(4800)/4800,'same');mu*=(1-.42*np.clip(en*14,0,1))[:,None]
    vb=np.zeros_like(mu)
    for t,x,g in vo:
        x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.17;x=np.tanh(x*1.5)/1.35;add(vb,t,x,g*.95)
    if len(vo):
        ev=np.convolve(np.abs(vb).max(1),np.ones(9600)/9600,'same');dk=np.clip(ev*22,0,1);mu*=(1-.62*dk)[:,None];fx*=(1-.45*dk)[:,None]
    y=mu+fx+vb;L=int(1.1*sr);ir=r.normal(size=(L,2))*np.exp(-np.arange(L)/sr*5.5)[:,None];ir/=np.sqrt((ir**2).sum(0));M=len(y)+L;w=np.fft.irfft(np.fft.rfft(y,M,axis=0)*np.fft.rfft(ir,M,axis=0),M,axis=0)[:len(y)]
    y=(y+(.05 if len(vo) else .13)*w)[:N];e=int(.8*sr);y[-e:]*=np.linspace(1,0,e)[:,None];y=np.tanh(y*1.15);y/=np.abs(y).max()/.85
    with wave.open(path,'wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((y*32767).astype('<i2').tobytes())
