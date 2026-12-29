"""Sea breeze on the title card. A single change of air. Hold the wrists, neck,
shoulders, face and collar. Allow the loose lengths to settle before
the finger lifts the camera. Distances in the coordinates of the cel."""
from dataclasses import dataclass
from functools import lru_cache
import daywind as hair, suncloth as cloth, stagebody as body
from paper import S,lerp
import numpy as np
START=9.332
END=12.239
@dataclass(frozen=True)
class Breeze:
 lift:float
 shake:float
 lean:float
 yaw:float
 twist:float
 speed:float=1.
 arrival:float=10.263
 drift:float=.0
 after:float=1.
 furl:float=0.
WIND=Breeze(18.62,.936,8.536,8.77,31.2,.821,10.143,.911,.83,1.)
FOURTH=1./240.
@lru_cache(32)
def weather(j,n,B):
 # Distributed angular springs referenced to the established drawing.
 # Aerodynamic lift passes from the fixed end to the free end. Downwash
 # reaches the second layer later; its bend and twist have different drag.
 x=np.linspace(0.,1.,n+1)
 leeward=(j==1)
 prop=(.415+.098*leeward) if j!=2 else .308
 span=.176+.081*x
 offset=prop*x/B.speed+.079*leeward
 omega=17.63-.071*leeward-6.4*x
 if j==2:omega*=1.17; offset-=.222
 if j==3:omega*=.936; offset-=.229
 w=omega[:,None]*[1.,.887,1.306]
 damp=1.28+(.175 if leeward else .015)-.12*x[:,None]
 q=np.zeros(w.shape);u=q.copy();rows=[]
 for i in range(717):
  r=START+i*FOURTH
  tau=r-B.arrival-offset
  # Normal and tangential components from one pressure pulse,
  # its lee and the smaller negative displacement on release.
  g=np.exp(-.5*(tau/span)**2)
  l=np.exp(-.5*((tau-.478)/(.244+.026*x))**2)
  twist=g*tau/span*1.534
  p=g-.216*B.after*l
  tail=(.635-.51*x)*g+.611*twist-.17*l
  b=np.stack((p,tail,(twist*.93+.18*l-.145*g)),axis=1)
  # Adjacent elements resist a sharp mismatch in bending. Free tip.
  h=np.zeros_like(q)
  h[1:-1]=q[:-2]+q[2:]-2.*q[1:-1]
  h[0]=q[1]-q[0];h[-1]=q[-2]-q[-1]
  u+=FOURTH*(w*w*(b-q)-damp*w*u+(n*1.194)**2*h)
  q+=FOURTH*u
  rows.append(q.copy()*S(r,START,9.647)*(1.-S(r,11.49,END)))
 return np.array(rows)
def conditions(t,j,n,B):
 s=(t-START)/FOURTH
 grid=weather(j,n,B)
 i=int(s)
 return lerp(grid[i],grid[i+1],s-i)
def transport(vec,old,new):
 # Minimum rotation between consecutive unit tangents. A Rodrigues update
 # without a divide by the vanishing angle of an almost straight segment.
 w=np.cross(old,new)
 c=np.sum(old*new,axis=1)
 cross=np.cross(w,vec)
 return vec+cross+np.cross(w,cross)/(1.+c[:,None])
def ribbon(q,j,B,prior,n=60):
 x=np.linspace(.0,1.,n+1)
 a,b,c=conditions(q.t,j,n,B).T
 mid,lo,hi=prior
 free=body.smooth(x,.086+.134*j,.71+.047*j)
 if B.drift:
  free*=lerp(1.,body.smooth(x,.447-.072*j,.762-.04*j),B.drift)
 # The underside responds to the same wave through her forearm's lee.
 wave=np.sin((4.58-.48*j)*x+.157+2.51*j)
 dy=-free*(a*B.lift*(1.-.193*j)+B.shake*(4.87*wave*c-2.38*b))
 dz=free*(B.yaw*b+B.lean*c*.197)
 ang=np.deg2rad(dy)
 pitch=np.deg2rad(dz)
 prev=np.diff(mid,axis=0)
 yaw=np.arctan2(prev[:,1],prev[:,0])+.5*(ang[1:]+ang[:-1])
 angle=np.arctan2(prev[:,2],np.linalg.norm(prev[:,:2],axis=1))+.5*(pitch[1:]+pitch[:-1])
 T=np.stack((np.cos(angle)*np.cos(yaw),np.cos(angle)*np.sin(yaw),np.sin(angle)),axis=1)
 tm=T*np.linalg.norm(prev,axis=1)[:,None]
 arc=np.vstack((mid[0],mid[0]+np.cumsum(tm,axis=0)))
 A=cloth.unit(np.gradient(mid,axis=0))
 P=cloth.unit(np.gradient(arc,axis=0))
 side=transport((hi-lo)*.5,A,P)
 twist=free*np.deg2rad(B.twist*(c+.18*b*j))
 X=np.cross(P,side)
 across=side*np.cos(twist[:,None])+X*np.sin(twist[:,None])
 return arc,arc-across,arc+across
@lru_cache(2)
def locks(model):
 x,y=model.x,model.y
 section=np.clip((y-333.)/146.,-1.17,1.16)
 pos=np.clip((x-733.)/346.+.113*section,0.,1.)
 roots=body.smooth(x,765.,920.)*body.smooth(y,585.,445.)*body.smooth(y,31.,168.)
 weak=body.smooth(x,397.,207.)*body.smooth(y,240.,383.)*body.smooth(y,596.,449.)
 weak*=body.smooth(np.hypot(x-384.,y-234.),85.,162.)
 sample=np.clip(64.*pos,.0,63.999)
 idx=sample.astype(np.int32)
 return roots,section,idx,(sample-idx)[:,None],weak
def bob(model,q,p,B):
 roots,section,idx,frac,weak=locks(model)
 k=conditions(q.t,2,64,B)
 a,b,c=lerp(k[idx],k[idx+1],frac).T
 if B.furl:
  slow=conditions(q.t,3,64,B)
  da,db,dc=(lerp(slow[idx],slow[idx+1],frac)-lerp(k[idx],k[idx+1],frac)).T
  rake=model.y-.117*(model.x-775.)
  # Vary damping by the actual silhouette. A narrow high wisp releases
  # early. Heavier locks turn where the longer wave reaches them.
  lower=body.smooth(rake,235.,370.)
  flare=body.smooth(rake,253.,155.)*body.smooth(rake,83.,131.)
  rate=(.032+.796*lower-.31*flare)*B.furl*roots
  a+=rate*da
  b+=rate*db
  c+=rate*dc
 theta=np.deg2rad(-B.lean*roots*(a*(.863+.19*section)+.31*c*section))
 phi=np.deg2rad(B.yaw*roots*(.471*b-.32*c))
 # Rotate about the individual roots, in the moving local head frame.
 z0=body.local(np.full(model.x.shape,736.),315.+92.*section,np.full(model.x.shape,19.))
 z=q.head(z0);r=(p-z)@q.head.r
 x,y,d=r.T
 ca=np.cos(theta);sa=np.sin(theta)
 cp=np.cos(phi);sp=np.sin(phi)
 u=x*ca-y*sa
 diff=np.column_stack((u*cp-d*sp-x,sa*x+ca*y-y,sp*u+cp*d-d))
 # A short following tuft on the windward side. No change on the pin,
 # temples, brow, jaw, ear tufts or the base of the collar.
 diff[:,0]+=weak*B.lean*.537*(a+.14*b)
 diff[:,1]-=weak*(a*B.lean*.824-.298*c)
 return p+diff@q.head.r.T
def windrig():
 prev=cloth.cloth
 old=hair.Head.place
 def stroke(q,j,*args,**kw):
  base=prev(q,j,*args,**kw)
  n=len(base[0])-1
  if not START<q.t<END:return base
  return ribbon(q,j,WIND,base,n)
 def flow(self,q,*args,**kw):
  p=old(self,q,*args,**kw)
  if not START<q.t<END:return p
  return bob(self,q,p,WIND)
 cloth.cloth=stroke
 hair.Head.place=flow

from contextvars import ContextVar
from paper import sk
from stagebody import smooth,project
import portrait_title as sky
watch=ContextVar("silk269",default=None)
@lru_cache(5)
def indices(n,w):
 strip=np.arange(n*w,dtype=np.int32).reshape(n,w)[:-1,:-1].ravel()[:,None]
 return (strip+np.int32([0,w,1,1,w,w+1])).ravel().tolist()
def shadecloth(v,q,j,P,gain):
 # A folded cloth has two main tones, with an attenuated strip of
 # grazing skylight where the weave turns towards the source.
 mid,a,b=P;span=13
 U=cloth.unit(np.gradient(mid,axis=0))
 V=cloth.unit(b-a)
 V[-1]=V[-2]
 W=cloth.unit(np.cross(U,V))
 x=np.linspace(0.,1.,len(mid))
 t=np.linspace(-1.,1.,span)
 t1=t[None,:]
 rel=x[:,None]
 phase=conditions(q.t,j,len(mid)-1,WIND)
 caustic=phase[:,0:1]
 twist=phase[:,2:3]
 confidence=smooth(rel,.246+.091*j,.563)*smooth(rel,1.,.865)
 A=smooth(q.t,9.534,10.122)*(1.-smooth(q.t,11.039,11.993))
 # Two longitudinal creases close to the knot become one on the free end.
 bend=(.291+.121*np.sin(x*6.+1.67*j))[:,None]*t1
 curl=bend+.147*twist*(1.-t1*t1)
 D=V[:,None,:]*np.sin(curl[...,None])+W[:,None,:]*np.cos(curl[...,None])
 # Incident sun from above the far shoulder. The warm band is broken
 # by the changes of angle. The hue is limited to the inks of the poster.
 diffuse=D@np.array([.334,-.875,.3511])
 lit=smooth(diffuse,.19,.601)
 lit*=.7+.3*confidence
 shadow=smooth(diffuse,.136,-.22)
 crest=smooth(diffuse,.529,.772)*smooth(t1,.037,-.627)
 # Slight crease and second bounce near the trailing edge.
 vein=smooth(np.abs(t1+.76),.321,.112)
 face=smooth(t1,-.09,.831)
 shade=shadow+.273*face+.344*smooth(t1,.554,.96)
 noon=(.73+.27*caustic)
 gold=noon*(lit*.86+(.27+crest*1.53)*vein+.89*crest)
 factor=(A*gain*confidence)[...,None]
 delta=gold[...,None]*[3.8,33.1,18.4]-shade[...,None]*[30.,15.,6.5]
 # Premultiplied source in the same red as the neckerchief.
 color=np.clip(np.rint([250.,84.,59.]+factor*delta),0.,255.).astype(np.uint32)
 rgb=(np.uint32(0xff000000)+(color[:,:,0]<<16)+(color[:,:,1]<<8)+color[:,:,2]).ravel().tolist()
 pts=project(mid[:,None,:]+.5*t[None,:,None]*(b-a)[:,None,:])
 points=[sk.Point(x,y) for x,y in pts.reshape((-1,2)).tolist()]
 mesh=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,points,None,rgb,indices(len(mid),span))
 v.c.drawVertices(mesh,sk.Paint(Color=0xffffffff),sk.BlendMode.kModulate)
def inkrig():
 old_ink=cloth.ink;old_stream=cloth.streamer;shapes=cloth.cloth
 def stream(v,q,j):
  power=1.061
  if not (9.534<q.t<11.993 and power>0.):return old_stream(v,q,j)
  ticket=watch.set(dict(q=q,j=j,power=power))
  try:return old_stream(v,q,j)
  finally:watch.reset(ticket)
 def result(q,j,*args,**kw):
  P=shapes(q,j,*args,**kw)
  test=watch.get()
  if test is not None:test['geo']=P
  return P
 def pen(v,sh,c,w):
  info=watch.get()
  if info is None or w!=3.86 or c!=cloth.RED:return old_ink(v,sh,c,w)
  v.path(sh,c)
  with v.at():
   v.clipshape(sh)
   shadecloth(v,info['q'],info['j'],info['geo'],info['power'])
  v.path(sh,cloth.NAVY,w)
  return sh
 cloth.ink=pen
 cloth.streamer=stream
 cloth.cloth=result

@lru_cache(1)
def art():
 return sk.RuntimeEffect.MakeForShader(r"""
 uniform shader lock;
 uniform float time;
 uniform float power;
 float line(float2 p, float2 origin, float2 dir, float width, float curl) {
  float2 d=p-origin;
  float j=clamp(dot(d,dir)/dot(dir,dir),.0,1.);
  float q=4.*j*(1.-j);
  float2 v=d-dir*j;
  float2 bend=float2(-dir.y,dir.x)*inversesqrt(dot(dir,dir));
  float r=length(v-q*curl*bend);
  return (1.-smoothstep(width*.05,width*q+.83,r))*q;
 }
 half4 main(float2 uv) {
  float4 a=lock.eval(uv);
  if(a.a<=.002||uv.y>446.||uv.x<210.)return half4(a);
  float3 c=a.rgb/a.a;
  float ink=1.-smoothstep(.154,.287,c.r);
  float dx=uv.x-536.;
  float h=uv.y-129.+.0104*dx-.00159*dx*dx;
  float t=clamp((time-9.517)/1.26,0.,1.);
  float x=219.+848.*t;
  float progress=abs(uv.x-x);
  float base=(1.-smoothstep(51.,256.,progress))*(1.-smoothstep(0.,94.,abs(h-13.)));
  float shard=0.;
  float2 p=uv-float2(.0,8.66*t-6.);
  // Unsymmetrical calligraphic hair light. Width is in physical cel units.
  shard+=line(p,float2(299.,206.),float2(29.,-52.),4.5,-3.);
  shard+=line(p,float2(333.,171.),float2(21.,-28.),2.72,-1.);
  shard+=line(p,float2(436.,162.),float2(29.,-48.),5.4,-4.);
  shard+=line(p,float2(455.,163.),float2(9.,-24.),3.81,-1.);
  shard+=line(p,float2(492.,153.),float2(-.5,-35.),4.9,-1.9);
  shard+=line(p,float2(552.,121.),float2(15.,28.),6.55,1.8);
  shard+=line(p,float2(568.,129.),float2(11.,14.),3.9,.94);
  shard+=line(p,float2(687.,150.),float2(47.,43.),6.77,2.43);
  shard+=line(p,float2(737.,193.),float2(23.,24.),4.37,1.79);
  shard+=line(p,float2(788.,227.),float2(54.,37.),5.51,4.7);
  shard+=line(p,float2(804.,252.),float2(36.,18.),3.7,2.8);
  shard+=line(p,float2(901.,295.),float2(61.,24.),5.6,4.2);
  shard+=line(p,float2(934.,309.),float2(22.,15.),2.79,.95);
  float ribbon=(1.-smoothstep(14.,157.,progress))*min(1.,shard);
  float narrow=(1.-smoothstep(.0,23.,abs(h-8.)))*base;
  float3 glint=base*float3(.066,.083,.118)+narrow*float3(.063,.074,.081)+ribbon*float3(.463,.529,.623);
  c+=glint*ink*power;
  return half4(min(float3(1.),c)*a.a,a.a);
 }""")
@lru_cache(2)
def table(w,h):
 return sk.Surface(w,h)
def color(image,t,power):
 w,h=image.width(),image.height()
 fresh=table(w,h)
 cv=fresh.getCanvas()
 clip=image.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kNearest))
 paint=sk.RuntimeShaderBuilder(art())
 paint.setChild('lock',clip)
 paint.setUniform('time',float(t))
 paint.setUniform('power',float(power))
 cv.drawRect(sk.Rect.MakeWH(w,h),sk.Paint(Shader=paint.makeShader(),BlendMode=sk.BlendMode.kSrc))
 return fresh.makeImageSnapshot().makeRasterImage()
def install():
 if getattr(hair.Head,'_wind269',False):return
 hair.Head._wind269=True
 windrig();inkrig()
 base=hair.Head.draw
 def draw(self,c,points,im,*args,**kw):
  q=getattr(self,'pin41',None)
  if q is not None and 9.522<q.t<10.935:
   k=.673
   if k>0:
    a=S(q.t,9.522,9.865)*(1.-S(q.t,10.527,10.935))
    im=color(im,q.t,a*k)
  return base(self,c,points,im,*args,**kw)
 hair.Head.draw=draw
 birds=sky.little_wing
 def around(v,x,y,r,t,j):
  fac=.913
  if fac:
   b=t-.128*j
   height=S(b,9.401,9.952)*(1.-S(b,9.965,11.524))
   bank=S(b,9.434,9.779)*(1.-S(b,9.8,10.377))
   if height or bank:
    with v.at(x,y-fac*(7.-2.2*j)*height,1.,-fac*(14.-1.8*j)*bank):
     v.c.scale(1.-fac*.166*bank,1.-fac*.114*bank)
     return birds(v,0.,0.,r,t,j)
  return birds(v,x,y,r,t,j)
 sky.little_wing=around
