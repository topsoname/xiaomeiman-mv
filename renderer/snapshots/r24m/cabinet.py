"""The photographer in a little glass window. Keep the real camera mounted.
Global clock in seconds. A new drawing under the ring starts at 185.587.
"""
from catchlight import *
from indicate import keys
from dataclasses import replace
from functools import lru_cache
import catchlight
import notice
import kitlook
from cmath import phase
SHRINK=185.587
PIN=186.291
CX,CY=643.,539.
def portrait(t):
 c=t-MARK
 # The whole photograph recedes. Only its subject rises against that travel.
 u=keys(t,((185.591,0.,0.),(185.72,.397,4.703),(185.818,.839,3.839),
         (185.932,1.021,0.),(186.076,1.,0.)))
 drop=keys(t,((186.37,0.,0.),(186.601,91.,919.),(186.821,471.,2011.),(187.112,828.,0.)))
 s=rig(c)
 st=replace(s,x=lerp(s.x,458.,u)-drop*.113,y=lerp(s.y,628.,u)+drop,
            z=s.z*(1.-.484*u),roll=s.roll-.73*u+drop*.006)
 f=Finder(st)
 r=Travel(c)
 q=gesture(f,r,1)
 relax=S(t,185.768,186.063)
 r.y+=22.51*relax
 r.x-=10.93*relax
 dart=S(t,185.982,186.057)
 look=S(t,186.08,186.366)
 low=event(t,185.963,.232)
 pop=event(t,186.18,.246)
 throw=event(t,186.167,.338)
 lag=event(t,186.211,.347)
 q.eye+=complex(-.495*dart+.243*look+.384*S(t,186.36,186.523),-.916*dart+.219*look)
 q.pitch+=6.73*low-14.61*look-7.3*throw
 q.yaw+=4.78*low+6.23*look-3.24*throw+.027*drop
 q.tilt+=4.6*low-8.73*throw+13.27*look-2.67*lag
 q.head+=complex(-6.4*low+4.76*look-11.65*throw,11.8*low-16.61*look-17.58*pop)
 q.bristle+=-3.86*look+4.9*lag+3.48*relax+3.578*low
 q.jaw*=1.-.91*low
 q.jaw+=.384*throw
 q.lids=tuple(min(1.,l-.422*low+.153*pop) for l in q.lids)
 q.neck=.52*q.tilt+6.24
 q.tie=q.head+complex(44.,37.5)*q.s*turn(q.neck)
 return f,r,q
def pinned(f,q):
 x=q.head+notice.pin(q)*q.s*turn(q.tilt)
 from sorrel import STYLE,station
 a=station(q)[1][2]
 return f.setup.world(x),STYLE.radius*q.s*f.setup.z,a+q.tilt+f.setup.roll
def sky(v,t):
 c=t-MARK
 h=S(t,185.637,186.038)
 if h<=0.:return catchlight.weather(v,c)
 dy=keys(t,((186.383,0.,0.),(186.67,87.,812.),(186.992,586.,1112.),(187.22,727.,0.)))
 v.all(L)
 v.dot(1384.-609.*h,393.+27.*h+dy,662.-419.*h,P)
 with v.at(-647.,175.+372.*h+dy,1.458):
  shorefocus.seaside(v,c+2.687)
 cloud(v,2164.-24.*(c+2.687)-1191.*h,140.-97.*h+dy,500.-341.*h,C)
def exposure(v,t):
 sky(v,t)
 f,r,q=portrait(t)
 with f.setup.window(v):
  from shorepaw import mount,contact
  shoulder=mount(q,f,r)
  shoulder.draw(v)
  prop(v,f,r.down,-88.671-33.*r.t+111.*S(r.t,1.066,1.478),1.-.907*event(t,185.608,.305))
  contact(v,shoulder)
  with v.at():
   v.clipshape(f.mask,True)
   if t<PIN:
    notice.head(v,q)
   else:
    with v.at(*xy(q.head),q.s,q.tilt):
     kitlook.face(v,q.age,q.yaw,q.pitch,q.jaw,q.lids,q.eye,q.blush,notice.fan(q),soft=True)
def sign(v,t):
 c=t-MARK
 h=S(t,185.615,185.697)
 if h<1.:
  if h:v.c.saveLayerAlpha(None,round(255.*(1.-h)))
  marks(v,c)
  chime(v,c)
  if h:v.c.restore()
 y=1.-S(t,185.729,185.769)
 if y>0.:
  v.sing('keep',350.,315.,125,N,'m700',1.19,0,2,how='rise',lead=(.137,.149),amplitude=.648,a=y)
  v.sing('keep',394.,547.,178,N,'m900',1.15,2,4,how='hit',lead=(.146,.189),a=y)
