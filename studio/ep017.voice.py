"""대사 후보를 받아쓰기로 골라 ep017.voice.npz, ep017.t.js에 고정한다."""
import json,difflib,re,numpy as np,voice,sherpa_onnx
from whisper import whisper
from scipy.signal import resample_poly
exec(open('ep017.lines.py').read())
A='/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/';R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=A+'model.int8.onnx',tokens=A+'tokens.txt',language='ko',use_itn=False)
def hear(x):
    s=R.create_stream();s.accept_waveform(16000,np.pad(resample_poly(x/np.abs(x).max()*.7,1,3),8000).astype('float32'));R.decode_stream(s);return s.result.text
rs=lambda x,k:np.interp(np.arange(0,len(x),k),np.arange(len(x)),x)
def make(n,w,x):
    if w=='N':return voice.say(x,8,speed=.99)
    if w=='M':return voice.say(x,8,speed=1.0)
    if w=='D':return rs(voice.say(x,6,speed=.95),.97)
    if w=='V':return voice.say(x,3,speed=.95)
    if w=='X':return whisper(rs(voice.say(x,6,speed=.78),.98),voiced=.3)
cl=lambda s:re.sub(r'[^가-힣]','',s);V={};t=.15;o=[]
for n,w,c,x,g in L:
    if w=='_':o.append([round(t,2),g,c,w,n]);t+=g;continue
    best=None
    for i in range(12 if w=='X' else 6):
        a=make(n,w,x);h=hear(a);q=difflib.SequenceMatcher(None,cl(x),cl(h)).ratio()
        if not best or q>best[0]+1e-6:best=(q,a,h)
        if q==1:break
    q,a,h=best;V[n]=a.astype('float32');d=len(a)/48000;o.append([round(t,2),round(d,2),c,w,n]);print(round(t,2),round(d,2),n,round(q,2),h);t+=d+g
np.savez_compressed('ep017.voice.npz',**V);print('end',round(t,2));open('ep017.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps(o,ensure_ascii=False),t))
