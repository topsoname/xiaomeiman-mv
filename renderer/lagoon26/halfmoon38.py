"""A few low, broken wave shoulders viewed through the two bents of the pier.
The swells and their phase come from the night-light solve. Narrow projections
are integrated across each meniscus to avoid single-pixel stripes and pings.
"""
from paper import *
import wharf,mooring38
from relay import pool,tint
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Eddy:
 stroke:float=1.16
 lift:float=.8
 bright:float=1.19
 shadow:float=.48
 def set(self,**kw):return replace(self,**kw)
bay=Eddy()
swells=((3140.,21.3,1.541,-.57),(1570.,11.8,1.16,.39),(1029.,6.77,2.127,2.41),
    (3723.,11.1,-.685,1.271),(2200.,6.913,-2.417,2.24),(826.,1.11,1.37,-.328))
# Long and short receding facets. Width and X are in world units.
creases=((-5680,1990,490),(-5330,4420,955),(-4594,3700,447),(-4153,1280,362),
 (-3865,2640,460),(-3530,1090,366),(-3272,1890,540),(-3130,2040,240),
 (-3008,487,315),(-2632,950,264),(-2465,2550,293),(-2269,3039,752),
 (-2060,1703,391),(-1790,837,274),(-1662,882,434),(-1422,1765,469),
 (-1263,228,308),(-1104,1092,583),(-805,1597,259),(-610,1123,370),
 (-573,453,256),(-421,1820,442),(-331,1094,403),(-175,241,581))
def water(x,z,t):
 y=dx=dz=.0
 for w,h,b,q in swells:
  k=2.*pi/w
  kx,kz=k*cos(b),k*sin(b)
  phase=x*kx+z*kz-sqrt(9810.*k)*t+q
  slope=h*cos(phase)
  y+=h*sin(phase);dx+=slope*kx;dz+=slope*kz
 return y,dx,dz
def current(v,cam,a,style):
 t=(v.t*60.-9805.)/60.
 row=mooring38.sample(v.t)[0]
 mx,my,mz=map(float,row[4:7])
 cx,cy,cf=cam
 q=wharf.Seat(cam,True)
 xy=q.uv
 # Very soft reflected sky; no stripe right behind the hands or the kitten.
 x,y=xy(808.,1702.,-3590.)
 pool(v,x,y,943.,338.,0xff6ea2d2,.091*a*style.lift)
 x,y=xy(810.,1702.,-900.)
 pool(v,x,y,969.,345.,0xff0b193e,.31*a*style.shadow)
 for i,(z,u,width)in enumerate(creases):
  x=u-69.*t+37.*sin(1.26*t-2.03*i)
  h,dx,dz=water(x,z,t)
  wy=1702.+h*.618
  X,Y=xy(x,wy,z)
  e=S(X,-94.,213.)*(1.-S(X,1520.,1960.))
  if e<.004:continue
  d1,d2,d3=x-cx,wy-cy,z-cf
  inv=1./sqrt(d1*d1+d2*d2+d3*d3)
  d1*=inv;d2*=inv;d3*=inv
  k=(d1*dx-d2+d3*dz)*2./(1.+dx*dx+dz*dz)
  co=(d1-dx*k)*mx+(d2+k)*my+(d3-k*dz)*mz
  shine=exp(-23.*max(.0,1.-co))
  edge=S(-k,.079,.55)
  b=.41*sc(.36+.48*sin(i*2.61+2.*t))+.59*S(-dz,-.083,.073)
  w=(.581+.47*b)*width/(1.-z/cf)
  # Leave air where the dangling toes cross the lowest wave might read as ground.
  feet=S(Y,1261.,1387.)*(1.-S(Y,1522.,1612.))
  pocket=1.-S(abs(X-310.)-.482*w,145.,410.)
  e*=1.-(.251+.725*feet)*pocket
  ink=0xff5b88be if i%4 else 0xff0e2145
  alpha=(.105+.172*b)*a*style.stroke*e*edge
  wet=shine*edge*a*style.bright*e
  if i%4:ink=mix(ink,0xffa7d8ef,shine)
  if i%4:alpha+=.57*wet
  if alpha<.002:continue
  s=(5.+8.*b)/(1.-z/cf)
  # A wide brush, nearly straight at its crest; never a dotted specular train.
  with v.at(X,Y,w,0.,s):
   v.curve([(-.582,.29),(-.38,-.12,-.21,-.44,.053,-.43),(.316,-.34,.39,.18,.582,.37),
           (.227,.216,.045,.226,-.111,.289),(-.355,.41,-.378,.29,-.582,.29),()],ink,a=alpha)
  if wet>.003:pool(v,X,Y,.62*w,1.91*s,0xffafdcff,.249*wet)
def install():
 if getattr(wharf.calves,'_inlet',False):return
 old=wharf.calves
 def wave(v,cam,scene,t,edge=5.2,window=wharf.WINDOW):
  if scene=='dusk' and bay and mooring38.is_night(v):
   k=v.t*60.
   a=S(k,9768.1,9797.1)*(1.-S(k,9946.,9969.2))
   if a>.0001:current(v,cam,a,bay)
  old(v,cam,scene,t,edge,window)
 wave._inlet=True
 wharf.calves=wave
