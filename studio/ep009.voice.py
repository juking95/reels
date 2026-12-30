import json,numpy as np,voice
exec(open('ep009.lines.py').read())
def phone(a):  # 전화기 소리: 가운데 음역만 남긴다
    n=len(a);F=np.fft.rfft(a);f=np.fft.rfftfreq(n,1/48000);return np.fft.irfft(F*np.clip((f-250)/150,0,1)*np.clip((4200-f)/900,0,1),n)
def low(a,g):  # 낮은 소리를 겹친다. g는 겹치는 양(처음, 끝)
    n=len(a);k=np.interp(np.arange(0,n,.78),np.arange(n),a);m=max(n,len(k));k=np.pad(k,(0,m-len(k)));return np.pad(a,(0,m-n))+k*np.clip(np.linspace(*g,m),0,1)
def build():
    voice.setup();t=.4;o=[]
    for n,w,c,x,g in L:
        a=voice.say(x,{'N':8,'K':8,'M':2,'X':2}[w],speed={'N':.97,'K':1.0,'M':1.0,'X':.85}[w])
        if w=='M':a=phone(a)
        if n=='m4':a=low(a,(-.8,1.1))
        if w=='X':a=low(a*.5,(1.2,1.2))
        o.append((round(t,2),a,n,w,c));t+=len(a)/48000+g
    return o,t
if __name__=='__main__':
    o,t=build()
    for a,x,n,w,c in o:print(a,round(len(x)/48000,2),n)
    print('end',round(t,2))
    open('ep009.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps([[a,round(len(x)/48000,2),c,w,n] for a,x,n,w,c in o],ensure_ascii=False),t))
