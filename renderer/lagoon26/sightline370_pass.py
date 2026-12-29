"""At the end of the title phrase, let her check the shutter, then look up.
Her gaze is led by the actual moving shutter in head-local coordinates.
The face, lash curves, corneal reflections and pupil are rendered before
the skull and hair are posed. No added head bob or change to the lift.
"""
from functools import lru_cache,wraps
from dataclasses import dataclass
from math import exp,sqrt
import numpy as np
from paper import S,shape
import dayeyes as eye, daywind, daylight, dayfinger
import vista31, saltprint
from stagebody import local
@dataclass(frozen=True)
class Motion:
 # response to the geometric direction, amount of binocular convergence,
 # lid-follow, lid relaxation, projection of the moving iris
 take:float
 near:float
 upper:float
 lower:float
 depth:float
 lead:float=699.52
 land:float=707.47
 out:float=725.73
 home:float=733.68
 slip:float=.758
 rebound:float=.031
 pupil:float=.013
 shift:float=-2.347
 reach:float=.544
# Maintain the large drawing's original binocular balance. Only add
# a fraction of the central convergence. Preserve the bottom pearl.
FOCUS=Motion(.712,.164,.603,.092,.426)
def pulse(f,m):
 return S(f,m.lead,m.land)*(1.-S(f,m.out,m.home))
def unit(q):
 return q/(np.linalg.norm(q)+1.e-14)
@lru_cache(32)
def direction(t):
 stage=daylight.scene(t)
 # The moving top switch uses the camera's own local drawing plane.
 target=stage.box(local(538.27,dayfinger.CAP+stage.drop+1.,409.))
 rays=[]
 for x,y,*_ in eye.PUPIL:
  front=daywind.site(complex(x,y)).place(stage)
  aim=stage.head.r.T@(target-front)
  aim[2]+=31.
  rays.append(unit(aim))
 return np.array(rays)
def gaze(t,j,m):
 f=t*60.
 d=pulse(f,m)
 h=pulse(f-m.slip,m)
 k=pulse(f-1.24*m.slip,m)
 mix=S(f,695.5,700.21)*(1.-S(f,736.53,742.4))
 s=d*(1.+m.rebound*exp(-.5*((f-m.land+.116)/1.78)**2))
 target=direction(t)
 sight=target[j]*m.near+target.mean(axis=0)*(1.-m.near)
 motion=31.*m.take
 corex=eye.LINES[0](t)*(.97+.04*j)
 corey=eye.LINES[1](t)
 x=corex*(1.-mix)+mix*((sight[0]*motion+m.shift)*s+.088*(1.-d))
 y=corey*(1.-mix)+mix*(sight[1]*s*motion-.083*(1.-d))
 upper=motion*sight[1]*m.upper*h
 lower=motion*sight[1]*m.lower*k
 return x,y,upper,lower,d
def lid(t,j,m):
 # Fixed corners. The near end of the top arch rolls round the eye,
 # the far end follows. The lower edge relaxes slightly later.
 dx,dy,U,L,d=gaze(t,j,m)
 a=eye.OPEN[j];b=eye.BASE[j];s=eye.SHUT[j]
 f=.103*(eye.MIRTH(t)-.68)
 u=tuple(v+(w-v)*f*.63 for v,w in zip(a,s))
 l=tuple(v+(w-v)*f*.86 for v,w in zip(b,s))
 near=[.008,.07,.46,.91,-.188,1.637,.007,.032] if not j else [-.036,.061,-.289,.996,.338,1.59,.047,.073]
 bottom=[0.,.04,-.14,1.177,.113,.938,0.,.056]
 u=tuple(x+y*U for x,y in zip(u,near))
 l=tuple(x+y*L for x,y in zip(l,bottom))
 return dx,dy,U,L,d,u,l
def draw(v,t,j,m):
 dx,dy,U,L,d,o,f=lid(t,j,m)
 gate=shape((o[0],o[1]-1.34),(o[2],o[3]-1.34,o[4],o[5]-1.34,o[6],o[7]-1.34),
            tuple(f[6:]),(*f[4:6],*f[2:4],*f[0:2]),())
 with v.at():
  v.clipshape(gate)
  x,y,rx,ry,tilt=eye.PUPIL[j]
  # Thin the oblique diameter of the iris as the eye rotates down.
  out=1.-m.depth*d*(1.-sqrt(max(.39,1.-(dy/32.)**2)))
  hi=eye.GLOW(t)
  g=1.+hi*.033+d*m.pupil
  viz=[v,t,j,-1,1.]
  token=vista31.local_eye.set(viz)
  try:
   eye.oval(v.c,x+dx,y+dy,rx*g,ry*g*out,tilt,eye.NAVY)
   for i,(p,q,sw,sh,r) in enumerate(eye.SPOTS[j]):
    mx=p+.856*dx
    my=y+(q-y)*out+dy*(.913+d*(m.reach-.913)*(.21,.291,1.)[i])
    amp=g*(1.+.075*hi*(i==0))
    eye.oval(v.c,mx,my,sw*amp,sh*amp*out,r,eye.LIGHT)
    if not i:eye.light(v.c,mx,my,sh*1.17*hi*amp,9.81)
  finally:vista31.local_eye.reset(token)
 l=2.43
 x0,y0=eye.cubic(f,.301)
 x1,y1=eye.cubic(f,.54)
 x2,y2=eye.cubic(f,.711)
 xe,ye=eye.cubic(f,.986)
 v.curve([(x0,y0+.28*l),(x1,y1-.684*l,x2,y2-.62*l,xe,ye),
   (x2,y2+.46*l,x1,y1+.69*l,x0,y0+.28*l)],eye.NAVY)
 sign=1-2*j
 for u in (.068,.179,.303):
  x,y=eye.cubic(f,u)
  v.curve([(x,y),(x-1.6*sign*l,y+.08*l,x-sign*l*2.09,y+1.46*l),
    (x-1.1*sign*l,y+1.1*l,x+1.13*sign*l,y+.3*l)],eye.NAVY)
 eye._ribbon(v.c,o,13.91 if not j else 12.65,3,1.,.0)
def install():
 old=eye.eye
 if getattr(old,'_sphere370',False):return
 @wraps(old)
 def check(v,t,j,settling=False):
  if not 695.5<t*60.<742.4:return old(v,t,j,settling)
  return draw(v,t,j,FOCUS)
 check._sphere370=True
 eye.eye=check
 saltprint.flowers.cache_clear();saltprint.texture.cache_clear()
