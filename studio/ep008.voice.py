import json,numpy as np,voice
exec(open('ep008.lines.py').read())
def build():
    voice.setup();t=.45;o=[]
    for n,w,c,x,g in L:
        a=voice.say(x,{'N':8,'G':8,'R':0}[w],speed={'N':.9,'G':.86,'R':.86}[w])
        if w=='G':  # 같은 목소리를 낮고 겹치게
            m=len(a);k=np.interp(np.arange(0,m,.84),np.arange(m),a);b=np.zeros(max(len(k),m)+1500);b[:len(k)]+=k;b[900:900+m]+=.3*a;a=b
        if w=='R':m=np.arange(len(a))/48000;a=.75*a+.4*a*np.sin(2*np.pi*58*m)+.25*np.concatenate([np.zeros(720),a[:-720]])
        o.append((round(t,2),a,n,w,c));t+=len(a)/48000+g
    return o,t
if __name__=='__main__':
    o,t=build()
    for a,x,n,w,c in o:print('L',a,round(len(x)/48000,2),n)
    print('L end',round(t,2))
    open('ep008.t.js','w').write('const VOX=%s,VEND=%.2f;'%(json.dumps([[a,round(len(x)/48000,2),c,w,n] for a,x,n,w,c in o],ensure_ascii=False),t))
