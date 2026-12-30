"""대사를 한 번 만들어 ep010.voice.npz에 고정하고, 그 길이로 화면 시각(ep010.t.js)을 정한다.
속삭임은 여러 번 만들어 work/t_*.wav로 두고, 받아쓰기로 또렷한 번호를 PICK에 적는다."""
import json,sys,wave,numpy as np,voice
from whisper import whisper
exec(open('ep010.lines.py').read())
PICK=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
def rs(x,k):n=len(x);return np.interp(np.arange(0,n,k),np.arange(n),x)
def make(n,w,x):
    if w=='N':return voice.say(x,8,speed=.98)
    if w=='H':a=rs(voice.say(x,4,speed=1.0),1.0/1.08*1.0);t=np.arange(len(a))/48000;return a*(1+.16*np.sin(2*np.pi*5.6*t))  # 나이 든 떨림
    if w=='C':return crow()
    return whisper(voice.say(x,2,speed={'count':.72,'miss':.85,'fake':.55,'ask':.8}[n]),voiced=.24)
def crow():  # 진짜 닭처럼 들리는 울음: 꼬(짧게) 끼(높게) 오(길게 떨어짐)
    from scipy.signal import iirpeak,lfilter
    out=[];r=np.random.default_rng(4)
    for d,f0,f1,A,gap,F in [(.16,520,640,.6,.05,(900,1500)),(.2,820,960,.85,.03,(1500,2700)),(1.0,1040,560,1,0,(1000,1900))]:
        n=int(d*48000);t=np.arange(n)/48000;p=t/d;f=f0+(f1-f0)*p**1.6;f=f*(1+.025*np.sin(2*np.pi*27*t)*(p>.3))+18*np.interp(np.arange(n),np.arange(0,n+600,600),r.normal(size=len(np.arange(0,n+600,600))));ph=2*np.pi*np.cumsum(f)/48000
        x=sum(np.sin(k*ph)/k**.8 for k in range(1,12))*(1+.45*np.sin(ph/2))+.25*r.normal(size=n)
        y=sum(lfilter(*iirpeak(q,4,48000),x)*g for q,g in zip(F,(1,.7)))+.12*x
        out+=[y/np.abs(y).max()*A*np.minimum(1,t*60)*np.minimum(1,(d-t)*(14 if d<.5 else 4)),np.zeros(int(gap*48000))]
    return np.concatenate(out)*.7
if __name__=='__main__':
    voice.setup();P='ep010.voice.npz'
    if not PICK:
        S={}
        for n,w,c,x,g in L:
            for i in range(5 if w in 'WC' else 1):
                a=make(n,w,x);S[f'{n}_{i}']=a
                if w in 'WCH':
                    with wave.open(f'work/t_{n}{i}.wav','wb') as o:o.setparams((1,2,48000,0,'NONE',''));o.writeframes((a/np.abs(a).max()*.7*32767).astype('<i2').tobytes())
        np.savez('work/takes10.npz',**S)
    else:
        S=np.load('work/takes10.npz');t=.35;o=[];V={}
        for n,w,c,x,g in L:
            a=S[f'{n}_{PICK.get(n,0)}'];V[n]=a.astype('float32');d=len(a)/48000;o.append([round(t,2),round(d,2),c,w,n]);print(round(t,2),round(d,2),n);t+=d+g
        np.savez_compressed(P,**V);print('end',round(t,2));open('ep010.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps(o,ensure_ascii=False),t))
