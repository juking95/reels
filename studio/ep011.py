import sys,subprocess,json,numpy as np,dark
from whisper import place
s=open('ep011.t.js').read();TT=json.loads(s[s.index('['):s.rindex(',VEND')]);E=float(s[s.rindex('=')+1:-1]);W=np.load('ep011.voice.npz')
v=[x[0] for x in TT];T=[0]+[round(a-.22,2) for a in v[1:]]+[E,round(E+2.7,2)];LU=T[13]-.72;a_=lambda n:W[n].astype(float)
S=[[.05,'slide'],[.12,'chime'],[.3,'low'],[.5,'step'],[.95,'step'],[1.4,'step'],[1.85,'step'],[1.55,'boom'],[T[1],'cut'],[T[1]+.1,'hum'],[T[2],'slide'],[T[2]+.05,'chime'],[T[2]+.62,'ding'],[T[3],'cut'],[T[3]+.1,'low'],[T[3]+.3,'step'],[T[3]+.8,'step'],[T[4],'cut'],[v[4]+.95,'boom'],[T[5],'cut'],[v[5]+.3,'beep'],[v[5]+.85,'beep'],[T[6],'cut'],[T[6]+.3,'slide'],[T[6]+2.2,'slide'],[T[7],'slide'],[T[7]+.05,'chime'],[T[8],'cut'],[T[9],'cut'],[T[10],'low'],[T[11],'cut'],[v[11]+.99,'boom'],[v[11]+1.0,'hum'],[T[12]+.02,'low'],[v[12]+1.0,'creak'],[LU-.02,'whoosh'],[LU,'boom'],[LU+.05,'creak'],[LU+.3,'shatter'],[T[13]-.15,'flick'],[v[13]+.75,'beep'],[v[13]+.78,'boom']]
S+=[[T[6]+.2+k*.35,'step'] for k in range(5)]+[[T[7]+.3+k*.35,'step'] for k in range(4)]
S+=[[T[3]+.5+k*.31,'drop'] for k in range(4)]+[[T[12]+.1+k*.23,'drop'] for k in range(6)]+[[T[6]+.4+k*.43,'drop'] for k in range(4)]
for a,b,g in [(T[4],T[6],.85),(v[10]+.6,T[12],.72),(T[12]+.3,LU-.3,.6)]:
    t=a
    while t<b:S.append([t,'heart']);t+=g
vo=[(x[0],a_(x[4]),1.0) for x in TT if x[3]!='W']
dark.mix(S,T[-1],'work/m11.wav',vo,turn=T[3],hi0=v[10])
q=[(v[4]-.12,v[4]+1.25,.2),(v[12]-.1,v[12]+1.1,.17),(v[13]-.1,v[13]+1.7,.22)]
place('work/m11.wav',[(v[4],a_('bag'),1.4,-.5),(v[12],a_('count'),1.5,.6),(v[13],a_('none'),1.5,-.2)],q)
if len(sys.argv)>2:subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-i','work/m11.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2.5,alimiter=limit=.8:level=0','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],check=True)
