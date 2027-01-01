/* 영화 같은 마무리. HTML에서 three.min.js 다음에 불러오고, r.render(S,cam) 대신 CINE(r,S,cam,{...,t})를 쓴다.
   focus: 초점 거리(m), 초점을 맞출 물체, 또는 생략하면 화면 at:[x,y](아래가 0, 기본 [.5,.52])에 있는 것에 자동으로 맞춤, blur: 배경 흐림(0~1.5), ao: 구석 그늘(0~1.5), bloom: 빛 번짐(0~1),
   lo/hi: 어두운 곳과 밝은 곳의 색 [r,g,b], sat: 채도, con: 대비, vig: 가장자리 어둡기, grain: 필름 질감 */
const CINE=(()=>{const X=THREE;let I;const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const ND='float ig(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}';
function init(r){const s=r.getDrawingBufferSize(new X.Vector2),W=s.x,H=s.y,rt=(w,h,o={})=>new X.WebGLRenderTarget(w,h,{type:X.HalfFloatType,minFilter:X.LinearFilter,magFilter:X.LinearFilter,depthBuffer:false,...o});
const A=rt(W,H,{samples:4,depthBuffer:true});A.depthTexture=new X.DepthTexture(W,H,X.UnsignedIntType);
const q=new X.Mesh(new X.PlaneGeometry(2,2)),sc=new X.Scene,oc=new X.OrthographicCamera(-1,1,1,-1,0,1);q.frustumCulled=false;sc.add(q);
const sm=(u,fs,tm=false)=>new X.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:'varying vec2 v;'+fs,depthTest:false,depthWrite:false,toneMapped:tm});
const P={value:new X.Matrix4},Pi={value:new X.Matrix4},D={value:A.depthTexture};
const ao=sm({D,P,Pi,px:{value:new X.Vector2(2/W,2/H)}},`uniform sampler2D D;uniform mat4 P,Pi;uniform vec2 px;${ND}
vec3 pos(vec2 u){vec4 p=Pi*vec4(vec3(u,texture2D(D,u).x)*2.-1.,1.);return p.xyz/p.w;}
void main(){float d=texture2D(D,v).x;if(d>=.9999){gl_FragColor=vec4(1);return;}vec3 p=pos(v),
a=pos(v+vec2(px.x,0))-p,b=p-pos(v-vec2(px.x,0)),c=pos(v+vec2(0,px.y))-p,e=p-pos(v-vec2(0,px.y));
vec3 n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(e.z)?c:e));float R=.42,o=0.,g=ig(gl_FragCoord.xy)*6.2832;
float sr=clamp(R*P[1][1]/-p.z*.5,.004,.16);
for(int i=0;i<14;i++){float f=(float(i)+.5)/14.,an=g+float(i)*2.39996;vec2 u=v+vec2(cos(an)*px.x/px.y,sin(an))*sr*sqrt(f);vec3 w=pos(u)-p;float l=length(w);o+=max(0.,dot(n,w)/max(l,1e-4)-.12)*smoothstep(R*1.6,R*.3,l);}
gl_FragColor=vec4(vec3(clamp(1.-o/14.*2.1,0.,1.)),1.);}`);
const bl=sm({M:{value:null},d:{value:new X.Vector2},n:{value:4}},`uniform sampler2D M;uniform vec2 d;uniform float n;void main(){vec3 c=vec3(0);float s=0.;for(float i=-8.;i<=8.;i++){if(abs(i)>n)continue;float w=exp(-i*i/(n*n*.45));c+=texture2D(M,v+d*i).rgb*w;s+=w;}gl_FragColor=vec4(c/s,1.);}`);
const br=sm({M:{value:A.texture}},`uniform sampler2D M;void main(){vec3 c=min(texture2D(M,v).rgb,vec3(8.));float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(1.3,3.2,l)*.6,1.);}`);
const a1=rt(W/2,H/2),a2=rt(W/2,H/2),b1=rt(W/4,H/4),b2=rt(W/4,H/4),c1=rt(W/12|0,H/12|0),c2=rt(W/12|0,H/12|0);
const fin=sm({M:{value:A.texture},D,Pi,O:{value:a1.texture},B:{value:b1.texture},C:{value:c1.texture},foc:{value:3},fp:{value:new X.Vector2},blur:{value:.6},aoK:{value:1},blm:{value:.5},lo:{value:new X.Vector3},hi:{value:new X.Vector3},sat:{value:1},con:{value:1},vig:{value:.4},gr:{value:.03},t:{value:0},as:{value:W/H}},`
uniform sampler2D M,D,O,B,C;uniform mat4 Pi;uniform float foc,blur,aoK,blm,sat,con,vig,gr,t,as;uniform vec3 lo,hi;uniform vec2 fp;float FC;${ND}
float z(vec2 u){vec4 p=Pi*vec4(0,0,texture2D(D,u).x*2.-1.,1.);return min(-p.z/p.w,60.);}
float coc(float d){return clamp(abs(d-FC)/d*(d<FC?.8:1.)-.06,0.,1.)*blur*.011;}
void main(){FC=foc;if(foc<0.){FC=60.;for(int i=0;i<5;i++)FC=min(FC,z(fp+vec2(float(i)-2.,0.)*.03));FC+=.12;}float d=z(v),c0=coc(d);vec3 c=min(texture2D(M,v).rgb,vec3(12.))*mix(1.,texture2D(O,v).r,aoK);float s=1.,g=ig(gl_FragCoord.xy)*6.2832,mx=max(c0,blur*.005);
if(blur>0.)for(int i=0;i<24;i++){float f=sqrt((float(i)+.5)/24.),an=g+float(i)*2.39996;vec2 u=v+vec2(cos(an),sin(an)*as)*mx*f;float e=z(u),k=coc(e);if(e>d)k=min(k,c0);float w=smoothstep(mx*f*.8,mx*f*1.15+1e-5,k);c+=min(texture2D(M,u).rgb,vec3(12.))*mix(1.,texture2D(O,u).r,aoK)*w;s+=w;}
c/=s;c+=(texture2D(B,v).rgb*.55+texture2D(C,v).rgb*.75)*blm;gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
c=gl_FragColor.rgb;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);c=(c-.42)*con+.42;c+=lo*(1.-smoothstep(0.,.55,l))+hi*smoothstep(.4,1.,l);
vec2 q=(v-vec2(.5,.42))*vec2(.9,1.05);c*=1.-vig*smoothstep(.18,.75,length(q));
float n=fract(sin(dot(gl_FragCoord.xy+fract(t*7.13)*vec2(311.,173.),vec2(12.9898,78.233)))*43758.5453)-.5;c+=n*gr*(1.-l*.6);gl_FragColor=vec4(max(c,0.),1.);}`,true);
const go=(m,o)=>{q.material=m;r.setRenderTarget(o);r.render(sc,oc)},b=(x,y,w,h,n)=>{bl.uniforms.n.value=n;bl.uniforms.M.value=x.texture;bl.uniforms.d.value.set(1/w,0);go(bl,y);bl.uniforms.M.value=y.texture;bl.uniforms.d.value.set(0,1/h);go(bl,x)};
return{A,P,Pi,ao,br,fin,a1,a2,b1,b2,c1,c2,go,b,W,H}}
const wp=new THREE.Vector3,cp=new THREE.Vector3;
return(r,S,cam,o={})=>{I=I||init(r);const k=I,u=k.fin.uniforms,f=o.focus??-1;cam.updateMatrixWorld();
u.foc.value=typeof f=='number'?f:cam.getWorldPosition(cp).distanceTo(f.getWorldPosition(wp));u.fp.value.set(...(o.at??[.5,.52]));u.blur.value=o.blur??.6;u.aoK.value=o.ao??1;u.blm.value=o.bloom??.35;u.lo.value.set(...(o.lo??[0,.006,.018]));u.hi.value.set(...(o.hi??[.018,.008,-.012]));u.sat.value=o.sat??1.06;u.con.value=o.con??1.12;u.vig.value=o.vig??.42;u.gr.value=o.grain??.03;u.t.value=o.t??0;
r.setRenderTarget(k.A);r.render(S,cam);const sh=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;k.P.value.copy(cam.projectionMatrix);k.Pi.value.copy(cam.projectionMatrixInverse);
k.go(k.ao,k.a1);k.b(k.a1,k.a2,k.W/2,k.H/2,3);k.go(k.br,k.b1);k.b(k.b1,k.b2,k.W/4,k.H/4,6);k.fin.uniforms.C.value=k.c1.texture;
k.go(k.br,k.c1);k.b(k.c1,k.c2,k.W/12,k.H/12,8);k.go(k.fin,null);r.shadowMap.autoUpdate=sh}})();

/* 재질: FX.knit(천) FX.plaster(벽) FX.wood(나무) → {bumpMap,bumpScale,roughnessMap?}를 재질 옵션에 펼쳐 쓴다. 예: M('#45b79a',{roughness:.95,...FX.knit(6)})
   FX.soft(색)은 천 가장자리에 부드러운 빛. FX.dust(S,개수,범위)는 떠다니는 먼지이고 .tick(t)를 draw에서 부른다. */
const FX=(()=>{const X=THREE,R=n=>{let a=n;return()=>{a=(a*1664525+1013904223)>>>0;return a/4294967296}};
const mk=(N,f,rp)=>{const c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d');f(g,N);const t=new X.CanvasTexture(c);t.wrapS=t.wrapT=X.RepeatWrapping;t.repeat.set(rp,rp);t.anisotropy=8;return t};
const px=(g,N,h)=>{const d=g.createImageData(N,N);for(let y=0;y<N;y++)for(let x=0;x<N;x++){const v=h(x/N,y/N)*255,i=(y*N+x)*4;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)};
const noise=(seed,oct)=>{const r=R(seed),P=Array.from({length:oct},(_,o)=>{const n=4<<o;return{n,a:Float32Array.from({length:n*n},r)}}),s=t=>t*t*(3-2*t);return(u,v)=>{let q=0,w=0;P.forEach(({n,a},o)=>{const x=u*n,y=v*n,i=x|0,j=y|0,f=s(x-i),g=s(y-j),A=(i,j)=>a[(j%n)*n+i%n],k=1/(1<<o);q+=k*((A(i,j)*(1-f)+A(i+1,j)*f)*(1-g)+(A(i,j+1)*(1-f)+A(i+1,j+1)*f)*g);w+=k});return q/w}};
return{knit:(rp=6,b=1.2)=>({bumpMap:mk(256,(g,N)=>{const n=noise(7,6);px(g,N,(u,v)=>{const a=u*16,c=v*16,k=a%1-.5;return .25+.55*Math.abs(Math.cos(Math.PI*(c+Math.abs(k)*1.1)))*(1-Math.pow(Math.abs(k)*2,4)*.8)+.2*n(u,v)})},rp),bumpScale:b}),
plaster:(rp=2,b=2)=>{const n=noise(3,7),t=mk(512,(g,N)=>px(g,N,n),rp);return{bumpMap:t,bumpScale:b,roughnessMap:mk(256,(g,N)=>px(g,N,(u,v)=>.6+.4*n(u,v)),rp)}},
wood:(rp=1,b=1.5)=>({bumpMap:mk(512,(g,N)=>{const n=noise(5,6);px(g,N,(u,v)=>.5+.5*Math.sin((u*14+n(u,v*.25)*5)*6.283)*.6+.2*n(v,u)-.1)},rp),bumpScale:b}),
grime:(c='#8a949a',d='#3c4448',rp=1)=>{const n=noise(11,7),a=new X.Color(c).getRGB({},X.SRGBColorSpace),b=new X.Color(d).getRGB({},X.SRGBColorSpace),t=mk(512,(g,N)=>{const q=g.createImageData(N,N);for(let y=0;y<N;y++)for(let x=0;x<N;x++){const k=Math.min(1,Math.max(0,(n(x/N,y/N)-.38)*2.6)),i=(y*N+x)*4;['r','g','b'].forEach((h,j)=>q.data[i+j]=255*(b[h]+(a[h]-b[h])*k));q.data[i+3]=255}g.putImageData(q,0,0)},rp);t.colorSpace=X.SRGBColorSpace;return{map:t}},
soft:c=>({sheen:1,sheenRoughness:.5,sheenColor:new X.Color(c)}),
dust:(S,n=120,box=[3,3,4],at=[0,1.5,0])=>{const r=R(9),p=new Float32Array(n*3),b=[];for(let i=0;i<n;i++)b.push([r(),r(),r(),r()]);const g=new X.BufferGeometry;g.setAttribute('position',new X.BufferAttribute(p,3));const o=new X.Points(g,new X.PointsMaterial({color:'#ffe9c8',size:.012,transparent:true,opacity:.55,depthWrite:false}));o.frustumCulled=false;S.add(o);o.tick=t=>{b.forEach((q,i)=>{p[i*3]=at[0]+(((q[0]+t*.012*(q[3]-.5))%1+1)%1-.5)*box[0]+Math.sin(t*.5+q[3]*9)*.05;p[i*3+1]=at[1]+((q[1]+t*.01*q[3])%1-.5)*box[1];p[i*3+2]=at[2]+(q[2]-.5)*box[2]});g.attributes.position.needsUpdate=true};return o}}})();
