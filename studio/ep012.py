"""python3 ep012.py work/raw12.mp4 ../videos/horror-lostface.mp4"""
import sys,subprocess,json,wave,numpy as np,dark
from whisper import place
s=open('ep012.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);E=float(s[s.rindex('=')+1:-1]);W=np.load('ep012.voice.npz');a_=lambda n:W[n].astype(float)
v=[x[0] for x in TT];e=[x[0]+x[1] for x in TT];END=round(E+2.7,2);RV=e[1]-.25;TB=v[5]-.52;TF=v[7]-.62;CN=e[8]+.1
S=[[RV+.12,'boom'],[RV+.1,'low'],[v[2]-.25,'paper'],[v[3]-.3,'creak'],[TB,'whoosh'],[v[5]-.1,'creak'],[e[6]+.06,'step'],[TF,'whoosh'],[TF+.2,'boom'],[TF+.24,'shatter'],[TF+.3,'creak'],[v[8]-.2,'low'],[E,'boom'],[E+1.35,'pin']]
S+=[[TB-.3+k*.075,'step'] for k in range(5)]+[[CN+k,'beep'] for k in range(3)]
t=v[3]
while t<E:
    if not v[5]-.1<t<TF+.3:S.append([t,'heart'])
    t+=.95 if t<v[7] else .62
dark.mix(S,END,'work/m12.wav',[(x[0],a_(x[4]),{'V':1.0,'K':.95}.get(x[3],1.0)) for x in TT if x[3] not in 'WX'],turn=RV,hi0=v[3])
# 이 장소만의 소리: 벨 두 번, 형광등 웅웅거림, 멀리 떨어지는 물방울
f=wave.open('work/m12.wav');n=f.getnframes();y=np.frombuffer(f.readframes(n),'<i2').reshape(-1,2)/32768;f.close();y=y.copy();sr=48000;t=np.arange(n)/sr
def put(at,x,g,pan=0):
    i=int(at*sr);m=min(len(x),n-i);y[i:i+m]+=(x[:m]*g)[:,None]*np.array([1-pan*.5,1+pan*.5])
q=np.arange(int(1.6*sr))/sr;bell=sum(a*np.sin(2*np.pi*p*q)*np.exp(-q*d) for p,a,d in [(2093,1,3.2),(2105,.6,3),(5610,.45,6),(9020,.2,11)])*np.minimum(1,q*900)
put(.16,bell,.1,.4);put(.5,bell,.11,.4)
hum=(np.sin(2*np.pi*120*t)+.5*np.sin(2*np.pi*240*t)+.25*np.sin(2*np.pi*480*t))*(1+.3*np.sin(2*np.pi*.7*t));y+=(hum*.006*np.clip((E-t)*4,0,1))[:,None]
q=np.arange(int(.5*sr))/sr
for k,at in enumerate([1.9,4.9,8.3,9.9,12.9]):put(at,np.sin(2*np.pi*(900*q+500*q*q))*np.exp(-q*22),.05,(-1)**k*.9)
# 무서운 순간 바로 앞은 거의 끊는다
for b,c,k in [(RV-.35,RV+.08,.25),(TF-.4,TF,.12)]:y*=(1-(1-k)*np.clip((t-b)/.08,0,1)*np.clip((c-t)/.03,0,1))[:,None]
with wave.open('work/m12.wav','wb') as o:o.setparams((2,2,sr,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
place('work/m12.wav',[(v[5],a_('dont'),1.5,.0),(v[6],a_('liar'),1.45,-.3),(v[7],a_('face'),1.6,.3)],[(v[5]-.1,e[6]+.2,.15),(v[7]-.05,e[7]+.1,.2),(E+.3,END,.4)])
if len(sys.argv)>2:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m12.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2.5,alimiter=limit=.8:level=0','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
