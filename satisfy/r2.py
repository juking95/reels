"""python3 srender.py out.mp4 | --stills 1,2,3   (60fps)"""
import sys,os,subprocess,pathlib
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
F=60;PAGE,_,HASH=os.environ.get('PG','ball.html').partition('#');HASH=HASH and '#'+HASH;K=HASH[1:] or PAGE[:-5]
def pg(p):b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto(pathlib.Path(PAGE).resolve().as_uri()+HASH);g.evaluate('READY');return b,g
def part(a):
    k,x,y=a
    with sync_playwright() as p:
        b,g=pg(p);f=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -framerate {F} -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 work/{K}{k}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(x,y):g.evaluate('t=>draw(t)',n/F);f.stdin.write(g.screenshot(type='jpeg',quality=93))
        f.stdin.close();assert f.wait()==0;b.close()
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=pg(p);L=g.evaluate('LEN')
        if sys.argv[1]=='--stills':
            ts=[float(x) for x in sys.argv[2].split(',')]
            for i,t in enumerate(ts):g.evaluate('t=>draw(t)',t);g.screenshot(path=f'work/{K}_{i}.jpg',type='jpeg',quality=90)
            subprocess.run(f'ffmpeg -y -loglevel error -start_number 0 -i work/{K}_%d.jpg -vf scale=380:-1,tile=5x{-(-len(ts)//5)} -frames:v 1 work/{K}_sheet.jpg',shell=True,check=True);sys.exit()
        b.close()
    N=round(L*F)
    with ProcessPoolExecutor(2) as x:list(x.map(part,[(0,0,N//2),(1,N//2,N)]))
    subprocess.run([sys.executable]+([PAGE[:-5]+'.sound.py'] if HASH=='' else ['sound2.py',K,str(L)]),check=True);open('work/'+K+'.txt','w').write(f"file '{K}0.mp4'\nfile '{K}1.mp4'\n")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','work/'+K+'.txt','-i',f'work/{K}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[1]],check=True)
