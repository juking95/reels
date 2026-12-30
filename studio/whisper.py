"""목소리를 속삭임으로 바꾼다. whisper(x): 48kHz 음성에서 입 모양(울림)만 남기고 성대 떨림을 숨소리로 바꾼다."""
import numpy as np
from scipy.signal import lfilter,butter,sosfilt,resample_poly
from scipy.linalg import solve_toeplitz
def whisper(x,seed=3,breath=.35,voiced=.17):
    a=resample_poly(x,1,2);r=np.random.default_rng(seed);W=720;H=180;w=np.hanning(W);n=len(a);a=np.pad(a,(W,W));p=lfilter([1,-.95],1,a);y=np.zeros(len(a));g=np.zeros(len(a))
    for i in range(0,len(a)-W,H):
        f=p[i:i+W]*w;e=np.sqrt((f**2).mean())
        if e<1e-4:continue
        c=np.correlate(f,f,'full')[W-1:W+26];c[0]*=1.0005;k=solve_toeplitz(c[:-1],c[1:]);q=lfilter([1],np.r_[1,-k],r.normal(size=W+200))[200:];q*=w;y[i:i+W]+=q*(e**.8)/max(1e-9,np.sqrt((q**2).mean()))
    y=sosfilt(butter(2,350,'hp',fs=24000,output='sos'),y[W:W+n]);y=y+breath*sosfilt(butter(2,3000,'hp',fs=24000,output='sos'),y);y=resample_poly(y,2,1);n=min(len(x),len(y));x,y=x[:n],y[:n];y=y/np.sqrt(np.mean(y**2))+voiced*x/np.sqrt(np.mean(x**2));return y/np.abs(y).max()*.7  # 원래 목소리를 조금 섞어야 말이 또렷하다
def place(wav,items,quiet=()):
    """완성된 스테레오 소리에 속삭임을 얹는다. items=[(초, 소리, 크기, 좌우 -1~1)]. quiet=[(시작, 끝, 남길 크기)] 동안 음악과 효과음을 줄인다"""
    import wave
    f=wave.open(wav);n=f.getnframes();y=np.frombuffer(f.readframes(n),'<i2').reshape(-1,2)/32768;f.close();y=y.copy();t=np.arange(n)/48000
    for b,e,k in quiet:y*=(1-(1-k)*np.clip((t-b)/.12,0,1)*np.clip((e-t)/.25,0,1))[:,None]
    for t,x,g,pan in items:
        e=np.sqrt(np.convolve(x**2,np.ones(2400)/2400,'same'));x=x/np.percentile(e,80)*.11*g  # 말소리 구간의 크기를 맞춘다
        for ch in (0,1):
            q=(pan if ch else -pan);d=int(48000*(.0006*max(0,-q)));s=int(t*48000)+d;m=min(len(x),n-s);y[s:s+m,ch]+=x[:m]*(1+.75*q)/1.2
    y=np.tanh(y*1.05)/1.05;y*=min(1,.9/np.abs(y).max())
    with wave.open(wav,'wb') as o:o.setparams((2,2,48000,0,'NONE',''));o.writeframes((y*32767).astype('<i2').tobytes())
