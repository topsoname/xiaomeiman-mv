"""Make room for the portrait before the print turns over.
Use the centre of her pupils as the zoom track. Do not change ink or lyric time."""
from paper import *
from indicate import xy,turn,keys
import accordions as card, straightsea as room, onecrossing as trip
import afterglint as image
old=card.left
R=card.SCALE
BEGIN=190.569
STOP=191.359
def rail(t,lo,hi,r=.22):
 u=res(t,lo,hi)
 if u<r:return (u/r)**3*(1.-.5*u/r)*r/(1.-r)
 if u>1.-r:return 1.-((1.-u)/r)**3*(1.-.5*(1.-u)/r)*r/(1.-r)
 return (u-.5*r)/(1.-r)
def progress(t):return rail(t,BEGIN,191.124,.211)
def left(t):
 a=old(t)
 if t<BEGIN or t>=STOP:return a
 # In the first few degrees of yaw her eyes are the least fidgety detail.
 # Let the centre of rotation migrate to the actual hinge before edge-on.
 g=S(t,190.985,191.266)
 j=S(t,BEGIN,191.221)
 u=progress(t)
 q=S(t,BEGIN,191.219)
 h=S(t,BEGIN,191.025)
 k=1./R+(1.-1./R)*u
 angle=-4.9*j
 z=lerp(483.+536.j,393.+636.j,q)
 offset=complex(-154.+25.*h,5.*h)
 axis=z-R*k*turn(angle)*offset
 x,y=xy(lerp(axis,complex(a.x,a.y),g))
 ink=S(t,190.880,191.034)
 yaw=keys(t,((190.983,0.,0.),(191.090,21.,400.),(191.221,98.,672.),
             (191.301,153.,578.),(191.359,178.,163.)))
 return card.Window(x,y,lerp(k,a.size,g),yaw,a.tilt,lerp(angle,a.roll,g),ink)
def face(v,t):
 h=S(t,BEGIN,191.025)
 q=S(t,190.571,190.958)
 # Under the lens the first card is shadowless and the sky disc is live.
 radius=card.SIZE+(487.-card.SIZE)*(1.-q)
 # Closing Iris is tangent on the right first, letting wind trim the longer ends.
 dx=S(t,190.591,190.787)
 x,y=(-81.-107.*dx)*(1.-q),88.*(1.-q)
 if t<191.076:
  u=res(t,image.AT,191.076)
  v.dot(12.*R*(1.-ease(u)),0.,R*(461.+8.*u),L)
 else:v.dot(0.,0.,card.SIZE,L)
 with v.at():
  v.disc(x,y,radius)
  with v.at(25.*h,5.*h,R):
   with v.at(-637.,-536.):
    at=min(card.SHOOT,t)
    image.girl(Paper(v.c,at,v.k),at,1)
def install():
 # Settle the fast free end a little before it passes through the edge of the iris.
 import cuffed26
 draw=cuffed26.streamer
 def breeze(v,u,t,j,a,b):
  if v.t<190.595 or v.t>191.02 or j:return draw(v,u,t,j,a,b)
  with v.at(785.,992.,1.,4.94*S(v.t,190.595,190.878)):
   with v.at(-785.,-992.):
    return draw(v,u,t,j,a,b)
 cuffed26.streamer=breeze
 trip.START=BEGIN
 card.left=room.left=left
 card.face=room.face=face
 card.negative.cache_clear()
 import shutter
 original=shutter.samples
 def expose(t):
  if 190.587<t<191.02:return (7,.202)
  return original(t)
 shutter.samples=expose
