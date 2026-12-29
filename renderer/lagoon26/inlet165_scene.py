"""The day calf dives behind the leading bank above the railway.

The spout, the flukes, the bank geometry and the train keep their clocks.
The last part of the retreat is a single arc driven by the existing spine.
Its shadow follows the exact bank that will occlude it. All artwork and
projection values live in the 1920 by 1080 field.
"""
from functools import wraps
from paper import S,shape,sk
import kitecalf as air
import upperbay as b

def w(t,a,b):
 u=min(1.,max(0.,(t-a)/(b-a)))
 return u**3*(10+u*(6*u-15))

def glide(t,a,b):
 u=min(1.,max(0.,(t-a)/(b-a)))
 return (b-a)*u**3*(1.-.5*u)+max(0.,t-b)


def arc(t,pose):
 if not 42.31<t<44.42:return pose
 x,y,z,a=pose
 # The first correction is parallel to the plane of the droplets.
 x-=218.*w(t,42.31,43.245)
 if t<=43.022:return x,y,z,a
 # Retire the vertical exit and turn under the edge, with a slower
 # lead for the muzzle. Both paths are completely hidden at handoff.
 x-=401.*glide(t,43.046,43.515)+18.*w(t,43.235,43.791)
 y+=376.*S(t,43.548,44.581)+568.*w(t,43.022,44.484)
 a-=50.*w(t,43.147,44.244)
 return x,y,z,a

FILL=(
 (146.,.182,0xff7eaae1,51.),
 (56.,.373,0xff558bca,14.),
 (9.,.20,0xffc6e6ff,1.),
 (4.,.62,0xffdbeeff,3.))

def bank(v,t,n,alpha,c,sig,prob):
 u=t-b.U0
 with v.at(b.OX,b.OY,b.SCALE):
  with v.at(23.-31.*u,b.elevation(u)):
   path=shape(*b.mass(u),(2228.,1338.),(-245.,1396.),())
   coat=sk.Paint(AntiAlias=True,Color=c,Style=sk.Paint.kStrokeAndFill_Style,StrokeWidth=2*n,StrokeJoin=sk.Paint.kRound_Join,BlendMode=sk.BlendMode.kSrcATop)
   coat.setAlphaf(prob*alpha)
   if sig:coat.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,sig))
   v.c.drawPath(path,coat)

def install():
 src=air.posture
 if getattr(src,'_inlet165',False):return
 before=air.Calf.draw
 @wraps(src)
 def dip(t):return arc(t,src(t))
 @wraps(before)
 def touch(q):
  v=q.v;t=v.t
  if type(q) is not air.Calf or not 42.995<t<44.375:return before(q)
  light=S(t,42.995,43.303)*(1.-S(t,44.065,44.375))
  # Shade only the ink and paint that belongs to the calf. The sky
  # and train are left untouched, including their cloud-edge antialias.
  v.c.saveLayer(sk.Rect.MakeLTRB(0,0,1888,988),None)
  try:
   result=before(q)
   for a in FILL:bank(v,t,*a,light)
  finally:v.end()
  return result
 dip._inlet165=True
 air.posture=dip
 air.Calf.draw=touch
