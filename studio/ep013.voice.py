"""대사를 만들고 받아쓰기로 또렷한 것을 골라 ep013.voice.npz, ep013.t.js에 고정한다."""
import json,difflib,re,wave,os,numpy as np,voice,sherpa_onnx
from whisper import whisper
from scipy.signal import butter,sosfilt,resample_poly
exec(open('ep013.lines.py').read())
A='/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/';R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=A+'model.int8.onnx',tokens=A+'tokens.txt',language='ko',use_itn=False)
def hear(x):
    s=R.create_stream();s.accept_waveform(16000,np.pad(resample_poly(x/np.abs(x).max()*.7,1,3),8000).astype('float32'));R.decode_stream(s);return s.result.text
rs=lambda x,k:np.interp(np.arange(0,len(x),k),np.arange(len(x)),x)
bp=lambda x,a,b:sosfilt(butter(3,[a,b],'bp',fs=48000,output='sos'),x)
sr=48000;r=np.random.default_rng(4)
def laugh(src):  # ㅎㅎㅎ: 목소리의 '하' 소리를 짧게 끊어 웃음으로
    n=int(.17*sr);e=np.sqrt(np.convolve(src**2,np.ones(2400)/2400,'same'));c=int(np.argmax(e[len(e)//2:])+len(e)//2);c=min(c,len(src)-n-1);seg=src[c-n//3:c-n//3+n].copy();w=np.sin(np.pi*np.linspace(0,1,len(seg)))**.7;o=[]
    for k,(p,g) in enumerate([(.93,.55),(.99,.6),(1.04,.48),(1.1,.34)]):
        q=rs(seg*w,p);h=sosfilt(butter(2,[700,5000],'bp',fs=sr,output='sos'),r.normal(size=len(q)))*np.exp(-np.arange(len(q))/sr*16);h/=np.abs(h).max();m=q/np.abs(q).max()*.75*np.minimum(1,np.arange(len(q))/sr*18)+h*.4;o+= [m*g,np.zeros(int(.06*sr))]
    return np.concatenate(o)
def make(w,x,i,n):
    if w=='N':return voice.say(x,8,speed=.97)
    if w=='K':return voice.say(x,5,speed=.95)
    if w=='C':return voice.say(x,5,speed=1.05)
    if w=='M':return rs(voice.say(x,1,speed=1.0),.97)
    if w=='G':a=rs(voice.say(['엄마아아.','어엄마아.','엄마아~.','엄, 마아아.'][i%4],2,speed=.62),1.0);a=a/np.abs(a).max()*.8;return a
    if w=='B':
        if n=='b3':return bp(voice.say(x,5,speed=.9),90,650)
        return whisper(rs(voice.say(x,5,speed=.55),1.04),breath=.5,voiced=.12 if n=='b2' else .3)
cl=lambda s:re.sub(r'[^가-힣]','',s);V={};t=.2;o=[]
for n,w,c,x,g in L:
    if w=='_':o.append([round(t,2),g,c,w,n]);t+=g;continue
    best=None
    for i in range(4 if w in 'NKC' else 8 if w=='G' else 2):
        a=make(w,x,i,n);h=hear(a);q=difflib.SequenceMatcher(None,cl(x),cl(h)).ratio()
        if not best or q>best[0]+1e-6:best=(q,a,h)
        if q==1 and w!='G':break
    q,a,h=best
    if w=='G':
        lg=laugh(a);V[n+'_plain']=a.astype('float32');a=np.concatenate([a,np.zeros(int(.05*sr)),lg])
    V[n]=a.astype('float32');d=len(a)/sr;o.append([round(t,2),round(d,2),c,w,n]);print(round(t,2),round(d,2),n,round(q,2),h);t+=d+g
np.savez_compressed('ep013.voice.npz',**V);print('end',round(t,2));open('ep013.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps(o,ensure_ascii=False),t))
