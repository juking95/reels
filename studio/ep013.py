"""python3 ep013.py work/raw13.mp4 ../videos/horror-lostface2.mp4"""
import sys,subprocess,json,wave,numpy as np,dark
from whisper import place
s=open('ep013.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);E=float(s[s.rindex('=')+1:-1]);W=np.load('ep013.voice.npz');a_=lambda n:W[n].astype(float)
V={x[4]:x[0] for x in TT};F={x[4]:x[0]+x[1] for x in TT};END=round(E+3.2,2)
RV=F['ask']+.08;TB=V['empty']-.55;OP=V['empty']+.45;FD=V['found']-.35;TF=V['mine']-.55;GV=V['gave']-.3;NX=V['next']-.32;CN=V['pick']+.75
S=[[RV+.1,'boom'],[RV+.08,'low'],[V['rule']-.25,'paper'],[V['book']-.3,'paper'],[V['book']+1.15,'cut'],[TB,'whoosh'],[OP,'creak'],[V['mirror']-.3,'low'],[FD,'creak'],[TF,'whoosh'],[TF+.2,'boom'],[TF+.24,'shatter'],[V['pick']-.15,'low'],[GV,'whoosh'],[GV+1.0,'boom'],[GV+1.35,'creak'],[NX-.45,'low'],[V['last']+.3,'low'],[F['last']+.3,'whoosh'],[E,'boom']]
S+=[[TB-.28+k*.075,'step'] for k in range(4)]+[[CN+k*.9,'beep'] for k in range(3)]
t=V['mole']
while t<NX-.5:
    if not FD-.3<t<TF+.3 and not TB<t<OP:S.append([t,'heart'])
    t+=.95 if t<TF else .62
dark.mix(S,END,'work/m13.wav',[(x[0],a_(x[4]),{'V':1.0,'K':.95}.get(x[3],1.0)) for x in TT if x[3] not in 'XY'],turn=RV,hi0=V['mole'])
# 이 장소만의 소리: 벨 두 번, 형광등 웅웅거림, 멀리 떨어지는 물방울
f=wave.open('work/m13.wav');n=f.getnframes();y=np.frombuffer(f.readframes(n),'<i2').reshape(-1,2)/32768;f.close();y=y.copy();sr=48000;t=np.arange(n)/sr
def put(at,x,g,pan=0):
    i=int(at*sr);m=min(len(x),n-i);y[i:i+m]+=(x[:m]*g)[:,None]*np.array([1-pan*.5,1+pan*.5])
q=np.arange(int(1.6*sr))/sr;bell=sum(a*np.sin(2*np.pi*p*q)*np.exp(-q*d) for p,a,d in [(2093,1,3.2),(2105,.6,3),(5610,.45,6),(9020,.2,11)])*np.minimum(1,q*900)
[put(at,bell,.11,.4) for at in (.16,.5,NX+.66,NX+1.0)]
hum=(np.sin(2*np.pi*120*t)+.5*np.sin(2*np.pi*240*t)+.25*np.sin(2*np.pi*480*t))*(1+.3*np.sin(2*np.pi*.7*t));y+=(hum*.006*np.clip((E-t)*4,0,1))[:,None]
q=np.arange(int(.5*sr))/sr
for k,at in enumerate([2.3,6.3,10.5,31.8]):put(at,np.sin(2*np.pi*(900*q+500*q*q))*np.exp(-q*22),.05,(-1)**k*.9)
# 무서운 순간 바로 앞은 거의 끊는다
for b,c,k in [(RV-.1,RV+.06,.2),(FD-.4,FD,.2),(TF-.35,TF,.1),(NX-.3,NX+.3,.25)]:y*=(1-(1-k)*np.clip((t-b)/.08,0,1)*np.clip((c-t)/.03,0,1))[:,None]
with wave.open('work/m13.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
place('work/m13.wav',[(V['found'],a_('found'),2.4,-.6),(V['mine'],a_('mine'),1.55,.3),(V['last'],a_('last'),1.6,0)],[(FD,F['found']+.25,.15),(V['mine']-.05,F['mine']+.1,.22),(V['last']-.05,F['last']+.1,.18)])
if len(sys.argv)>2:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m13.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2.5,alimiter=limit=.8:level=0','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
