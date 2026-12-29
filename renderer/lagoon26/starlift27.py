"""Keep the frame of the camera off the incoming photograph."""
from lark27 import *
import lark27 as arc
def passing(v):
 t=v.t
 if t<=BEGIN or t>=END:return arc.original(v)
 x,y,r=im.frame(t)
 z,k=ray(t)
 skygrad(v,t,z)
 back=1.-S(t,70.379,70.575)
 new=S(t,70.521,70.745)
 if back>.0001:
  with im.bay.wash(v,back):
   im.portrait(v,t)
   im.timer(v,t,x,y,r)
   im.corners(v,x,y,2.*r+24.,2.*r+24.,C,79.,4.62)
 # Moving light stays local to the camera before the distant sky
 # changes. Keep the lettering clear on the navy side of the screen.
 phase=breath(t,70.34,70.485,70.732)
 if phase>.001:
  im.glow(v,*xy(z),46.+998.*S(t,70.344,70.656),.894*phase,0xffffeed5)
  pool(v,*xy(z),281.,271.,C,.456*phase)
  if t>.399:
   q=arc.gate(t)[0]
   pool(v,*xy(q),362.,347.,0xffffe8be,.429*breath(t,70.404,70.545,70.738))
 snap=breath(t,70.342,70.426,70.551)
 if snap>.001:
  v.star(*xy(z),119.*snap,C,snap**.436,18.*(t-70.),1.04)
 ink=1.-S(t,70.394,70.516)
 if ink>.0:
  with im.bay.wash(v,ink):im.second(v,t)
 if new>.0001:
  with im.bay.wash(v,new):
   with v.at():
    v.disc(*sky.frame(t))
    cat.backdrop(v)
   cat.reach(v)
 arc.cast(v,t)

def install():
 im.passing=passing
