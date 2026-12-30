"""공이 튈 때마다 곡의 다음 음이 난다. 마지막 고리를 깨는 순간 곡이 끝나는 씨앗(seed)을 찾아 out.js로 저장한다.
python3 sim.py elise"""
import json,math,random,sys
A=[76,75,76,75,76,71,74,72,69]
SONGS={'elise':dict(title='Für Elise',by='Beethoven',n=A+[60,64,69,71,64,68,71,72,64]+A+[60,64,69,71,64,72,71,69,71,72,74,76,67,77,76,74,65,76,74,72,64,74,72,71,64,64,76,76,88]+A[1:]+[60,64,69,71,64,68,71,72,64]+A+[60,64,69,71,64,72,71,69])}
K=10;R=[172+31*k for k in range(K)];r=17;FPS=60;SUB=16
def run(seed,N,gap):
    q=random.Random(seed);x,y=0.,-40.;a=q.uniform(.6,2.5);v=[780*math.cos(a),780*math.sin(a)];off=[q.uniform(0,6.28) for _ in R];w=[(.55+.35*q.random())*(-1)**k for k in range(K)];k=0;t=0.;dt=1/(FPS*SUB);P=[];E=[];last=-1;h=0
    while t<62:
        if len(P)<=int(t*FPS+1e-6):P.append((round(x,1),round(y,1)))
        for _ in range(SUB):
            v[1]+=520*dt;x+=v[0]*dt;y+=v[1]*dt;t+=dt
            if k>=K:continue
            d=math.hypot(x,y)
            if d+r>=R[k]:
                an=math.atan2(y,x);g=(an-off[k]-w[k]*t+math.pi)%(2*math.pi)-math.pi
                if abs(g)<gap/2-.02:
                    E.append((round(t,3),'x',k,round(an,3)));k+=1
                    if k==K:return h,t,P,E,off,w
                elif v[0]*x+v[1]*y>0:
                    if h>=N-1 or t-last<.11:return None
                    nx,ny=x/d,y/d;p=v[0]*nx+v[1]*ny;v[0]-=2*p*nx;v[1]-=2*p*ny;s=(800+62*k)/math.hypot(*v);b=q.uniform(-.2,.2);c,z=math.cos(b),math.sin(b);v[0],v[1]=(v[0]*c-v[1]*z)*s,(v[0]*z+v[1]*c)*s
                    x,y=nx*(R[k]-r-.01),ny*(R[k]-r-.01);E.append((round(t,3),'h',k,round(an,3)));last=t;h+=1
    return None
if __name__=='__main__':
    S=SONGS[sys.argv[1]];N=len(S['n']);print('음',N);best=None
    for s in range(60000):
        z=run(s,N,.62)
        if z and z[0]==N-1 and 30<z[1]<50:
            ts=[e[0] for e in z[3] if e[1]=='x'];g=[b-a for a,b in zip([0]+ts,ts)];sc=max(g)+(5 if ts[0]>5 else 0)
            if not best or sc<best[0]:best=(sc,s,z);print(s,round(z[1],1),[round(q,1) for q in g],round(sc,1),flush=True)
            if best and best[0]<7.5:break
    _,s,(h,t,P,E,off,w)=best
    vx,vy=P[-1][0]-P[-2][0],P[-1][1]-P[-2][1]
    json.dump(dict(R=R,r=r,gap=.62,off=off,w=w,P=P,E=E,end=t,v=[vx,vy],song=S,seed=s),open('out.json','w'));open('out.js','w').write('const D='+open('out.json').read()+';')
