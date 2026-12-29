"""python3 narrate.py 원본.mp4 ep.html 대본.json 결과.mp4 [해설목소리번호]  대본=[[시작,끝,누구(N/R),글],...]"""
import sys,json,subprocess,re,numpy as np,voice,sound
from playwright.sync_api import sync_playwright
import render
src,html,scr,out=sys.argv[1:5];sid=int(sys.argv[5]) if len(sys.argv)>5 else 1
voice.setup()
with sync_playwright() as p:b,g=render.pg(p,html);T=g.evaluate('T');SFX=g.evaluate('SFX');b.close()
vo=[]
for a,z,w,t in json.load(open(scr)):
    r=w=='R';sp=1.05
    while True:
        x=voice.say(t,0 if r else sid,speed=sp*(.86 if r else 1))
        if r:n=int(len(x)/1.22);x=np.interp(np.arange(n)*1.22,np.arange(len(x)),x);x=.8*x+.3*np.concatenate([np.zeros(300),x[:-300]])
        if len(x)/48000<=z-a or sp>1.45:break
        sp+=.08
    print(w,t,round(len(x)/48000,2),'/',round(z-a,2),'속도',round(sp,2));assert len(x)/48000<=z-a+.1,'대사가 너무 깁니다'
    vo.append((a,x,1.0 if not r else .9))
sound.mix([e for e in SFX if e[1] not in('talk','hey')],T,'work/vo.wav',0,vo=vo)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-i','work/vo.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
