"""A single meniscus gathers without leaving her lash. Its blue, white
and warm reflection echo the droplet on the return to the photograph.
Apply after daydew26 and before the shutter samples.
"""
from paper import *
from dataclasses import replace
from relay import pool
from softstop26 import e
import acting_eyes as ae
import motion_eyes as me
import motion, accordions, crossover, daydew26
pick=2

def gather(c,t):
 if not pick or not (11388.46<t*60.<11470.):return daydew26.gather(c,t)

def glass(v,t,side,l):
 f=t*60.
 u=S(f,11389.76 if side else 11394.3,11407.3 if side else 11414.5)
 if not u:return
 mass=.732*S(f,11390.6,11417.2)+.268*S(f,11409.41,11434.38)
 mass+=.026*e(f,11410.,11424.,11431.)-.021*e(f,11430.,11437.,11455.)
 cone=e(f,11404.6,11419.6,11436.9)
 t0=.256+.046*mass+.008*cone if side else .281+.044*mass
 t0+=.011*cone-.024*S(f,11425.,11448.)
 broad=.736+.264*u
 ws=(.185+.043*mass)*broad
 we=(.215+.119*mass)*broad
 if not side:
  ws*=.804
  we*=.767
  u*=.729
 def at(x,y):
  width=(we+ws)*.5+x*(we-ws)*.5
  return complex(*ae.cubic(l,t0+x*width))+(.19+y)*1j
 def path(a):return [(z.real,z.imag)for z in a]
 h=(2.+5.25*mass)*u*(1. if side else .646)
 def lift(x):
  return h*(1.-x*x)*(.62+.206*cos(x*5.-.36))
 def down(x):
  roll=(1.-x*x)
  lake=.84*h*roll*(.739+.29*cos(x*4.2-.4))
  if not side:return lake
  d=.73*mass+.27*u
  a=abs(x-.012-.074*mass)/(.431+.025*cone)
  bell=max(.0,1.-.372*a*a/(1.+a*a))**.87/(1.+a**5)**1.17
  k=1.057 if pick==1 else 1.084 if pick==2 else 1.039
  return lake+14.51*d*roll**1.142*bell*k
 xs=[i/54. for i in range(-54,55)]
 up=[at(x,-lift(x))for x in xs]
 lo=[at(x,down(x))for x in xs]
 lens=polygon(path(up+lo[::-1]));lens.close()
 if side:
  with v.at(.54,1.2+2.07*mass):
   v.path(lens,0xffb45544,a=.224*u)
 v.path(lens,0xff5685d1 if pick==1 else 0xff598cce if pick==2 else 0xff4a76bd,0.,u)
 with v.at():
  v.clipshape(lens)
  def shelf(p):
   z=path([at(x,down(x)*p+(.246+.65*cos(5.15*x-1.14))*mass) for x in xs])
   return z+[(a,b+42.)for a,b in z[::-1]]
  v.poly(shelf(.376),0xffb5dcfa,0,u,True)
  v.poly(shelf(.647),0xffeaf6fb,0,u,True)
  if side:v.poly(path([at(i/54.,down(i/54.)*.87-.62) for i in range(-15,21)]),WH,2.1,u)
 v.poly(path(up[8:-12]),0xff446aca,1.43*u,.93*u)
 v.poly(path(lo[7:74]),0xffd2edfc,1.44*u,u)
 v.poly(path(lo[41:68]),WH,1.69*u,u)
 if side:
  if pick==1:v.poly(path(lo[6:87]),0xff2b5497,1.912*u,.88*u)
  else:
   # Taper the underdrawing over both pinning points. No blunt line end.
   def lip(x):return u*(1.12 if pick==2 else 1.33)*S(x,-.984,-.468)*(1.-S(x,.463,.959))
   v.poly(path([at(x,down(x)+lip(x))for x in xs]+[at(x,down(x)-lip(x)*.842)for x in xs[::-1]]),
          0xff2b5497,0.,.92*u,True)
  a,b=at(.36+.082*cone,-.29*h),at(.628+.091*cone,-.129*h)
  p=at(-.397+.13*cone,-.215*h if pick==1 else -.091*h)
  v.line(a.real,a.imag,b.real,b.imag,WH,(1.61+.69*cone)*u,u)
  o=at(.084+.145*cone,.121*down(0.))
  with v.at(o.real,o.imag,u,-40.):
   v.oval(0.,0.,6.11+4.94*cone,3.86+.848*cone,WH,u)
  v.dot(p.real,p.imag,1.1+1.08*mass,WH,u)
  pool(v,o.real,o.imag,7.1,6.65,WH,.325*cone*u)
 else:
  z=at(-.12+.20*cone,.2)
  with v.at(z.real,z.imag,1.,-8.):
   v.oval(.0,.0,6.1+4.77*cone,1.44+.69*cone,WH,u)

def moon(c,n,t,side,E,model,q,lower,close):
 f=t*60.
 old=daydew26.shine
 if not pick or n!='tear' or not(11388.46<f<11470.):
  return old(c,n,t,side,E,model,q,lower,close)
 w=S(f,11389.,11410.)
 bend=6.8*w
 l=lower
 lower=l[:3]+(l[3]+bend*.78,l[4],l[5]+bend,)+l[6:]
 h=e(f,11402.,11423.,11440.)
 spot=list(model.spots)
 x,y,r,v,th=spot[-1]
 s=.092 if pick==1 else .128
 spot[-1]=(x-1.3*w,y-1.14*w,r*(1.-s*w),v*(1.-.315*w),th-2.14*h)
 old(c,n,t,side,E,replace(model,spots=tuple(spot)),q,lower,close)
 glass(Paper(c,t),t,side,lower)

def install():
 me._tear=gather
 ae.aperture=moon
 motion._rig.cache_clear()
 accordions.negative.cache_clear()
 crossover.matte.cache_clear()
