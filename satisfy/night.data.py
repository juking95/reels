"""잠 못 드는 아파트: 시간표를 만들어 night.js / night.json 으로 저장"""
import json
E8=[.245,.235,.22,.205,.19,.172,.152,.138];t=.35;I=[]  # 구간마다 8분음표가 짧아진다(점점 빨라짐)
for s,d in enumerate(E8):
    for k in range(16):I.append(round(t,4));t+=d+(E8[min(7,s+1)]-d)*k/16*.5
end=round(t,4)
A=[59,61,62,64,66,62,66,None,65,61,65,None,64,60,64,None];B=[59,61,62,64,66,62,66,71,69,66,62,66,69,None,None,None]
ev=[]
for s in range(8):
    for k in range(16):
        x=I[s*16+k]
        if k%2==0:ev.append([x,'drip',83 if k%4==0 else 78])
        if s>=1 and (k%2==1 or (s>=5 and k%4==2)):ev.append([x,'chop',k])
        if s>=2:
            n=(A if s%2==0 else B)[k]
            if n:ev.append([x,'duck',n+12+(12 if s>=6 else 0)])
        if s>=3 and k%4==0:ev.append([x,'wash',[35,42][k//4%2]])
        if s>=4 and k%8==0:ev.append([x,'snore',k//8%2])
        if s>=5 and k%4 in (0,2):ev.append([x,'ball',k%4])
        if s>=6:ev.append([x,'all',k])
for j in range(3):ev.append([round(end+.0+j*.0,3),'stab',59]) if j==0 else None
ST=[I[s*16] for s in range(8)]
SH=round(end+.42,3);L=round(SH+4.1,3)
ev.append([round(SH+2.75,3),'drip',83])
d=dict(ev=[e for e in ev if e],sec=ST,end=end,sh=SH,L=L,on=dict(drip=0,chop=ST[1],duck=ST[2],wash=ST[3],snore=ST[4],ball=ST[5],all=ST[6]))
open('night.js','w').write('const D='+json.dumps(d)+';');json.dump(d,open('night.json','w'));print(ST,end,L)
