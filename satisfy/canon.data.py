"""캐논: 공 3개가 같은 가락을 한 바퀴씩 늦게 연주한다. 음마다 고리 위 자리가 있어서 공이 지나간 길이 별무늬가 된다."""
import json
Q=.68;s0=.7
T1=[(n,1) for n in (78,76,74,73,71,69,71,73)];T2=[(n,1) for n in (74,73,71,69,67,66,67,64)]
T3=[(n,.5) for n in (62,66,69,67,66,62,66,64,62,59,62,69,67,71,69,67)];T4=[(n,.5) for n in (66,62,64,73,74,78,81,69,71,67,69,66,62,74,74,73)]
r=[.25,.125,.125,.25,.125,.125]+[.125]*8
g=[(81,78,79,81,78,79,81,69,71,73,74,76,78,79),(78,74,76,78,66,67,69,71,69,67,69,66,67,69),(67,71,69,67,66,64,66,64,62,64,66,67,69,71),(67,71,69,71,73,74,69,71,73,74,76,78,79,81)]
T5=[(n,d) for G in g for n,d in zip(G,r)]
C=8*Q;song=[T1,T3,T5,T4,T1]
for s in song:assert abs(sum(d for _,d in s)-8)<1e-9;V=[]
for v in range(3):
    ev=[]
    for c in range(5-v):
        t=s0+(c+v)*C
        for n,d in song[c]:ev.append([round(t,4),n]);t+=d*Q
    ev.append([round(s0+5*C,4),74]);V.append(ev)
bass=[[round(s0+(c*8+i)*Q,4),n] for c in range(5) for i,n in enumerate((50,45,47,42,43,38,43,45))]+[[round(s0+5*C,4),38]]
end=round(s0+5*C,4);json.dump(dict(V=V,bass=bass,end=end,L=round(end+3.0,3),C=C,s0=s0),open('canon.json','w'));open('canon.js','w').write('const D='+open('canon.json').read()+';');print(end,[len(v) for v in V])
