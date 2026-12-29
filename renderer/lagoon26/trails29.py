"""Pass three separate loops of wind through the turn. Each loop is a
flexible cubic spline with its own frontal pressure and tip lag."""
from paper import *
import sunblink as cel,crossover as cover
from slantstep import knots,PEN
from functools import lru_cache
import numpy as np
from dataclasses import dataclass
import accordions
@dataclass(frozen=True)
class Wind:
 fall:float=.084
 h2:float=-14.67
 h3:float=8.42
 l2:float=-4.9
 l3:float=9.34
 offset:float=1.
 finer:float=1.
 separation:float=0.
 fringe:float=1.
 twist:float=1.
@lru_cache(None)
def cast(p,q):
 _,a=knots(p,q,.0);_,b=knots(p,q,1.)
 t=np.arange(29)[:,None]/29.
 curve=np.hstack(((1.-t)**3,3.*(1.-t)**2*t,3.*(1.-t)*t*t,t**3))
 def locate(c):
  h=np.vstack([curve@c[i:i+4] for i in range(0,len(c)-1,3)]+[c[-1:]])
  arc=np.r_[.0,np.cumsum(np.linalg.norm(np.diff(h,axis=0),axis=1))]
  return h,arc/arc[-1]
 a,r=locate(a);b,d=locate(b)
 return a,b,(r+d)*.5
def tail(v,x,a,b,rod,pull,frost,y,z,k=.0):
 p,q,r=cast(a,b)
 t=x-frost*r**1.3*sin(pi*x)
 w=t[:,None]
 c=p+(q-p)*w
 base=np.sin(np.pi*t)*np.sin(2.41*r-.205*x)*r**.92
 c+=base[:,None]*np.asarray([z,y])
 # Roll, then straighten the outer hook with a small phase lag.
 c[:,0]+=k*np.sin(np.pi*t)*r**1.78*np.sin(4.3*r)
 u=np.gradient(c,axis=0)
 n=u[:,::-1]*[1.,-1.]
 n/=np.maximum(1.e-5,np.linalg.norm(n,axis=1,keepdims=True))
 wd=np.interp(r,*np.array(rod).T)
 we=np.interp(r,*np.array(pull).T)
 h=(wd+(we-wd)*t)[:,None]
 v.poly(np.vstack((c+n*h,(c-n*h)[::-1])).tolist(),PEN,close=True)
silk=cel.silk
def locks(v,x,a,b,width,height=.0,sway=.0):
 f=scene
 t=x
 if a.startswith('M639 142'):
  tail(v,x,'M639 142 C768 201 764 250 871 261 C924 268 977 224 1035 259 C1074 276 1072 310 1039 331',
   'M641 119 C772 157 829 297 894 264 C949 236 982 225 1034 253 C1077 276 1078 310 1051 327',
   [(0,0),(.12,8),(.454,4.3),(.57,2.83),(.745,5.1),(.836,6.6),(.91,3.02),(.99,.51),(1,0)],
   [(0,0),(.12,9),(.465,6.7),(.62,4.89),(.733,2.2),(.847,6.82),(.97,1.61),(1,0)],f.fall*.88,-14.,10.)
  return
 if a.startswith('M681 158'):
  tail(v,t,'M681 158 C762 211 834 345 941 333 C1009 328 1044 274 1123 322 C1171 354 1124 439 1048 427',
    'M762 218 C833 293 964 409 1035 363 C1078 343 1156 298 1194 330 C1226 349 1200 397 1173 416',
    [(0,0),(.099,17),(.341,6.25),(.547,2.75),(.632,2.),(.72,4.89),(.801,9.12),(.838,8.24),(.899,4.73),(.969,2.47),(1,0)],
    [(0,0),(.128,14),(.429,6.),(.586,6.12),(.744,2.68),(.821,3.13),(.878,8.93),(.916,9.3),(.991,1.19),(1,0)],
    f.fall,f.h2,f.l2,2.8)
  # A tapered extension to the top of the curl folds into the main loop.
  u=f.fringe*(1.-S(x,.092,.647))
  if u>.0001:
   x0=1124.+68.*x; y0=323.+9.*x+f.h2*.6*sin(x*pi)
   with v.at(x0,y0,u,-13.*x):
    v.curve([(-10.,82.),(28.,41.,11.,11.,-8.,-5.),
       (7.,-3.),(17.,7.),(29.,-12.,-5.,-40.,-9.,-44.),
       (37.,-27.,58.,33.,-10.,82.),()],PEN)
  return
 if a.startswith('M803 354'):
  tail(v,t,'M803 354 C914 497 968 339 1161 425 C1209 449 1218 480 1184 494',
    'M802 299 C959 316 991 463 1135 375 C1192 337 1245 377 1217 405',
    [(0,0),(.096,8),(.211,3.45),(.508,4.11),(.675,3.89),(.827,3.21),(.947,4.64),(1,0)],
    [(0,0),(.142,9),(.378,5.41),(.53,3.32),(.736,2.88),(.839,2.15),(.942,5.18),(.965,3.31),(1,0)],
    f.fall*1.46,f.h3,f.l3,4.7)
  return
 if a.startswith('M680 175'):
  tail(v,t,'M680 175 C833 246 1057 329 953 443',
    'M822 307 C996 308 1135 403 1040 449',
    [(0,0),(.15,14),(.668,7.33),(.835,5.07),(1,0)],
    [(0,0),(.18,19),(.566,5.1),(.799,3.33),(1,0)],
    f.fall*.74,-5.,6.,1.1)
  return
 if f.finer<.92 and a.startswith('M187 513'):
  return silk(v,x,a,'M306 339 C223 458 141 562 221 607',[5.,4.21,3.3,0.],3.,1.49)
 if f.finer<.92 and a.startswith('M198 511'):
  return silk(v,x,a,'M304 421 C155 636 240 701 301 666',[3.3,3.,2.25,0.])
 return silk(v,x,a,b,width,height,sway)
def setup(wind):
 global scene
 scene=wind
 cel.silk=locks
 cover.matte.cache_clear()
 accordions.negative.cache_clear()
def install():setup(Wind())
