import sys,subprocess,importlib.util,numpy as np
from tale import *
sp=importlib.util.spec_from_file_location('v','ep01.voice.py');V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
o,END=V.build();N=round(round(END,2)*30)*sr//30;mu=np.zeros((N+4*sr,2));fx=np.zeros_like(mu);F=lambda t,k,g,p=0,a=1:add(fx,t,fxs(k,a),g,p)
# 0 카운트다운
x=tt(4);add(mu,0,(S(55*x)+.5*S(82.4*x+.3*S(.4*x)))*np.minimum(1,x*2)*np.minimum(1,(4-x)*3),.09)
for i in range(4):F(i+.02,'tick',.3)
for i in range(10):F(.25+i*.31,'thunk',.16,(-1)**i*.5)
F(3.75,'rev',.3)
# 1 밤: 잔잔한 화음과 종소리
for i,(c,t) in enumerate([([45,52,57,60,64],6.2),([41,53,57,60,64],9.6),([48,55,60,64],13.1)]):add(mu,t,pad(c,4.2),.034)
for t,n in zip(np.arange(6.6,16.8,.62),[76,72,69,76,79,76,72,69,77,72,69,65,76,74,72,67,72]):add(mu,t,cel(n+12),.05,.4*np.sin(t*2))
F(6.9,'pop',.2);F(10.45,'pop',.22);F(10.95,'swish',.25);F(17.8,'bigkey',.6);F(18.95,'birth',.3)
# 2 장난스러운 피치카토
def groove(a,b,ch,bpm,g=1,sh=True):
    s=60/bpm/2;t=a;k=0
    while t<b-.05:
        c=ch[(k//8)%len(ch)]
        if k%4==0:add(mu,t,bass(c[0]-12),.13*g)
        if k%2==1:add(mu,t,piz(c[1+(k//2)%3]),.085*g,-.3)
        if k%8 in(0,3,6):add(mu,t,piz(c[1+(k*5)%3]+12),.075*g,.35)
        if sh:x=ns(.04);add(mu,t,(x-lp(x,4))*np.exp(-tt(.04)*90),.014*g*(1.6 if k%4==2 else 1),.2)
        t+=s;k+=1
C1=[[48,60,64,67],[45,60,64,69],[41,60,65,69],[43,59,62,67]]
groove(21.1,27.95,C1,104,.8,False);F(21.2,'pop',.16,-.3);F(21.55,'pop',.16,.3,1.2);F(22.3,'pop',.15,-.2);F(22.45,'pop',.15,.2);F(23.4,'swish',.2);F(23.55,'pop',.2)
for i in range(6):F(26.1+i*.165,'key',.28,.2*(-1)**i)
F(28.1,'rise',.24);F(30.85,'boing',.35);F(30.95,'pop',.3)
groove(32.3,35.1,C1[:2],104,.55,False);F(32.25,'pen',.3,.3);F(33.65,'ding',.12)
# 3 책 먹기: 신나게
groove(35.2,47.05,C1,132,1.1)
for i in range(17):F(35.5+i*.17+.5,'pop',.13,.5*np.sin(i*2.3),.6+.05*i)
F(38.2,'swish',.4);F(38.3,'thunk',.4);F(40.1,'ding',.16);F(41,'swish',.3);F(43.05,'swish',.3);F(44.5,'swish',.3)
for d in(.05,.4,.7,1.0,1.3,1.55):F(44.5+d,'pop',.24,np.sin(d*9)*.5,.8+d*.3)
# 4 비
F(47.2,'rain',.2)
for t,n in [(47.3,81),(47.9,84),(48.5,88),(49.1,86),(50.0,76),(50.9,72),(51.6,69)]:add(mu,t,cel(n,2.4),.07,.3*np.sin(t))
add(mu,47.2,pad([45,57,60,64],5.4),.035)
# 5 이름표와 앞의 여섯
add(mu,52.1,pad([40,52,55,59],6),.045);add(mu,57.7,pad([38,50,53,57],END-57.9),.05)
F(52.25,'swish',.3);F(54.9,'pop',.2);F(56.3,'stamp',.5)
for i in range(6):add(mu,59.45+i*.3,cel(74-i*2,1.8),.06,.7-.25*i)
for t,n in [(62.2,69),(62.75,72),(63.3,77),(64.0,76)]:add(mu,t,cel(n,2.6),.06)
F(64.55,'off',.2)
mix(mu,fx,[(a,x) for a,x,*_ in o],N,'work/ep01.wav')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/ep01.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
