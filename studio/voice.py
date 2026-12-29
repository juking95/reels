"""한국어 해설 음성(Supertonic 3, sherpa-onnx). 처음 한 번 setup()이 모델을 받는다. AI 음성임을 본문에 꼭 밝힌다."""
import os,subprocess,sys,pathlib,numpy as np
D=pathlib.Path('/tmp/tts/x/sherpa-onnx-supertonic-3-tts-int8-2026-05-11')
def setup():
    if not (D/'voice.bin').exists():
        D.parent.mkdir(parents=True,exist_ok=True);u=f'https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/{D.name}.tar.bz2'
        subprocess.run(f'curl -sfL {u} | tar xj -C {D.parent}',shell=True,check=True)
    try:import sherpa_onnx
    except ImportError:subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','sherpa-onnx'],check=True)
_t=None
def say(text,sid=0,speed=1.05,steps=16,lang='ko'):
    global _t
    import sherpa_onnx as s
    if _t is None:
        p=lambda n:str(D/n);m=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(p('duration_predictor.int8.onnx'),p('text_encoder.int8.onnx'),p('vector_estimator.int8.onnx'),p('vocoder.int8.onnx'),p('tts.json'),p('unicode_indexer.bin'),p('voice.bin')),num_threads=2,provider='cpu');_t=s.OfflineTts(s.OfflineTtsConfig(model=m))
    g=s.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':lang}
    a=_t.generate(text,g);x=np.array(a.samples,dtype=np.float64);i=np.where(np.abs(x)>.01)[0];x=x[max(0,i[0]-400):i[-1]+1500]
    n=int(len(x)*48000/a.sample_rate);return np.interp(np.arange(n)*a.sample_rate/48000,np.arange(len(x)),x) if a.sample_rate!=48000 else x
