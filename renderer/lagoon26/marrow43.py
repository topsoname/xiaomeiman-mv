"""The travelling light from the open palm to the fingertip.
Load occlusion measured on six animated surfaces. The hand itself
is always the drawn cel. The gaps between the fingers remain open."""
import hashlib,json
from functools import lru_cache
from pathlib import Path
import numpy as np
import starlight as stage,stardrift as flight,handstar
from paper import S
from celstage import gl
here=Path(__file__).resolve().parent
label='CaramelHand01'
stamp='e6cef1a04a0d86c1d50efd1f7fe159590e9543d5dddb32fa0d048d3be115216c'
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
@lru_cache(1)
def cell():
 d=here/'blender'
 path=d/(label+'-gauges.npz')
 assert digest(path)==stamp
 with np.load(path,allow_pickle=False) as f:
  assert digest(d/(label+'-scaffold.npz'))==str(f['wire'])
  meta=json.loads(str(f['parent']))
  assert np.max(f['error'])<.0001 and tuple(f['bounds'])==(8762,8890,4)
  a=f['field']
  assert a.shape==(513,6,10,9,3)
  # Filter the fractional lamp samples, not the cel. Rays crossing a
  # contour should move the penumbra without leaving a second finger.
  u=np.pad(a,((0,0),(0,0),(1,1),(0,0),(0,0)),mode='edge')
  a=.18*u[:,:,:-2]+.64*u[:,:,1:-1]+.18*u[:,:,2:]
  b=np.pad(a,((2,2),(0,0),(0,0),(0,0),(0,0)),mode='edge')
  a=(b[:-4]+4.*b[1:-3]+6.*b[2:-2]+4.*b[3:-1]+b[4:])*.0625
  P=f['poses'];R=np.broadcast_to(f['R'],P.shape[:-1])
  return a,np.concatenate((P,R[...,None]),axis=3)
def select(t):
 a,p=cell()
 f=min(511.999999,max(.0,(t*60.-8762.)*4.))
 k=int(f);d=f-k
 return a[k]+(a[k+1]-a[k])*d,p[k]+(p[k+1]-p[k])*d
EXTRA=r"""
uniform sampler2D occlusion;
uniform vec4 rail[24];
uniform vec4 handkey;
uniform vec4 dose;
float maskAt(vec2 p){
 return (1.-smoothstep(183.,295.,p.x))*(1.-smoothstep(275.,345.,p.y));
}
vec4 warmInk(vec4 A,vec2 p,float k) {
 float amount=maskAt(p)*handkey.x;
 if(amount<.0001||A.a<.0001||k>396.)return A;
 vec3 lit=vec3(0.);
 float weights=.00001; float index=0.;
 // Interpolate within a single digit, then feather the base into
 // the metacarpals. Do not carry an index light to a lower finger.
 for(int b=0;b<6;b++){
  float lo=1e6;
  float side=0.;
  float along=0.;
  float level=0.;
  for(int a=0;a<3;a++){
   vec4 start=rail[b*4+a],end=rail[b*4+a+1];
   vec2 seg=end.xy-start.xy;
   float q=clamp(dot(p-start.xy,seg)/max(1e-5,dot(seg,seg)),.0,1.);
   vec4 centre=mix(start,end,q);
   vec2 offset=(p-centre.xy)/centre.w;
   float g=dot(offset,offset);
   if(g<lo){
    side=dot(normalize(vec2(-seg.y,seg.x)),offset);
    along=float(a)+q;
    lo=g;
    level=centre.z;
   }
  }
  if(lo>3.74)continue;
  float l=asin(clamp(side,-.993,.993))*(8./3.14159265);
  vec2 uv=vec2((4.5+l)/9.,(.5+float(b)*10.+3.*along)/60.);
  vec3 v=textureLod(occlusion,uv,.0).rgb;
  float taper=exp(-1.91*lo+.027*level)*(1.-smoothstep(2.35,3.74,lo));
  if(b==5)taper*=.47+.53*smoothstep(.0,.95,along);
  lit+=v*taper;
  if(b==0)index=taper;
  weights+=taper;
 }
 float protect=smoothstep(.0005,.013,weights);
 lit/=weights;
 index=smoothstep(.172,.79,index/weights);
 float fall=1.-smoothstep(112.,311.,k);
 float shadow=clamp(lit.x-lit.y,.0,1.);
 float v=dot(lit,vec3(.066,.536,.398));
 float dist=distance(p,fingertip.xy);
 float hot=handkey.y;
 float gate=handkey.z;
 float eye=1.-smoothstep(86.,178.,dist);
 float side=smoothstep(.071,.29,v);
 float deep=(1.-smoothstep(.046,.141,v))*(.65+.35*eye);
 float vapor=(1.-smoothstep(.0,125.,dist));
 float intensity=fall*(.55+.48*side)*vapor;
 float lip=1.-smoothstep(.7,27.,dist);
 float litEdge=smoothstep(.129,.499,v);
 float bodylight=hot*intensity*(.94*index+.22)*(.738+.262*gate);
 // A narrow warm key separates the index from fingers held in
 // the penumbra. The sky is strongest under the cupped palm.
 float line=clamp((254.*A.a-255.*A.r)/232.,0.,A.a);
 float body=A.a-line;
 float cell=mix(smoothstep(.13,.465,v),smoothstep(.131,.24,v),dose.w);
 float chip=fall*cell*(.191+.46*index);
 float plate=(.5+.5*eye)*fall*dose.z;
 float blue=(deep*.79+.18*(1.-side)+.46*shadow)*plate;
 vec3 air=vec3(-.154,-.124,.009)*blue;
 vec3 amber=vec3(.018,-.119,-.403)*chip;
 vec3 core=vec3(.021,.048,-.115);
 vec3 flush=mix(amber*dose.x,core,min(.92,hot*lip*.893));
 vec3 wash=mix(air+flush,vec3(.016,-.098,-.361),min(1.,bodylight*.71));
 float pen=mix(.179,1.,index)*litEdge*fall;
 float foil=pen*hot*(.54+.46*vapor);
 vec3 goldpen=mix(vec3(1.,.683,.326),vec3(1.,.917,.61),lip);
 float heat=amount*protect*(.125+.875*gate);
 vec3 gain=(goldpen-vec3(.086,.153,.286))*line*min(1.,foil*dose.y);
 A.rgb=clamp(A.rgb+heat*(wash*body+gain),vec3(.0),A.aaa);
 return A;
}
"""
def patch(code):
 old='vec4 sampleFilm(vec2 q0){'
 assert code.count(old)==1
 text=code.replace(old,EXTRA+'\n'+old).replace('float k=distance(p,source);',
    'float k=distance(p,source);\n A=warmInk(A,p,k);')
 return text.replace('float rim=farther*(1.-.61*tip);',
   'float rim=farther*(1.-.61*tip)*(1.-handkey.w*maskAt(p));')
# Warm fill / transmitted line / cool underside / restraint.
TUNES=[(1.09,.665,.641,.277)]
variant=0
class Lamp(stage.Lamp):
 def __init__(self):
  fs=stage.FS
  try:
   stage.FS=patch(fs)
   super().__init__()
  finally:stage.FS=fs
  tex=self.cx.texture((9,60),3,dtype='f4')
  tex.repeat_x=tex.repeat_y=False
  tex.filter=gl.LINEAR,gl.LINEAR
  self.strip=tex
  self.p['occlusion'].value=3
 def animate(self,t):
  super().animate(t)
  f,g=select(t)
  self.p['rail'].write(np.ascontiguousarray(g,dtype='f4'))
  self.strip.write(np.ascontiguousarray(f,dtype='f4'))
 def draw(self,v,source,contact=.0,power=1.,flood=(.0,.0)):
  t=v.t
  if t!=self.t:self.animate(t)
  self.strip.use(3)
  gate=S(t,146.065,146.531)*(1.-S(t,147.702,148.038))
  arrival=S(t,147.095,147.386)*(1.-S(t,147.519,147.723))
  bloom=S(t,146.925,147.366)*(1.-S(t,147.54,147.77))
  self.p['handkey'].value=gate,arrival,bloom,gate*.987
  self.p['dose'].value=TUNES[variant]
  super().draw(v,source,contact,power,flood)
@lru_cache(1)
def ice():return Lamp()
def pearl(v,mag=1.11,k=0):
 from ns_dream import prior_narrow,AMBER,pool,ray,xy,breath
 prior_narrow(v,mag,k)
 t=v.t
 if not 147.252<t<147.571:return
 x,y,r,a,h=flight.lamp(t)
 cusp=complex(x,y)+1j*r*h*np.exp(1j*np.deg2rad(a))
 nail=flight.finger(t)
 # The luminous nib barely compresses before pulling free.
 # Use the near edge of the painted contact. The fill can
 # anticipate a touch but the pointed spark may not.
 gap=abs(cusp-nail)
 soft=breath(t,147.252,147.421,147.571)
 depth=S(t,147.381,147.423)
 pos=nail+(.394*(1.-depth))*(cusp-nail)-2.7j*depth
 pool(v,*xy(nail),34.,29.,AMBER,.429*soft)
 g=S(t,147.346,147.404)*(1.-S(t,147.433,147.524))
 if not depth:g*=1.-S(gap,8.,13.3)
 if g>.0003:ray(v,*xy(pos),10.37*g,.964*g,-10.+5.8*depth,1.138)
def install():
 cell()
 stage.lamp=ice
 flight.narrow=pearl
