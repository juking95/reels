"""으스스한 이야기용 소리. mix(SFX,D,path,vo)  vo=[(초,48kHz 음성,크기)]"""
import numpy as np,wave
sr=48000
def mix(SFX,D,path,vo=(),turn=12.9,calm=None,hi0=23.4):
    N=int(D*sr);r=np.random.default_rng(9);mu=np.zeros((N+sr*4,2));fx=np.zeros_like(mu);vb=np.zeros_like(mu);tt=lambda d:np.arange(int(d*sr))/sr;S=lambda p:np.sin(2*np.pi*p);f=lambda n:440*2**((n-69)/12)
    def add(b,t,x,g,pan=0):
        a=max(0,int(t*sr));x=x[:max(0,len(b)-a)];l,q=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);b[a:a+len(x)]+=1.3*g*np.stack([x*l,x*q],1)
    def lp(x,k):return np.convolve(x,np.hanning(k)/np.hanning(k).sum(),'same')
    ns=lambda d:r.normal(size=int(d*sr))
    # 오르골
    def box(n,d=1.8,det=0):x=tt(d);w=f(n+det);return (S(w*x)+.4*S(3.01*w*x)*np.exp(-x*5)+.18*S(6.2*w*x)*np.exp(-x*12))*np.exp(-x*2.7)*np.minimum(1,x*600)
    mel=[69,72,76,75,72,69,68,71,69,64,None,68];t=.5;k=0
    while t<turn-.3:
        n=mel[k%12]
        if n:add(mu,t,box(n+12),.075,.35*np.sin(k))
        if k%4==0:add(mu,t,box(n-12 if n else 57,2.6),.07,-.2)
        t+=.43;k+=1
    t=turn+.9;k=0
    while t<D-7.5:
        n=mel[k%12]
        if n and not(calm and calm[0]-1.2<t<calm[1]):add(mu,t,box(n+12,2.4,-.35*r.random()),.05,.5*np.sin(k*1.7))
        t+=.86+.25*r.random();k+=1
    x=tt(D);env=np.clip((x-turn+.5)/6,0,1);cm=np.ones(len(x)) if not calm else 1-np.clip((x-calm[0])*2,0,1)*np.clip((calm[1]-x)*12,0,1);dr=S(55*x+.4*S(.13*x))+.6*S(58.3*x)+.35*S(82.6*x+.2*S(.21*x));add(mu,0,dr*(.018+.085*env)*cm,1);add(mu,0,lp(ns(D),140)*(.12+.3*env)*(1+.4*S(.11*x))*cm,.8)
    hi=S(1244*x+2*S(.3*x))+S(1318*x+2*S(.23*x));add(mu,0,hi*np.clip((x-hi0)/13,0,1)**2*.022*cm,1,.3)
    if calm:
        for i,n in enumerate([72,76,79,84,79,76,77,81,84,81]):
            if calm[0]+.1+i*.44<calm[1]-.2:add(mu,calm[0]+.1+i*.44,box(n),.085,.3*(-1)**i)
    for t,k in SFX:
        if k=='print':
            x=tt(.95);add(fx,t,(S(210*x+.6*S(31*x))*.5+lp(ns(.95),6)*.9)*(np.sin(2*np.pi*7*x)>-.3)*np.minimum(1,x*30)*np.minimum(1,(.95-x)*20),.13,.15)
        elif k=='shatter':
            x=tt(.9);add(fx,t,(ns(.9)-lp(ns(.9),5))*np.exp(-x*16),.33,.2)
            for j in range(16):add(fx,t+r.random()*.32,box(90+r.integers(0,22),.5)*np.exp(-tt(.5)*9),.12,r.random()*1.2-.6)
        elif k=='rain':
            x=tt(3.05);w=ns(3.05);add(fx,t,(w-lp(w,9))*.35*np.minimum(1,x*9)*np.minimum(1,(3.05-x)*9)+lp(w,30)*.8*np.minimum(1,(3.05-x)*9),.2)
            for j in range(10):add(fx,t+.1+j*.285,lp(ns(.09),7)*np.exp(-tt(.09)*35),.5,(-1)**j*.3)
        elif k=='pin':x=tt(.05);add(fx,t,S(900*x)*np.exp(-x*90)+.6*ns(.05)*np.exp(-x*140),.3,r.random()-.5)
        elif k=='cut':x=tt(.35);add(fx,t-.08,lp(ns(.35),24)*np.sin(np.pi*x/.35)**2,.35)
        elif k=='whoosh':x=tt(.5);add(fx,t,lp(ns(.5),12)*np.sin(np.pi*x/.5)**2,.4)
        elif k=='beep':x=tt(.14);add(fx,t,S(1180*x)*np.exp(-x*14),.22)
        elif k=='low':x=tt(2.4);add(fx,t,S(np.cumsum(np.linspace(74,41,len(x)))/sr)*np.exp(-x*1.7)*np.minimum(1,x*60),.5)
        elif k=='boom':x=tt(3);add(fx,t,S(np.cumsum(38+60*np.exp(-x*9))/sr)*np.exp(-x*1.6)+lp(ns(3),40)*np.exp(-x*5),.8)
        elif k=='creak':x=tt(1.15);p=np.cumsum(170+70*x+40*S(3.1*x)+25*r.normal(size=len(x)).cumsum()/900)/sr;add(fx,t,np.sign(S(p))*lp(np.abs(ns(1.15)),60)*np.sin(np.pi*x/1.15)*.5,.17,.5)
        elif k=='chime':
            for j,n in enumerate((88,84)):x=tt(1.5);add(fx,t+j*.34,(S(f(n)*x)+.35*S(2*f(n)*x)*np.exp(-x*4)+.12*S(4*f(n)*x)*np.exp(-x*8))*np.exp(-x*3.2)*np.minimum(1,x*400),.17,-.1)
        elif k=='ding':x=tt(.9);add(fx,t,(S(1568*x)+.4*S(3136*x))*np.exp(-x*6)*np.minimum(1,x*600),.16)
        elif k=='drop':x=tt(.12);add(fx,t,S(np.cumsum(700+1500*(x/.12)**2)/sr)*np.exp(-x*30),.2,r.random()-.5)
        elif k=='slide':x=tt(.55);add(fx,t,lp(ns(.55),30)*np.sin(np.pi*x/.55)**.7,.5)
        elif k=='hum':x=tt(3);add(fx,t,(S(120*x)+.5*S(240*x)+.25*S(360*x))*np.minimum(1,x*4)*np.minimum(1,(3-x)*4),.045)
        elif k=='flick':x=tt(.13);add(fx,t,np.sign(S(120*x))*ns(.13)*np.exp(-x*20),.12)
        elif k=='paper':w=ns(.6);x=tt(.6);add(fx,t,(w-lp(w,7))*np.abs(S(3.2*x+.1))*np.sin(np.pi*x/.6),.16)
        elif k=='step':x=tt(.3);add(fx,t,S(62*x)*np.exp(-x*20)+lp(ns(.3),22)*np.exp(-x*26)*1.5,.55,.1);
        elif k=='heart':
            x=tt(.22);b=S(46*x+2*(1-np.exp(-x*40)))*np.exp(-x*19);add(fx,t,b,.42);add(fx,t+.21,b,.26)
    for t,v,g in vo:v=v/np.sqrt(np.mean(v[np.abs(v)>.02]**2))*.17;add(vb,t,np.tanh(v*1.5)/1.35,g)
    ev=np.convolve(np.abs(vb).max(1),np.ones(9600)/9600,'same');dk=np.clip(ev*22,0,1);mu*=(1-.72*dk)[:,None];fx*=(1-.68*dk)[:,None];mu*=.8;fx*=.8;y=mu+fx+vb
    L=int(2.2*sr);ir=r.normal(size=(L,2))*np.exp(-np.arange(L)/sr*2.9)[:,None];ir/=np.sqrt((ir**2).sum(0));Q=len(y)+L;w=np.fft.irfft(np.fft.rfft(mu*1.0+fx*.8+vb*.35,Q,axis=0)*np.fft.rfft(ir,Q,axis=0),Q,axis=0)[:len(y)]
    y=(y+.16*w)[:N];e=int(.7*sr);y[-e:]*=np.linspace(1,0,e)[:,None];y=np.tanh(y*1.2);y/=np.abs(y).max()/.88
    with wave.open(path,'wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((y*32767).astype('<i2').tobytes())
