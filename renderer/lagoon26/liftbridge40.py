"""Pass the origin from the grip of the stick to a pair of 3D key poses
while the original thread begins to bend. No double outline on the crossing."""
from paper import *
import sugarloft as loft, bluecalf26 as blue
def rig(correction):
 base=loft.shift
 ascent=loft.ascent
 orig=loft.puppy
 def release(t):return S(t,39.1111,39.323)
 def arc(t):
  up,down=ascent(t)
  if 39.06<t<39.323:up+=correction(t)*(1.-release(t))
  return up,down
 def move(t):
  args,pos,axis=base(t)
  if t<=39.111:return args,pos,axis
  o=correction(t)*release(t)
  if not o:return args,pos,axis
  x,y,z,h=args
  return (x+o.real,y+o.imag,z,h),pos+o,axis
 def slip(v,t,params=None):
  if params is None:
   o=correction(t)
   if o:
    x,y,z,h=loft.posture(t)
    params=x+o.real,y+o.imag,z,h
  return orig(v,t,params)
 blue.shift=loft.shift=move
 loft.ascent=arc
 loft.puppy=slip
