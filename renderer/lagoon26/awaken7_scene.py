"""Wake on a short arc, then settle on the light in the bay.
Install after ocular+postmarks+oa_scene. The first eye and the moon
which has just become a closed lid keep their original drawing.
"""
import numpy as np
import dawneye as dawn
import afterglow
from paper import sk,shape
from dawneye import K,S,lerp,event,eye

# Keep the sleepy half look and the wide-eyed pose. Uncouple the accents
# in between: the lashes turn, she finds the light, then the brow lifts.
def opening(t):
 # Ease the return from drowsy to fully awake without a new velocity
 # corner where the original catchlight meets the rising eyelid.
 p=min(1.,max(0.,(t-155.0465)/.320))
 return .771*(1.-p**3*(10.+p*(-15.+6.*p)))

LOOK=K(154.635,-78.,154.92,-61.,155.164,-58.,155.188,-55.,
       155.280,30.,155.293,31.,155.369,26.)

class Rise(dawn.Look):
 pass

def feather(g,c,j,h):
 # Both roots are sampled on this exposure's eyelid. The tips follow
 # the projected arc of the curl; near edge-on they fold into the ink.
 q=1.-c
 t0=(.922,.865,.809,.754)[j]
 dt=lerp(.0168-.001*j,.027-.0016*j,h)
 t=np.array([t0-dt,t0,t0+dt])
 p,axis,normal=g.points(t)
 base=p+(eye.width(t,c)*(h-.465*c)+2.28-4.56*h)[:,None]*normal
 a,m,b=base
 T=axis[1]
 n=normal[1]
 d0=77.-3.*j
 d1=94.-7.*j
 travel=lerp(d0,d1,h)*(1.-h*(1.-h)*.548)
 length=lerp(-48.+4.*j,82.-6.3*j,h)
 sh=1.-.304*event(q,.0,.617)
 travel*=sh
 length*=sh
 tip=m+travel*T+length*n
 a1=a+T*lerp(.34*d0,.63*d1,h)+n*lerp(-24.,1.,h)
 b1=b+T*lerp(.39*d0,.475*d1,h)+n*lerp(-14.,.0,h)
 a2=tip-lerp(np.array([d0*.594,-.61*d0*.594-15.]),np.array([d1*.69,-.69*d1*.69]),h)
 b2=tip-lerp(np.array([d0*.52,-.61*d0*.52+2.]),np.array([d1*.495,-.69*d1*.495-13.]),h)
 a1=lerp(a,a1,sh)
 a2=lerp(tip,a2,sh)
 b1=lerp(b,b1,sh)
 b2=lerp(tip,b2,sh)
 return [tuple(a),(*a1,*a2,*tip),(*b2,*b1,*b),(*m,*(m-n*(2.*h-1.)*5),*a),()]

def install():
 if getattr(dawn,'_awaken7',False):return
 dawn._awaken7=True
 original=dawn.cues
 pair=dawn.guides
 tuft=dawn.curve_fan
 lower=dawn.lowerstroke
 light=afterglow.Bay.shine

 def cues(t,mode=0):
  q=original(t,mode)
  if not 155.038<t<155.39:return q
  u=S(t,155.038,155.109)*(1.-S(t,155.301,155.39))
  v=S(t,155.147,155.177)*(1.-S(t,155.283,155.299))
  z=Rise(*q._replace(c=lerp(q.c,opening(t),u),x=lerp(q.x,LOOK(t),v)))
  z.wake_time=t
  return z

 def guides(q):
  up,low=pair(q)
  if isinstance(q,Rise):
   up.wake_time=low.wake_time=q.wake_time
  return up,low

 def fan(g,c,j):
  t=getattr(g,'wake_time',0.)
  if not 155.049<t<155.263:return tuft(g,c,j)
  old=S(1.-c-.034*(j-1.5),.2505,.5175)
  target=S(t-.017*j,155.044,155.204)
  mix=S(t,155.049,155.102)*(1.-S(t,155.25,155.263))
  return feather(g,c,j,lerp(old,target,mix))

 def undersweep(v,g,c,ink):
  t=getattr(g,'wake_time',0.)
  if not 155.08<t<155.26:return lower(v,g,c,ink)
  a=np.linspace(0.,1.,123)
  p,_,n=g.points(a)
  f=S(t,155.081,155.178)
  r=1.18+2.45*np.sin(a*np.pi)**.41
  x=np.clip((.727+.423*f-a)/.146,0.,1.)
  r*=x*x*(3.-2.*x)*np.minimum(1.,a/.021)**.61
  eye.tapered(v,p+n*r[:,None],p-n*r[:,None],ink)
  for j,s in enumerate((.795,.824,.855)):
   h=S(t-.006*j,155.15,155.234)
   if h<=.001:continue
   x,d,u=g.points(s)
   B=x-u*(4.+7.*h)
   H=B-u*(27.-j*2)*h+d*(6.2*h)
   mid=.5*(B+H)
   v.curve([tuple(B-3.12*h*d),(*(mid-3.6*h*d),*H),
            (*(mid+2.*h*d),*(B+1.3*h*d)),()],ink)

 def shine(self,v):
  if not 155.18<self.t<155.234 or not isinstance(self.d,Rise):
   return light(self,v)
  # As the two glints clear the wet rim, the lid shadows only their
  # top edges. The sea, sun and ferry keep their original exposure.
  q=self.d
  up,_=guides(q)
  edge=shape(tuple(up.k[0]),up.letter(),(470.,-368.),(-472.,-368.),())
  brush=sk.Paint(AntiAlias=True)
  brush.setAlphaf(1.-S(self.t,155.217,155.234))
  brush.setBlendMode(sk.BlendMode.kDstOut)
  brush.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,4.5))
  v.c.saveLayerAlpha(None,255)
  try:
   light(self,v)
   with v.at(-q.x,15.7-q.y):v.c.drawPath(edge,brush)
  finally:v.end()

 dawn.cues=cues
 dawn.guides=guides
 dawn.curve_fan=fan
 dawn.lowerstroke=undersweep
 afterglow.Bay.shine=shine
