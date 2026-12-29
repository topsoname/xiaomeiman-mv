"""Night reaches the cloud tops before it reaches the horizon."""
from pathlib import Path
import hashlib,numpy as np
from functools import lru_cache,wraps
import lilac210 as sky,harbor
from paper import S,sk,C,WH,lerp,mix,shape,pi,sin,cos
from relay import tint,pool
home=Path(__file__).resolve().parent
seal='99025eacecf7eb995d08a4b54648dec411a483f9b64a33b99ece4b6e79a77665'
@lru_cache(1)
def snapshot():
 f=home/'blender'/'Lull210.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==seal
 with np.load(f)as ref:
  q=ref['q'];x=ref['x']
 assert q.shape==(361,9,2,22,2) and np.array_equal(x[:,0],np.arange(7614,7704.25,.25))
 return q,x
def project(t):
 q,x=snapshot();i=min(max(.0,(t*60.-7614.)*4.),359.999999)
 j=int(i);d=i-j
 assert abs(x[j,1]+d*(x[j+1,1]-x[j,1])-sky.horizon(t))<.045
 return q[j]+(q[j+1]-q[j])*d
A=sky.c.trim(gain=.841,ceiling=.88,width=.142,anchor=.918,delay=.017,gold=.38,parallax=.0)
clouds=((0,1,2,3,4,5,6,7,8),(0,1,2,3,5,6,7),(0,2,5,7),(0,1,2,5,7,8))
sky.studies.update({
 'G':A.trim(vapour=.26,air=0,floor=.37),
 'H':A.trim(vapour=.47,air=1,floor=.69),
 'I':A.trim(vapour=.382,air=2,floor=.54),
 'J':A.trim(vapour=.56,air=0,floor=.5,gain=.93,width=.132,delay=-.008,gold=.67),
 'K':A.trim(vapour=.44,air=3,floor=.84,gain=.767,width=.109,delay=.026,gold=.31),
 'L':A.trim(vapour=.65,air=1,floor=.78,gain=.955,width=.213,delay=.018,gold=.54)})
def band(p):
 return shape(tuple(p[0]),*(tuple(x)for x in p[1:].reshape(-1,6)),())
def strokes(v,t,d,side):
 k=d.vapour*S(t,127.39,127.719)*S(t,128.281,127.936)
 if k<.001:return
 q=project(t)
 h=sky.horizon(t)
 for i in clouds[int(d.air)]:
  pts=q[i,side]
  x,y=pts.mean(0)
  gap=abs(y-h)
  weight=(.52+.51*S(gap,82.,282.))*(.98 if i in (0,1,2,5,7) else .79)
  weight*=S(t,127.358 if x<766. else 127.21,127.761)
  if x<766. and sky.pick in 'UVWX':weight*=S(t,127.564,127.827)
  if k*weight<.002:continue
  shade=mix(0xffd3739b,0xff323266,S(t+gap/2907.,127.573,128.074))
  face=mix(0xffffe1a2,0xffeb97aa,S(t,127.84,128.096))
  art=band(pts)
  if not side:
   v.path(art,shade,0.,weight*k)
   # The peach seam is shared by the underside and the skirts.
   size=max(1.82,.0885*(pts[:,1].max()-pts[:,1].min()))
   with v.at():
    moved=sk.Path(art)
    moved.offset(2.6,-float(size))
    v.clipshape(moved,True)
    v.path(art,face,0.,weight*k*.856)
  elif y<1080.:
   # A little horizontal wind breaks reflected strokes into glints.
   a=weight*k*d.floor*.637
   pts=pts.copy()
   pts[:,0]+=np.sin(.19*pts[:,1]+2.7*(t-127.66))*9.6
   v.path(band(pts),face,0.,a)
def afterlight(v,u,h,x,d):
 t=v.t
 k=d.floor*S(t,127.66,127.934)*S(t,128.334,127.952)
 if k<.001:return
 with v.at():
  v.clip(0.,h-.44,1920.,1080.-h+.75)
  p=sk.Paint(Dither=True)
  end=mix(0xffffa271,0xffb37db6,S(t,127.945,128.209))
  p.setShader(sk.GradientShader.MakeLinear([(960.,h),(960.,h+335.)],
    [tint(end,w*k)for w in (.71,.395,.148,.057,0.)],[0.,.134,.347,.543,1.]))
  v.c.drawPaint(p)
  strokes(v,t,d,1)
  # A column of light bends in the same wave train as the late moon.
  for i in range(11):
   phi=i*1.921+u*4.4
   z=4.3+((i+.77)**1.75)*3.61
   p=.6+.4*cos(phi)
   X=x+(57.+z*.46)*sin(phi*.73)
   Y=h+z+2.67*sin(phi)
   w=(96.-4.91*i)*(.63+.677*p)
   size=1.04+i*.27
   with v.at(X,Y,w,0.,size):
    v.curve([(-.94,.0),(-.412,-.43,.18,-.71,.96,.08),(.26,.62,-.29,.441,-.94,.0),()],0xfffed89b,a=(.68-.031*i)*k*p)
def install():
 sky.install()
 prior=sky.a.sky
 lagoon=harbor.lagoon
 if getattr(prior,'_rosewater210',False):return
 @wraps(prior)
 def chamber(v,t):
  prior(v,t)
  d=sky.studies[sky.pick]
  if d and d.vapour and 7614.2<t*60.<7703.77:strokes(v,t,d,0)
 @wraps(lagoon)
 def water(v,u,h,x,*args,**kw):
  lagoon(v,u,h,x,*args,**kw)
  d=sky.studies[sky.pick]
  if d and d.floor and 7614.2<v.t*60.<7703.77:afterlight(v,u,h,x,d)
 chamber._rosewater210=True
 sky.a.sky=chamber
 harbor.lagoon=water
