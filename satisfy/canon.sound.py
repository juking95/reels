"""캐논 소리. 엘리제 편과 같은 피아노"""
import json,numpy as np,wave
D=json.load(open('canon.json'));sr=48000;L=D['L'];N=int(L*sr);y=np.zeros((N+sr*5,2));r=np.random.default_rng(3);f=lambda n:440*2**((n-69)/12)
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
for v,ev in enumerate(D['V']):
    g=[1,.82,.74][v];pan=[-.05,-.6,.6][v]
    for i,(t,n) in enumerate(ev[:-1]):
        d=ev[i+1][0]-t;add(t,piano(n,.95 if d>.2 else .78,2.6 if d>.2 else 1.5),pan,g);add(t,piano(n+12,.13,1.2),-pan*.5,g)
for i,(t,n) in enumerate(D['bass'][:-1]):
    c=i//8;add(t,piano(n,.5+.06*c,3),0)
    if c>=1:add(t+.34,piano({50:57,45:52,47:54,42:49,43:50,38:45}[n]+(0),.3,2),.2)
    if c>=3:add(t,piano(n-12 if n>42 else n,.4,3),-.1)
for j,n in enumerate([38,45,50,57,62,66,69,74,78,81,86]):add(D['end']+.022*j,piano(n,.8,4.2),(j-5)*.13)
K=int(2.4*sr);ir=r.normal(size=(K,2))*np.exp(-np.arange(K)/sr*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));Q=len(y)+K;w=np.fft.irfft(np.fft.rfft(y,Q,axis=0)*np.fft.rfft(ir,Q,axis=0),Q,axis=0)[:len(y)]
y=(y+.3*w)[:N];e=int(.5*sr);y[-e:]*=np.linspace(1,0,e)[:,None];y=np.tanh(y*1.4);y/=np.abs(y).max()/.9
with wave.open('work/canon.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((y*32767).astype('<i2').tobytes())
