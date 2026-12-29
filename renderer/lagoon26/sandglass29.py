"""Withdrawal measured at the gate. Let the two edges of the image arrive
with continuous screen velocity and reveal the engraved scale near rest.
The centre is always half way between them, nothing is stretched.
"""
from steadicam29 import Track,replace,glide,offset
import steadicam29 as motion
from lumen27 import aureole,ramp,tint,S,WH,L,J,C,D
from dataclasses import dataclass
@dataclass(frozen=True)
class Rail(Track):
    begin:float=185.613
    end:float=186.218
    up:float=.112
    rest:float=.114
    pan:float=.029
    scale:float=-.127
    log:float=.912
    lift:float=10.5
    port:tuple=(185.591,186.196,.136,.121,-.08)
    starboard:tuple=(185.587,186.224,.079,.133,-.283)
    cut:float=34.
    gleam:tuple=(185.928,186.202,186.032,186.207)
    word:tuple=(303.,185.797,186.115,.056,.068)
    softness:float=.773
    angle:float=.319
def edge(u,v,t,l):
    first,last,a,b,k=l
    return u+(v-u)*offset(glide(t,first,last,a,b),k)
def frame(t,p):
    if not 185.587<t<186.238:return motion.ori_dive(t)
    l=edge(-163.,337.,t,p.port)
    h=edge(2097.,949.,t,p.starboard)
    return (h+l)*.5,539.,(h-l)*.5
def barrel(v,t,r):
 if not 185.616<t<186.238:return brand(v,t,r)
 p=motion.settings
 x,y,r=frame(t,p)
 w=r+157.*S(x-r,p.cut,337.)
 gap=w-r
 a,b,l,h=p.gleam
 u=S(t,a,b)
 k=S(t,a-.076,b-.053)
 minor=S(t,l,h)
 if k>.001 and gap>.0:
  with v.at():
   v.disc(.0,.0,w)
   v.disc(.0,.0,r,True)
   ramp(v,-w,-w,2.*w,2.*w,[(-.73*w,-.85*w),(.8*w,.92*w)],
      [tint(J,.274*k),tint(0xff4774be,.137*k),tint(D,.773*k),tint(J,.155*k)],
      [.0,.259,.651,1.])
   with v.at():
    v.disc(.0,.0,w-64.)
    v.dot(.0,.0,w-66.,0xff091639,.71*k)
    v.arc(.0,.0,w-69.,-143.,67.,0xff729ccc,2.11,.893*k)
    v.arc(.0,.0,w-71.,58.,43.,L,2.38,.646*k)
    reveal=S(r,398.,361.)
    v.arc(.0,.0,r+9.,-21.,51.,J,2.27,.753*k*reveal)
    v.arc(.0,.0,r+5.,143.,27.,J,1.45,.675*k*reveal)
 if u>.0 and gap>0:
  with v.at():
   v.disc(.0,.0,r,True)
   a=-14.6*(t-185.957)
   v.dot(.0,.0,w,C,.94*u,3.87)
   if gap>60.:
    v.dot(.0,.0,w-65.,C,u*S(gap,60.,129.),7.71)
   aureole.dial(v,.0,.0,w-12.,a,C,1.28,60,alpha=u,detail=minor)
 v.dot(.0,.0,r,C,.988*S(t,185.668,185.908),5.37)
def setup(p):
 global brand
 motion.setup(p)
 if not globals().get('brand'):
  motion.frame=frame
  brand=aureole.housing
  aureole.housing=barrel
def install():setup(Rail())
