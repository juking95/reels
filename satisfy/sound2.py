"""python3 sound2.py heart|race|glass 길이(초)  → work/<이름>.wav"""
import sys,json,numpy as np,wave
K,L=sys.argv[1],float(sys.argv[2]);sr=48000;N=int(L*sr);y=np.zeros((N+sr*5,2));bed=np.zeros_like(y);r=np.random.default_rng(5);f=lambda n:440*2**((n-69)/12);S=lambda p:np.sin(2*np.pi*p)
tt=lambda d:np.arange(int(d*sr))/sr
def add(t,x,pan=0,g=1,b=None):
    b=y if b is None else b;i=int(t*sr);a=(np.clip(pan,-1,1)+1)*np.pi/4;x=x[:max(0,len(b)-i)];b[i:i+len(x)]+=np.stack([x*np.cos(a),x*np.sin(a)],1)*g
def pop(n,d=.16):t=tt(d);q=f(n);return (S(np.cumsum(q*(1+.9*np.exp(-t*70)))/sr)+.25*S(2*q*t))*np.exp(-t*24)*np.minimum(1,t*2000)
def mar(n,d=.5):t=tt(d);q=f(n);return (S(q*t)+.35*S(3.93*q*t)*np.exp(-t*22)+.12*S(9.5*q*t)*np.exp(-t*50))*np.exp(-t*9)*np.minimum(1,t*1500)
def glass(n,d=2.6):
    t=tt(d);q=f(n);x=S(q*t)*np.exp(-t*1.9)+.45*S(q*1.004*t+.3)*np.exp(-t*1.7)+.3*S(2.76*q*t)*np.exp(-t*5)+.16*S(5.4*q*t)*np.exp(-t*11)+.08*S(8.9*q*t)*np.exp(-t*22);h=r.normal(size=len(t))*np.exp(-t*260);return (x+.18*h)*np.minimum(1,t*1200)*np.minimum(1,(d-t)*9)
def pad(ns,d):t=tt(d);return sum(S(f(n)*t)+.6*S(f(n)*1.004*t)+.25*S(2*f(n)*t) for n in ns)/len(ns)*np.minimum(1,t*1.5)*np.minimum(1,(d-t)*1.5)
PT=[0,2,4,7,9]
if K=='heart':
    D=json.load(open('heart.json'));E=[e for e in D['E'] if e[1]=='n'];last=-1;n1=E[-1][2]
    for t,_,n in E:
        if t-last<.034:continue
        last=t;k=int(17*(n/n1)**.62);m=60+12*(k//5)+PT[k%5];add(t,pop(m),r.random()*1.2-.6,.34 if n<30 else .2)
    ch=[(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)];t=0;i=0
    while t<D['full']:add(t,pad(ch[i%4],2.9),0,.07+.05*t/D['full'],bed);t+=2.5;i+=1
    F=D['full'];
    for j,n in enumerate([60,64,67,72,76,79,84]):add(F+.035*j,glass(n,3),(j-3)*.25,.16)
    for q in range(3):
        for o,g in ((0,.6),(.24,.42)):
            x=tt(.35);add(F+q*1.05+o,S(np.cumsum(50+40*np.exp(-x*30))/sr)*np.exp(-x*11),0,g)
    add(F,pad((48,55,60,64,67),3.1),0,.16,bed)
if K=='race':
    D=json.load(open('race.json'));last=-1;TW=D['O'][0][1]
    for j in range(3):add(.1+j*.36,mar(72),0,.35)
    add(1.18,mar(84,.7),0,.45);last=1.2
    for t,_,b,X,Y,h in D['E']:
        if t-last<.03 or t>TW+3:continue
        last=t;m=62+PT[int(X/1080*4.99)]+12*(1 if b%2 else 0);add(t,mar(m+12),X/540-1,min(.32,.06+h/3600)*(1 if t<TW else .4))
    t=1.2;i=0;B=.34;bs=[38,38,45,38,43,43,50,43,36,36,43,36,45,45,40,45]
    while t<TW-.1:
        x=tt(.3);add(t,(S(f(bs[i%16])*x)+.3*S(2*f(bs[i%16])*x))*np.exp(-x*8),0,.24,bed)
        if i%2:h=r.normal(size=int(.05*sr));h=h-np.convolve(h,np.ones(6)/6,'same');add(t,h*np.exp(-tt(.05)*70),.3,.09,bed)
        B=.34-.12*min(1,max(0,(t-TW+8)/8));t+=B/1.0;i+=1
    for j,n in enumerate([62,66,69,74,78,81,86]):add(TW+.05*j,glass(n,2.6),(j-3)*.25,.2);add(TW+.05*j,mar(n,.9),(3-j)*.25,.3)
    x=tt(.6);add(TW,S(np.cumsum(55+70*np.exp(-x*20))/sr)*np.exp(-x*7),0,.5);add(TW+.1,pad((50,57,62,66,69),3),0,.17,bed)
if K=='glass':
    MN=[72,74,76,77,79];q=6.7;Bq=.37;SG=[(2,1),(2,1),(3,1),(4,1),(4,1),(3,1),(2,1),(1,1),(0,1),(0,1),(1,1),(2,1),(2,1.5),(1,.5),(1,2),(2,1),(2,1),(3,1),(4,1),(4,1),(3,1),(2,1),(1,1),(0,1),(0,1),(1,1),(2,1),(1,1.5),(0,.5),(0,2)]
    for t,n in [(1.0,4),(2.05,3),(3.1,2),(4.15,1),(5.2,0)]:add(t,glass(MN[n],3.2),(n-2)*.25,.5)
    BS=[48,55,48,55,53,55,48,55];b=0
    for n,l in SG:add(q,glass(MN[n]),(n-2)*.35,.5);q+=l*Bq
    for j in range(8):add(6.7+j*4*Bq,pad((BS[j],BS[j]+12,BS[j]+(16 if BS[j]!=55 else 19)),4*Bq+.5),0,.13,bed)
    TE=q-2*Bq+.75
    for j in range(26):
        d=.05+.09*r.random();x=tt(d);w=350+1500*r.random();add(TE+r.random()**2*.6,S(np.cumsum(w*(1+1.4*x/d))/sr)*np.sin(np.pi*x/d),r.random()*1.2-1,.13)
    h=r.normal(size=int(.5*sr));add(TE,np.convolve(h,np.ones(5)/5,'same')*np.exp(-tt(.5)*13),-.5,.28)
    for j,n in enumerate([72,76,79,84]):add(TE+.55+.09*j,glass(n,2.4),(j-1.5)*.4,.26)
if K=='night':
    D=json.load(open('night.json'));SH=D['sh'];ns=lambda d:r.normal(size=int(d*sr));lp=lambda x,k:np.convolve(x,np.hanning(k+2)/np.hanning(k+2).sum(),'same')
    def drip(n):x=tt(.22);q=f(n);return S(np.cumsum(q*(.75+.5*np.clip(x/.05,0,1)))/sr)*np.exp(-x*20)*np.minimum(1,x*900)+.3*S(q*2.01*x)*np.exp(-x*34)
    def chop():x=tt(.12);return (ns(.12)-lp(ns(.12),8))*np.exp(-x*75)*.5+S(330*x)*np.exp(-x*48)*.7+S(190*x)*np.exp(-x*40)*.5
    def duck(n,d=.2):
        x=tt(d);q=f(n)*(1+.10*np.exp(-x*55)-.10*np.clip((x-d*.7)/(d*.3),0,1));p=np.cumsum(q)/sr;y=sum(S(k*p)*g for k,g in ((1,.7),(2,.8),(3,.55),(4,.3),(5,.16)));return (y*.45+.05*ns(d))*np.minimum(1,x*140)*np.minimum(1,(d-x)*45)+.45*mar(n,d)
    def wash(n):x=tt(.42);q=f(n+12);return (S(q*x)+.5*S(q*2*x)*np.exp(-x*6)+.35*S(q*.5*x))*np.exp(-x*6)*(1+.4*S(13*x))+.25*lp(ns(.42),14)*np.exp(-x*9)
    def snore(k,d):
        x=tt(d);e=np.sin(np.pi*np.clip(x/d,0,1))**.7
        if k==0:p=59*(1+.12*x/d);w=np.maximum(0,S(p*x))**3;return (w*S(118*x)+.8*lp(ns(d),9)*w*2.2)*e*.9
        return S(np.cumsum(1480-560*x/d)/sr)*e*.13+.5*lp(ns(d),4)*e*.25
    def ball(k):x=tt(.3);return S(np.cumsum(52+105*np.exp(-x*42))/sr)*np.exp(-x*12)+.35*lp(ns(.3),5)*np.exp(-x*60) if k==0 else (S(np.cumsum(90+120*np.exp(-x*50))/sr)*np.exp(-x*20)*.6+(ns(.3)-lp(ns(.3),5))*np.exp(-x*26)*.4)
    ev=D['ev'];sn=[e for e in ev if e[1]=='snore']
    for t,k,n in ev:
        late=t>D['on']['snore']
        if k=='drip':add(t,drip(n),-.45,.42 if t<D['on']['duck'] else .2)
        if k=='chop':add(t,chop(),.5,.42)
        if k=='duck':add(t,duck(n if n<84 else n-0,.19 if t<D['on']['all'] else .13),-.2,.3)
        if k=='wash':add(t,wash(n),.25,.5)
        if k=='snore':
            m=[e[0] for e in sn if e[0]>t];add(t,snore(n,(m[0] if m else D['end'])-t),-.35,.55)
        if k=='ball':add(t,ball(n),.15,.62)
    du=[e for e in ev if e[1]=='duck' and e[0]>=D['on']['ball']]
    for t,_,n in du:  # 끝으로 갈수록 온 건물이 함께: 뜯는 현 소리
        b=n-12 if t<D['on']['all'] else n-24;x=tt(.3);q=f(b);y0=sum(S(q*h*x)/h for h in range(1,9))*np.exp(-x*11)*np.minimum(1,x*500)
        v_=.2 if t<D['on']['all'] else .36;add(t,y0,.5,v_);add(t,y0,-.5,v_)
        if t>=D['on']['all']:add(t,sum(S(f(b-12)*h*x)/h for h in range(1,7))*np.exp(-x*9)*np.minimum(1,x*500),0,.2)
    for e in (59,62,66,71,47,35):x=tt(.5);add(D['end'],sum(S(f(e)*h*x)/h for h in range(1,8))*np.exp(-x*7)*np.minimum(1,x*400),(e%5-2)*.2,.26)
    add(D['end'],ball(0),0,.9);x=tt(1.5);h=ns(1.5);h=h-lp(h,7);add(SH,h*np.minimum(1,x*22)*np.exp(-np.clip(x-.7,0,9)*4),0,2.6)
V=int(2.2*sr);ir=r.normal(size=(V,2))*np.exp(-np.arange(V)/sr*3.4)[:,None];ir/=np.sqrt((ir**2).sum(0));Q=len(y)+V;m=y+bed;w=np.fft.irfft(np.fft.rfft(m,Q,axis=0)*np.fft.rfft(ir,Q,axis=0),Q,axis=0)[:len(y)]
m=(m+{'heart':.2,'race':.12,'glass':.32,'night':.14}[K]*w)[:N];e=int(.45*sr);m[-e:]*=np.linspace(1,0,e)[:,None];m=np.tanh(m*(1.3 if K!='night' else 1.0));m/=np.abs(m).max()/.88
with wave.open(f'work/{K}.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((m*32767).astype('<i2').tobytes())
