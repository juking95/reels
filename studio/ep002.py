import subprocess,os,sys,json
from concurrent.futures import ProcessPoolExecutor
import make,numpy as np
from playwright.sync_api import sync_playwright
D=26.4;N=round(D*30);cut=[0,N//2,N]
def pg(p):
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.goto((make.H/'ep002.html').as_uri());g.evaluate("Promise.all([document.fonts.load('700 50px P','가'),document.fonts.load(\"700 50px 'Noto Serif CJK KR'\",'가')])");g.reload();g.evaluate('document.fonts.ready');return b,g
def part(k):
    with sync_playwright() as p:
        b,g=pg(p);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'work/tt{k}.mp4'],stdin=subprocess.PIPE)
        for n in range(cut[k],cut[k+1]):g.evaluate('t=>draw(t)',n/30);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(f'work/tt{k}.mp4',f'work/p{k}.mp4');b.close()
if __name__=='__main__':
    if sys.argv[1]=='still':
        with sync_playwright() as p:
            b,g=pg(p)
            for i,t in enumerate([0,1.8,3.6,5.4,8.2,10.6,17.6,21.5,23.4,26]):g.evaluate('t=>draw(t)',t);g.screenshot(path=f'work/k{i}.jpg',type='jpeg',quality=90)
        subprocess.run('ffmpeg -y -loglevel error -i work/k%d.jpg -vf scale=380:-1,tile=5x2 -frames:v 1 work/sheet2.jpg',shell=True,check=True)
    else:
        with ProcessPoolExecutor(2) as x:list(x.map(part,[0,1]))
        make.music({'scenes':[{'dur':d,'type':'x'} for d in (2.7,3.9,4.6,7,4.4,3.8)]},'work/m2.wav')
        open('work/l2.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n")
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','work/l2.txt','-i','work/m2.wav','-map','0:v','-map','1:a','-c:v','copy','-af','asetrate=44100*1.06,aresample=48000,atempo=0.9434,loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-t',str(D),'-movflags','+faststart',sys.argv[1]],check=True)
