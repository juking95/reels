import sys,subprocess,importlib.util,dark,voice
from whisper import whisper,place
sp=importlib.util.spec_from_file_location('v9','ep009.voice.py');V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
import json
s=open('ep009.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);E=float(s[s.rindex('=')+1:-1])
# 음성은 만들 때마다 길이가 조금 달라서, 화면 시각(ep009.t.js)에 맞는 것을 골라 그 자리에 놓는다
best={}
for k in range(8):
    for (a,x,n,w,c),v in zip(V.build()[0],TT):
        d=abs(len(x)/48000-v[1])
        if n not in best or d<best[n][0]:best[n]=(d,x)
    if max(b[0] for b in best.values())<.09:break
print('가장 큰 길이 차이',round(max(b[0] for b in best.values()),2))
o=[(v[0],best[v[4]][1],v[4],v[3],v[2]) for v in TT];T=[0]+[round(x[0]-.22,2) for x in o[1:]]+[E,round(E+2.7,2)];v=[x[0] for x in o]
S=[[.1,'low'],[.25,'whoosh'],[1.0,'creak'],[2.0,'boom'],[T[1]+.1,'whoosh'],[T[2],'cut']]
S+=[[T[2]+.35+j*.16,'beep'] for j in range(3)]+[[T[2]+1.4+j*.16,'beep'] for j in range(3)]
S+=[[T[5],'cut'],[v[5]+1.0,'beep'],[v[5]+1.05,'low'],[T[8],'cut'],[T[8]+.1,'beep'],[T[8]+.15,'low'],[T[10]+1.05,'flick'],[T[10]+1.25,'flick'],[T[11],'beep'],[T[11]+.05,'low'],[T[11]+.45,'creak'],[T[11]+.85,'boom'],[T[13],'cut'],[T[13]+.1,'whoosh'],[v[14]+2.4,'flick'],[v[14]+2.6,'boom'],[T[15]+.1,'whoosh'],[T[15]+.2,'creak'],[T[16],'cut']]
S+=[[T[17]+.35+k*.95+j*.16,'beep'] for k in range(3) for j in range(3)]
S+=[[T[18]+.05,'creak'],[v[-1]+1.0,'boom'],[T[19],'low']]
t=T[8]
while t<T[18]:
    if not T[13]<t<T[15]:S.append([t,'heart'])
    t+=.95 if t<T[15] else .66
q=lambda x,sp:max((voice.say(x,2,speed=sp) for _ in range(3)),key=len)
A,B=whisper(q('무서워?',.85)),whisper(q('받지 마.',.72));Z=v[-1]
S=[x for x in S if not(x[1]=='heart' and x[0]>T[18]-.5)]
dark.mix(S,T[-1],'work/m9.wav',[(a,x,1.0) for a,x,*_ in o[:-1]],turn=T[5]-.3,hi0=T[14])
place('work/m9.wav',[(22.02,A,1.15,-.6),(T[18]-.62,B,.55,-.95),(Z+.03,B,1.35,.35),(T[19]+1.0,B,.75,-.8)],[(21.85,22.85,.22),(T[18]-.75,Z+1.0,.16),(T[19]+.7,T[19]+2.2,.3)])
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m9.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
