import json,numpy as np,wave
D=json.load(open('out.json'));sr=48000;L=D['end']+2.6;N=int(L*sr);y=np.zeros((N+sr*5,2));r=np.random.default_rng(3);f=lambda n:440*2**((n-69)/12)
def piano(n,v=1.,d=3.2):
    t=np.arange(int(d*sr))/sr;q=f(n);x=np.zeros(len(t));B=.0004
    for k in range(1,11):
        w=q*k*np.sqrt(1+B*k*k)
        if w>15000:break
        a=(1/k**1.25)*(1 if k%7 else .3);x+=a*sum(np.sin(2*np.pi*w*(1+e)*t+k) for e in (-.0004,.0005))*np.exp(-t*(1.1+.55*k*(q/440)**.4))
    x+=.5*np.sin(2*np.pi*q*4*t)*np.exp(-t*9)  # 오르골처럼 맑은 첫소리
    h=r.normal(size=len(t))*np.exp(-t*160);x+=.25*np.convolve(h,np.ones(12)/12,'same')
    return x*np.minimum(1,t*700)*np.minimum(1,(d-t)*8)*v*.12
def add(t,x,pan=0,g=1):
    i=int(t*sr);a=(pan+1)*np.pi/4;x=x[:len(y)-i];y[i:i+len(x)]+=np.stack([x*np.cos(a),x*np.sin(a)],1)*g*1.3
S=D['song']['n'];T=[(e[0],e[3]) for e in D['E'] if e[1]=='h']+[(D['end'],0)]
for i,((t,a),n) in enumerate(zip(T,S)):
    add(t,piano(n,1),.55*np.cos(a));add(t,piano(n+12,.16,1.6),-.3*np.cos(a))
    if n==69 and i and S[i-1] in (72,71):add(t,piano(45,.75,4),-.15);add(t+.02,piano(52,.45,4),.1)
    if n==71 and i and S[i-1]==69:add(t,piano(40,.7,4),-.15);add(t+.02,piano(56,.35,4),.1)
    if n==72 and i and S[i-1]==71 and i+1<len(S) and S[i+1]==64:add(t,piano(45,.6,4))
X=[e[0] for e in D['E'] if e[1]=='x']
for k,t in enumerate(X):  # 고리가 깨지는 유리 소리
    for j in range(22):
        d=.5;u=np.arange(int(d*sr))/sr;q=2400+5200*r.random();add(t+r.random()**2*.35,np.sin(2*np.pi*q*u)*np.exp(-u*(14+16*r.random()))*.028,r.random()*1.6-.8)
    u=np.arange(int(.5*sr))/sr;add(t,np.sin(2*np.pi*np.cumsum(48+70*np.exp(-u*18))/sr)*np.exp(-u*7)*.4)
for j,n in enumerate([57,64,69,72,76,81]):add(D['end']+.03*j,piano(n,.75,3.5),(j-2.5)*.2)
K=int(2.4*sr);ir=r.normal(size=(K,2))*np.exp(-np.arange(K)/sr*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));Q=len(y)+K;w=np.fft.irfft(np.fft.rfft(y,Q,axis=0)*np.fft.rfft(ir,Q,axis=0),Q,axis=0)[:len(y)]
y=(y+.3*w)[:N];e=int(.5*sr);y[-e:]*=np.linspace(1,0,e)[:,None];y=np.tanh(y*1.4);y/=np.abs(y).max()/.9
with wave.open('work/m.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((y*32767).astype('<i2').tobytes())
