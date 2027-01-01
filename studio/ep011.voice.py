"""대사를 한 번 만들어 ep011.voice.npz에 고정하고, 그 길이로 화면 시각(ep011.t.js)을 정한다.
속삭임은 여러 번 만들어 work/t_*.wav로 두고, 받아쓰기로 또렷한 번호를 PICK에 적는다."""
import json,sys,wave,numpy as np,voice
from whisper import whisper
exec(open('ep011.lines.py').read())
KID,PAL=8,5  # 주인공, 민수
PICK=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
def rs(x,k):n=len(x);return np.interp(np.arange(0,n,k),np.arange(n),x)
def make(n,w,x):
    if w=='N':return voice.say(x,8,speed=.98)
    if w=='K':return voice.say(x,KID,speed=1.05)
    if w=='F':return voice.say(x,PAL,speed={'sym':1.0,'ask':.9}[n])
    return whisper(voice.say(x,2,speed={'bag':.72,'count':.72,'none':.72}[n]),voiced=.24)
if __name__=='__main__':
    voice.setup();P='ep011.voice.npz'
    if not PICK:
        S={}
        for n,w,c,x,g in L:
            for i in range(6 if w in 'W' else 1):
                a=make(n,w,x);S[f'{n}_{i}']=a
                if w in 'WKFN':
                    with wave.open(f'work/t_{n}{i}.wav','wb') as o:o.setparams((1,2,48000,0,'NONE',''));o.writeframes((a/np.abs(a).max()*.7*32767).astype('<i2').tobytes())
        np.savez('work/takes11.npz',**S)
    else:
        S=np.load('work/takes11.npz');t=.35;o=[];V={}
        for n,w,c,x,g in L:
            a=S[f'{n}_{PICK.get(n,0)}'];V[n]=a.astype('float32');d=len(a)/48000;o.append([round(t,2),round(d,2),c,w,n]);print(round(t,2),round(d,2),n);t+=d+g
        np.savez_compressed(P,**V);print('end',round(t,2));open('ep011.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps(o,ensure_ascii=False),t))
