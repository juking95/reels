"""긴 편 렌더. python3 rend.py epNNN.html 24 [조각 수]  → work/<ep>_part*.mp4, 끝난 조각은 건너뛴다. 마지막에 work/<ep>_raw.mp4"""
import sys,os,subprocess,pathlib
from concurrent.futures import ProcessPoolExecutor
from render import pg
from playwright.sync_api import sync_playwright
def one(a):
    h,k,x,y,fps=a;o=f'work/{h[:-5]}_part{k:02d}.mp4'
    if os.path.exists(o):return
    with sync_playwright() as p:
        b,g=pg(p,h);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(x,y):g.evaluate('t=>draw(t)',n/fps);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o);b.close();print('done',k,flush=True)
if __name__=='__main__':
    h=sys.argv[1];fps=int(sys.argv[2]);K=int(sys.argv[3]) if len(sys.argv)>3 else 12
    with sync_playwright() as p:b,g=pg(p,h);N=round(g.evaluate('T[T.length-1]')*fps);b.close()
    c=[N*i//K for i in range(K+1)]
    with ProcessPoolExecutor(2) as x:list(x.map(one,[(h,i,c[i],c[i+1],fps) for i in range(K)]))
    e=h[:-5];open(f'work/{e}.txt','w').write(''.join(f"file '{e}_part{i:02d}.mp4'\n" for i in range(K)));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'work/{e}.txt','-c','copy',f'work/{e}_raw.mp4'],check=True);print('RAW',N)
