"""python3 render.py ep.html out.mp4 | python3 render.py ep.html --stills 1,3.5,...   (페이지에 T[]와 draw(t) 필요)"""
import subprocess,os,sys
from concurrent.futures import ProcessPoolExecutor
import make
from playwright.sync_api import sync_playwright
def pg(p,h):
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':int(os.environ.get('VW',1080)),'height':int(os.environ.get('VH',1920))});g.on('pageerror',lambda e:print('ERR',e));g.goto((make.H/h).as_uri());g.evaluate("document.fonts.load('700 50px P','가')");g.reload();g.evaluate('document.fonts.ready');g.evaluate("typeof READY=='undefined'?0:READY");return b,g
def part(a):
    h,k,x,y=a
    with sync_playwright() as p:
        b,g=pg(p,h);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'work/tt{k}.mp4'],stdin=subprocess.PIPE)
        for n in range(x,y):g.evaluate('t=>draw(t)',n/30);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(f'work/tt{k}.mp4',f'work/p{k}.mp4');b.close()
if __name__=='__main__':
    os.makedirs('work',exist_ok=True);h=sys.argv[1]
    with sync_playwright() as p:
        b,g=pg(p,h);T=g.evaluate('T');SFX=g.evaluate("typeof SFX=='undefined'?null:SFX")
        if sys.argv[2]=='--stills':
            ts=[float(x) for x in sys.argv[3].split(',')]
            for i,t in enumerate(ts):g.evaluate('t=>draw(t)',t);g.screenshot(path=f'work/k{i}.jpg',type='jpeg',quality=90)
            subprocess.run(f'ffmpeg -y -loglevel error -start_number 0 -i work/k%d.jpg -vf scale=380:-1,tile=5x{-(-len(ts)//5)} -frames:v 1 work/sheet.jpg',shell=True,check=True);sys.exit()
        b.close()
    N=round(T[-1]*30);c=[0,N//2,N]
    with ProcessPoolExecutor(2) as x:list(x.map(part,[(h,0,c[0],c[1]),(h,1,c[1],c[2])]))
    if SFX:
        import sound;sound.mix(SFX,T,'work/m.wav',round((float(sys.argv[3])-1)*20) if len(sys.argv)>3 else 0)
    else:make.music({'scenes':[{'dur':b-a,'type':'x'} for a,b in zip(T,T[1:])]},'work/m.wav')
    open('work/l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n")
    r=sys.argv[3] if len(sys.argv)>3 and not SFX else '1.0';base=48000 if SFX else 44100
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','work/l.txt','-i','work/m.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'asetrate={base}*{r},aresample=48000,atempo={1/float(r):.5f},loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-t',str(N/30),'-movflags','+faststart',sys.argv[2]],check=True)
