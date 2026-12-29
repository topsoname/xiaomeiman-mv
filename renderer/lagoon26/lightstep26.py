"""Carrier for the laugh. Roll steadily before the chin leaves the paw,
absorb the first lift in the camera, then coast into the turn.
The print and its text stay on the original clock the whole time."""
from paper import *
import liftcoat as act,brighten as joy,dualprint as pair,heldbreath as hb
from indicate import xy
from acting_curves import Curve
origin=act.PITCH
first=joy.START
oldclock=hb.remain
option=[1]
def cruise(t,a,b,ramp=.263):
 # Integral of a smoothstep velocity ramp, mirrored at the other end.
 u=res(t,a,b)
 def up(x):
  q=x/ramp
  return ramp*q*q*q*(1.-.5*q)/(1.-ramp)
 if u<ramp:return up(u)
 if u>1.-ramp:return 1.-up(1.-u)
 return (u-.5*ramp)/(1.-ramp)
def weight(t):
 if option[0]==1:return S(t,196.738,197.994)
 return cruise(t,196.772,198.054,.237)
def sweep(t):
 d,q=pair.camera(t)
 j=weight(t)
 h=S(t,197.659,199.111)
 a=S(t,197.659,198.999)
 # Give the supporting wrist room to close without running into the print.
 rise=11.*event(t,197.081,.678)-2.64*act.CHEST(t)
 d=lerp(d,428.+146.j,j)+(-114.-36.j)*h+1.j*rise
 return d,lerp(q,1.026,j)+.288*a
def paint(v,t):
 v.all(C)
 if t>198.442 and option[0]>=3:
  # Keep the cat on her own breathing rhythm right from the first
  # fractional step. She should never skip positions at the handoff.
  hb.b.near(v,remain(t))
  if t>198.60:return hb.b.kitten(v,t)
  d,q=sweep(t)
  mat=act.exposure(t)
  with v.at(*xy(d),q):
   with v.at():
    v.clipshape(hb.b.SPLIT)
    act.paw.chest(v,mat,act.neckline)
   act.paw.curl(v,t)
  return
 x=lerp(pair.MID,1288.+511.j,S(t,196.899,197.952))
 r=lerp(453.+31.*pair.progress(t),578.,S(t,197.039,198.191))
 v.dot(*xy(x),r,mix(F,R,S(t,197.283,197.764)))
 d,q=sweep(t)
 k=S(t,first,197.097)
 if k<1.:pair.together(v,d,q)
 if k<=0.:return
 if k<1.:
  v.c.saveLayerAlpha(None,round(k*255))
  v.all(C)
  v.dot(*xy(x),r,F)
 with v.at(*xy(d),q):act.live(v,t)
 if k<1.:v.end()
def remain(t):
 a=198.442 if option[0]>=3 else 198.632
 if t<=a:return t
 h=hb.PROFILE-a
 f=res(t,a,hb.PROFILE)
 return (a+h*f+(199.06666667-hb.PROFILE)*sc(f)+h*.56*f*f*(1.-f))
def slope(t):
 rel=origin(t)
 if option[0]<4:return rel
 return lerp(rel,roll(t),1.-S(t,198.918,199.05))
roll=Curve(196.836,0.,197.142,0.,197.274,1.62,197.443,11.32,
  197.631,26.88,197.827,35.77,198.052,33.29,
  198.258,34.11,198.493,38.53,198.636,37.66,198.873,32.26,
  198.978,29.1,199.16,24.47)
def program(k):
 option[0]=k
 act.response.cache_clear()
def install():
 if getattr(joy,'_step26',False):return
 joy._step26=True
 joy.START=196.707
 joy.paint=paint
 joy.sweep=sweep
 act.PITCH=slope
 hb.remain=remain
 program(4)
