"""대사 후보를 만들어 받아쓰기(SenseVoice)로 또렷한 것을 고르고 ep013.voice.npz와 ep013.t.js에 고정한다."""
import json,difflib,re,wave,os,numpy as np,voice,sherpa_onnx
from whisper import whisper
exec(open('ep013.lines.py').read())
A='/tmp/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
R=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=A+'model.int8.onnx',tokens=A+'tokens.txt',language='ko',use_itn=False)
def hear(x):
    from scipy.signal import resample_poly
    s=R.create_stream();s.accept_waveform(16000,np.pad(resample_poly(x/np.abs(x).max()*.7,1,3),8000).astype('float32'));R.decode_stream(s);return s.result.text
def rs(x,k):n=len(x);return np.interp(np.arange(0,n,k),np.arange(n),x)
def make(n,w,x):
    if w=='N':return voice.say(x,8,speed=.98)
    if w=='K':return voice.say(x,5,speed=1.0)
    if w=='V':return rs(voice.say(x,2,speed=.95),.97)
    if w=='W':return whisper(voice.say(x,0,speed=.82),voiced=.26)
    if w=='X':return whisper(voice.say(x,2,speed=.76),voiced=.3)
    if w=='Y':return whisper(voice.say(x,5,speed=.84),voiced=.3)
cl=lambda s:re.sub(r'[^가-힣]','',s)
voice.setup();os.makedirs('work',exist_ok=True);V={};t=.3;o=[]
for n,w,c,x,g in L:
    best=None
    for i in range(10 if w in 'XY' else 5):
        a=make(n,w,x);h=hear(a);q=difflib.SequenceMatcher(None,cl(x),cl(h)).ratio()
        if not best or q>best[0]+1e-6:best=(q,a,h)
        if q==1:break
    q,a,h=best;V[n]=a.astype('float32');d=len(a)/48000;o.append([round(t,2),round(d,2),c,w,n]);print(round(t,2),round(d,2),n,round(q,2),h);t+=d+g
    with wave.open(f'work/v13_{n}.wav','wb') as f:f.setparams((1,2,48000,0,'NONE',''));f.writeframes((a/np.abs(a).max()*.7*32767).astype('<i2').tobytes())
np.savez_compressed('ep013.voice.npz',**V);print('end',round(t,2));open('ep013.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps(o,ensure_ascii=False),t))
