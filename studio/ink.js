/* 만화 그림체. cine.js 대신 쓴다: INK(r,S,cam,{mode,t,...})
   mode 1 웹툰(먹선+끊어 칠한 색), 2 흑백 펜화(빗금+붉은색만), 3 수채 그림책(번진 물감+종이결)
   line: 선 굵기, lift: 밝기, near/far: 선이 흐려지는 거리 */
const INK=(()=>{const X=THREE;let I;function init(r){const s=r.getDrawingBufferSize(new X.Vector2),W=s.x,H=s.y;
const A=new X.WebGLRenderTarget(W,H,{type:X.HalfFloatType,samples:4});A.depthTexture=new X.DepthTexture(W,H,X.UnsignedIntType);
const B=new X.WebGLRenderTarget(W,H,{type:X.HalfFloatType,depthBuffer:false}),sc=new X.Scene,oc=new X.OrthographicCamera(-1,1,1,-1,0,1),q=new X.Mesh(new X.PlaneGeometry(2,2));q.frustumCulled=false;sc.add(q);
const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',px={value:new X.Vector2(1/W,1/H)};
// 물감처럼 뭉개기(쿠와하라)
const ku=new X.ShaderMaterial({uniforms:{M:{value:A.texture},px,R:{value:4}},vertexShader:vs,depthTest:false,depthWrite:false,toneMapped:false,fragmentShader:`varying vec2 v;uniform sampler2D M;uniform vec2 px;uniform float R;void main(){vec3 best=vec3(0);float bv=1e9;for(int k=0;k<4;k++){vec2 s=vec2(k==0||k==2?-1.:1.,k<2?-1.:1.);vec3 m=vec3(0),q=vec3(0);for(int i=0;i<4;i++)for(int j=0;j<4;j++){vec3 c=min(texture2D(M,v+s*vec2(float(i),float(j))*px*R/3.).rgb,vec3(4.));m+=c;q+=c*c;}m/=16.;q=abs(q/16.-m*m);float w=q.r+q.g+q.b;if(w<bv){bv=w;best=m;}}gl_FragColor=vec4(best,1.);}`});
const fin=new X.ShaderMaterial({uniforms:{M:{value:B.texture},D:{value:A.depthTexture},Pi:{value:new X.Matrix4},px,mode:{value:1},ln:{value:2},lift:{value:1},t:{value:0},red:{value:0}},vertexShader:vs,depthTest:false,depthWrite:false,fragmentShader:`varying vec2 v;uniform sampler2D M,D;uniform mat4 Pi;uniform vec2 px;uniform float mode,ln,lift,t,red;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
vec3 P(vec2 u){vec4 p=Pi*vec4(vec3(u,texture2D(D,u).x)*2.-1.,1.);return p.xyz/p.w;}
vec3 N(vec2 u){vec3 p=P(u),a=P(u+vec2(px.x,0))-p,b=p-P(u-vec2(px.x,0)),c=P(u+vec2(0,px.y))-p,e=p-P(u-vec2(0,px.y));return normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(e.z)?c:e));}
float L(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}
float hat(vec2 p,float a,float w,float s){p+=3.*vec2(n2(p*.02),n2(p*.02+9.));float d=abs(fract((p.x*cos(a)+p.y*sin(a))/s)-.5)*s;return smoothstep(w*.5-.7,w*.5+.7,d);}
void main(){float bt=floor(t*6.);vec2 g=gl_FragCoord.xy,wb=(vec2(n2(g*.012+bt*3.1),n2(g*.012+40.+bt*3.1))-.5)*px*(mode>1.5?4.:2.5);vec2 u=v+wb;
vec3 c=texture2D(M,mode>2.5?u+(vec2(n2(g*.03),n2(g*.03+7.))-.5)*px*9.:u).rgb*lift;gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
c=gl_FragColor.rgb;float l=L(c);
float w=ln*(.75+.6*n2(g*.02+5.));vec3 p0=P(u),n0=N(u);float z=-p0.z,ed=0.,nd=0.;for(int i=0;i<8;i++){float a=float(i)*.7854;vec2 o=vec2(cos(a),sin(a))*px*w;vec3 p=P(u+o);ed=max(ed,abs(dot(p-p0,n0))/z);nd=max(nd,1.-dot(n0,N(u+o)));}
float E=max(smoothstep(.012,.03,ed),.85*smoothstep(.28,.6,nd));E*=1.-smoothstep(5.,13.,z)*.85;
vec3 o;
if(mode<1.5){float k=l<.13?.05:l<.3?.21:l<.56?.45:l<.8?.72:.92;float f=clamp(k/max(l,.03),.0,2.2);o=c*f;float m=L(o);o=mix(vec3(m),o,1.12);o=mix(o,vec3(.05,.05,.11),.35*(1.-smoothstep(.05,.3,l)));
float dt=length(fract(mat2(.707,-.707,.707,.707)*g/11.)-.5);if(l>.13&&l<.24)o*=mix(.62,1.,smoothstep(.27,.33,dt));o=mix(o,vec3(.025,.02,.05),E);}
else if(mode<2.5){float a=1.;if(l<.62)a*=mix(.25,1.,hat(g,.75,1.6+2.5*smoothstep(.62,.3,l),11.));if(l<.36)a*=mix(.15,1.,hat(g,-.75,1.6+3.*smoothstep(.36,.15,l),11.));if(l<.19)a*=mix(.05,1.,hat(g,1.57,3.5,8.));a*=smoothstep(.035,.1,l);vec3 pp=vec3(.94,.915,.86)-.05*n2(g*.5)-.03*n2(g*.01);o=pp*mix(.07,1.,a);float rr=smoothstep(.34,.5,c.r-max(c.g,c.b)*1.02-.0)*smoothstep(1.9,2.6,c.r/max(c.g,.02));o=mix(o,vec3(.78,.07,.07)*(.35+.65*a),rr);o=mix(o,vec3(.04,.035,.04),E);}
else{float e2=abs(l-L(texture2D(M,u+px*6.).rgb));float gr=n2(g*.35)*.5+n2(g*.09)*.5;o=pow(c,vec3(.78))*1.05;float m=L(o);o=mix(vec3(m),o,.82);o+=(gr-.5)*.13;o=mix(o,vec3(.95,.9,.8),.10+.12*n2(g*.006));float q=floor(m*7.)/7.;o*=mix(1.,.9,smoothstep(.0,.05,abs(m-q-.02)));o=mix(o,o*.28+vec3(.05,.03,.04),E*.8*(.5+.5*n2(g*.05)));}
vec2 q=(v-vec2(.5,.45))*vec2(.9,1.);o*=1.-.45*smoothstep(.3,.75,length(q));gl_FragColor=vec4(o,1.);}`});
return{A,B,ku,fin,q,sc,oc}}
return(r,S,cam,o={})=>{I=I||init(r);const k=I,u=k.fin.uniforms,md=o.mode??1;cam.updateMatrixWorld();r.setRenderTarget(k.A);r.render(S,cam);const sh=r.shadowMap.autoUpdate;r.shadowMap.autoUpdate=false;
k.ku.uniforms.R.value=md>2.5?11:md>1.5?3:(o.smooth??4);k.q.material=k.ku;r.setRenderTarget(k.B);r.render(k.sc,k.oc);u.Pi.value.copy(cam.projectionMatrixInverse);u.mode.value=md;u.ln.value=o.line??2.2;u.lift.value=o.lift??1;u.t.value=o.t??0;k.q.material=k.fin;r.setRenderTarget(null);r.render(k.sc,k.oc);r.shadowMap.autoUpdate=sh}})();
