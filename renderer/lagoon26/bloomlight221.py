"""The bloom is a hinge, not a stamp. The thin faces of five petals pick
up the same off-screen window as the enamel pin which leaves the wheel.
Avoid a material change on the already established launch frame.
"""
from functools import wraps,lru_cache
from math import sin,cos,radians
import numpy as np
from paper import sk,S,C,WH,N,R,U
import rosen64
import springtide221 as tide
from rosedrift31 import axes
from pearlpetals32 import front
ink="""
uniform float4 settings;
uniform float4 direction;
uniform float4 parts[35];
half4 main(float2 xy) {
 float best=-2.;
 float alpha=0.;
 float lean=settings.z;
 float3 paint=mix(float3(71.,115.,222.),float3(250.,81.,58.),settings.w)/255.;
 float3 highlight=float3(255.,244.,211.)/255.;
 float3 rgb=paint;
 for (int j=0;j<5;++j) {
   float4 origin=parts[j*7];
   float2 r=xy-origin.xy;
   float3 u=parts[j*7+1].xyz,v=parts[j*7+2].xyz;
   float3 q=u*r.x+v*r.y;
   float h=1.-dot(q,q);
   float band=settings.y*length(float2(dot(q,u),dot(q,v)))+0.000001;
   if (h > -band) {
    float mask=smoothstep(-band,band,h);
    float3 n=parts[j*7+3].xyz;
    float3 p=q+n*sqrt(max(0.,h));
    float z=origin.z+dot(parts[j*7+4].xyz,p);
    float3 face=normalize(float3(dot(p,parts[j*7+5].xyz),dot(p,parts[j*7+6].xyz),dot(p,n)*parts[j*7+4].w));
    float dotwin=dot(face,direction.xyz);
    float high=smoothstep(.69,.968,dotwin);
    float lip=smoothstep(.54,.94,dotwin)*(1.-smoothstep(-.95,-.22,p.y));
    float lit=smoothstep(.14,.91,dotwin);
    float fade=1.-smoothstep(-.27,.27,dotwin);
    float nearBase=smoothstep(.075,.704,p.y);
    float shade=settings.x*(.36*fade+.84*nearBase);
    float3 surface=mix(paint,paint*float3(.73,.61,.78),shade);
    float sheen=settings.x*(.094*lit+.187*high+.162*lip);
    surface=mix(surface,highlight,sheen);
    float side=alpha<.00001?1.:mask*smoothstep(-.012,.012,z-best);
    rgb=mix(rgb,surface,side);
    best=max(z,best);
    alpha=max(alpha,mask);
   }
 }
 return half4(rgb*alpha,alpha);
}
"""
@lru_cache(1)
def shader():return sk.RuntimeEffect.MakeForShader(ink)
def unit(v,x,r,f,i,k,plates,red):
 bud,side,stem,radius,spin,rail=tide.clock(f,i)
 u,wave,echo,ray,shine=tide.drift(f,i,k)
 c=cos(radians(rail));s=sin(radians(rail))
 dx=.48*c+.87*s;dy=.87*c-.48*s
 m=plates(f,i,k)
 parts=axes(m)
 with v.at(x,.0,r):
  width=max(v.c.getTotalMatrix().getMaxScale(),.5)
  sh=tide.variants[k][-1]
  a=sh*shine*(.58+.42*wave)
  if a>.002:
   v.c.saveLayerAlpha(sk.Rect.MakeLTRB(-1.4,-1.4,1.4,1.4),round(min(1.,a)*255.))
   with v.at(.105*dx,.105*dy):
    for px,py,rx,ry,theta in parts[:5]:
     with v.at(px,py,1.,theta):v.oval(0.,0.,rx,ry,N)
   v.end()
  A=front(m[:5],.0,.0,1.)
  values=np.r_[np.array([shine,1.116/width,u,float(red),-.662*c-.589*s,.662*s-.589*c,.464,0.],'f'),A.ravel()]
  fx=sk.Paint()
  fx.setShader(shader().makeShader(sk.Data.MakeWithCopy(values.tobytes())))
  v.c.drawRect(sk.Rect.MakeLTRB(-1.119,-1.119,1.119,1.119),fx)
  px,py,rx0,ry0,theta=parts[-1]
  with v.at(px,py,1.,theta):
   v.oval(.0,.0,rx0+.065,ry0+.065,0xffe5a047,.52*shine)
   v.oval(.0,.0,rx0,ry0,C)
  v.dot(px-.079*dx,py-.079*dy,.075,WH,.95*shine)
choice='B'
matrix=tide.pose
def install():
 old=rosen64.garden
 if getattr(old,'_flush221',False):return
 @wraps(old)
 def garden(v,t,x,r):
  f=v.t*60.;k=choice
  if not k or not 6480.1<f<6593.:return old(v,t,x,r)
  flat=v.flower
  def hinge(px,py,rad,col=R,inside=C,spin=0,*u,**kw):
   if py!=0. or px<282. or px>470. or rad<1.15 or col not in (R,U) or u or kw:
    return flat(px,py,rad,col,inside,spin,*u,**kw)
   j=2*round((spin-(t-tide.FOCUS)*37.)/30.)
   if j not in range(0,18,2)or (j==8 and f>=6570.6):return flat(px,py,rad,col,inside,spin,*u,**kw)
   bud,side,stem,radius,theta,rail=tide.clock(f,j)
   if max(abs(px-stem),abs(radius-rad),abs(spin-theta))>.005:raise ValueError((f,t,px,stem,rad,radius,spin,theta,j))
   if tide.drift(f,j,k)[0]<.001:return flat(px,py,rad,col,inside,spin)
   unit(v,px,rad,f,j,k,matrix,col==R)
  v.flower=hinge
  try:return old(v,t,x,r)
  finally:v.flower=flat
 garden._flush221=True
 rosen64.garden=garden
