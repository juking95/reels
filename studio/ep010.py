import sys,subprocess,json,numpy as np,dark
from whisper import place
s=open('ep010.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);E=float(s[s.rindex('=')+1:-1]);W=np.load('ep010.voice.npz')
v=[x[0] for x in TT];T=[0]+[round(a-.22,2) for a in v[1:]]+[E,round(E+2.7,2)];LU=T[14]-.42;a_=lambda n:W[n].astype(float)
S=[[.12+k*.085,'pin'] for k in range(13)]+[[1.32,'beep'],[1.4,'boom'],[1.45,'creak'],[2.05,'flick'],[T[1],'cut'],[v[1]+.75,'step'],[v[1]+1.1,'step'],[T[2],'cut'],[T[2]+.1,'low'],[T[3],'cut'],[T[4],'cut']]
S+=[[T[4]+.3+k*.182,'pin'] for k in range(12)]
S+=[[T[5],'cut'],[v[5]+1.15,'step'],[v[5]+1.33,'step'],[v[5]+1.7,'step'],[T[8],'cut'],[T[10],'cut'],[v[10]+.3,'step'],[v[10]+.62,'step'],[v[10]+1.2,'creak'],[v[10]+1.3,'low'],[v[11]+1.38,'boom'],[T[12],'low'],[T[13]+.02,'whoosh'],[LU-.02,'whoosh'],[LU+.05,'creak'],[LU+.26,'boom'],[LU+.3,'shatter']]
t=T[5]
while t<v[9]-.4:
    if not v[6]-.2<t<v[7]+1:S.append([t,'heart'])
    t+=.9
vo=[(x[0],a_(x[4]),{'H':.95,'C':.6}.get(x[3],1.0)) for x in TT if x[3]!='W']
dark.mix(S,T[-1],'work/m10.wav',vo,turn=T[5]-.2,hi0=v[10])
q=[(v[6]-.12,v[7]+1.02,.2),(v[12]-.25,v[12]+1.25,.13),(v[13]-.05,LU-.04,.15),(T[14]+.4,T[14]+3,.12)]
place('work/m10.wav',[(v[6],a_('count'),1.3,-.7),(v[7],a_('miss'),1.3,.6),(v[12],a_('fake'),1.4,.0),(v[13],a_('ask'),1.55,.3)],q)
if len(sys.argv)>2:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m10.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2.5,alimiter=limit=.8:level=0','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
