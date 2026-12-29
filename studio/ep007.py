import numpy as np,re,json,subprocess,sys,voice,dark
exec(open('ep007.lines.py').read());h=open('ep007.html').read();T=json.loads(re.search(r'const T=(\[.*?\])',h).group(1));at=[.3,4.15,7.35,10.45,13.2,17.15,19.65,21.4,24.4,28,31.4,34]
js=re.search(r"const SFX=(\[.*?\]);for",h).group(1).replace("'",'"');js=re.sub(r'\[\.',r'[0.',js);S=json.loads(js);S+=[[10.3+i*.2,'pin'] for i in range(11)]
t=24
while t<36.8:S.append([t,'heart']);t+=1.05 if t<31 else .72
voice.setup();vo=[]
for (i,w,c,tx,g),a in zip(L,at):
    x=voice.say(tx,7 if w=='N' else 0,speed=.98 if w=='N' else .86)
    if w=='C':n=np.arange(len(x))/48000;x=.75*x+.4*x*np.sin(2*np.pi*58*n)+.25*np.concatenate([np.zeros(720),x[:-720]])
    vo.append((a,x,1.0))
dark.mix(S,T[-1],'work/m7.wav',vo)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m7.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
