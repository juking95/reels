"""python3 make.py ep.json out.mp4 [--stills]"""
import sys,json,subprocess,os,math,pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
H=pathlib.Path(__file__).resolve().parent;FPS=30
def shot(ep,i,mode):
    from playwright.sync_api import sync_playwright
    s=ep['scenes'][i]
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
        g.goto((H/'reel.html').as_uri());g.evaluate("document.fonts.load('700 50px P','가')")
        chk=g.evaluate('([e,i])=>setup(e,i)',[ep,i])
        if mode=='still':
            g.evaluate('t=>draw(t)',s['dur']-.05);g.screenshot(path=f'work/s{i}.jpg',type='jpeg',quality=90);b.close();return i,chk
        n=round(s['dur']*FPS);tmp=f'work/t{i}.mp4'
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
        for k in range(n):
            g.evaluate('t=>draw(t)',k/FPS);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(tmp,f'work/v{i}.mp4');b.close();return i,chk
def music(ep,path):
    sr=44100;T=sum(round(s['dur']*FPS)/FPS for s in ep['scenes']);N=int(T*sr);m=np.zeros(N+sr*2);r=np.random.default_rng(4)
    def add(t,x,g):
        a=int(t*sr)
        if a<N:m[a:a+len(x)]+=g*x[:len(m)-a]
    tt=lambda d:np.arange(int(d*sr))/sr
    k=tt(.28);kick=np.sin(2*np.pi*(48*k+9*(1-np.exp(-k*28))))*np.exp(-k*13)
    h=tt(.05);hat=np.diff(r.normal(size=len(h)+1))*np.exp(-h*90)
    c=tt(.16);clap=r.normal(size=len(c))*np.exp(-c*28)
    def pl(f,d=.5):
        x=tt(d);return (np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x))*np.exp(-x*7)*np.minimum(1,x*300)
    b=60/112;ch=[(57,[69,72,76,79]),(53,[69,72,77,81]),(48,[67,72,76,79]),(55,[67,71,74,79])];f=lambda n:440*2**((n-69)/12)
    n=0
    while n*b/2<T-.6:
        t=n*b/2;ro,no=ch[(n//8)%4]
        if n%2==0:add(t,kick,.55)
        else:add(t,hat,.05)
        if n%4==2:add(t,clap,.09)
        if n%8 in(0,3,6):add(t,pl(f(ro-12),.6),.26)
        add(t,pl(f(no[[0,2,1,3,2,1,3,2][n%8]])),.10);n+=1
    t=0
    for s in ep['scenes']:
        if t:
            x=tt(.35);w=np.convolve(r.normal(size=len(x)),np.ones(12)/12,'same')*np.sin(np.pi*x/.35)**2;add(t-.12,w,.35)
        if s['type']=='hook':add(t+2.1,kick,.8)
        t+=round(s['dur']*FPS)/FPS
    m=m[:N];e=int(.9*sr);m[-e:]*=np.linspace(1,0,e);m=np.tanh(m*1.1);m/=abs(m).max()/.8
    import wave
    with wave.open(path,'wb') as w:w.setparams((1,2,sr,0,'NONE',''));w.writeframes((m*32767).astype('<i2').tobytes())
if __name__=='__main__':
    ep=json.load(open(sys.argv[1]));out=sys.argv[2];still='--stills' in sys.argv;os.makedirs('work',exist_ok=True);L=len(ep['scenes'])
    with ProcessPoolExecutor(2) as x:res=list(x.map(shot,[ep]*L,range(L),['still' if still else 'v']*L))
    for r in res:print(r)
    if not all(r[1]['ok'] for r in res):sys.exit('글자가 화면을 넘칩니다. 문장을 줄이세요.')
    if still:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i','work/s%d.jpg','-vf','scale=432:-1,tile=4x2','-frames:v','1','work/sheet.jpg'],check=True)
    else:
        music(ep,'work/m.wav');open('work/l.txt','w').write(''.join(f"file 'v{i}.mp4'\n" for i in range(L)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','work/l.txt','-i','work/m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
