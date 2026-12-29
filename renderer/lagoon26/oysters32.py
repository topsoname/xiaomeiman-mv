"""Three points of light waiting in the bottle. Preserve both tangents
between a point tethered to the rocking water and its existing flight."""
from sill32 import *
from types import SimpleNamespace
from relay import pool
import bay7_moon as glint
from math import degrees,radians
from functools import wraps
oldpath=jar.outpath
ident={3:3,1:4,5:5}
@dataclass(frozen=True)
class Release:
 span:tuple=(.359,.392,.334)
 join:float=.116
 wind:tuple=(11.,19.,15.)
 pressure:tuple=(13.,13.,10.)
 bloom:float=.14
 corn:float=.39
 linger:float=.0
 flare:float=.0
 turn:float=.0
 height:float=.0
 echo:float=.0
 def move(self,**kw):return replace(self,**kw)
a=Release()
motion=[
 a,
 a.move(span=(.341,.403,.351),wind=(12.,2.,21.),pressure=(15.,0.,7.),bloom=.11,corn=.26),
 a.move(span=(.385,.454,.389),wind=(13.,8.,23.),pressure=(11.,23.,6.),bloom=.158,corn=.41),
 a.move(span=(.352,.366,.327),wind=(16.,-12.,18.),pressure=(4.,17.,4.),bloom=.13,corn=.6),
 a.move(span=(.404,.453,.395),wind=(12.,18.,26.),pressure=(14.,12.,14.),bloom=.09,corn=.74),
 a.move(span=(.375,.431,.354),wind=(-7.,4.,20.),pressure=(9.,8.,12.),bloom=.092,corn=.57),
 a.move(span=(.391,.462,.397),wind=(2.,-2.,24.),pressure=(15.,17.,13.),bloom=.117,corn=.42),
 a.move(span=(.369,.416,.353),wind=(19.,12.,20.),pressure=(6.,14.,8.),bloom=.108,corn=.37)]
def spot(t,j,lift=False,lag=0.,rung=0):
 q=jarcamera.camera(t,3)
 if lift:return np.array(oldpath(q,jar.SEND[j],seq[j],lag,j*3+rung,.284+.04*rung))
 return np.asarray(jar.at_water(q,seq[j])[:2])
def knot(t,j,lift=False):
 dx=.000025
 return spot(t,j,lift),(spot(t+dx,j,lift)-spot(t-dx,j,lift))/(2*dx)
@lru_cache(None)
def anchors(j,p):
 start=jar.SEND[j]-p.span[j-3];end=jar.SEND[j]-p.join
 a0,k0=knot(start,j)
 a1,k1=knot(end,j,True)
 return start,end,a0,k0,a1,k1
def arc(t,j,p):
 start,end,a0,k0,a1,k1=anchors(j,p)
 span=end-start
 u=sat((t-start)/span);v=1.-u
 m=(1.+2.*u)*v*v*a0+u*v*v*k0*span+u*u*(3.-2.*u)*a1-u*u*v*k1*span
 amount=16.*u*u*v*v
 return m+amount*np.array([p.wind[j-3],p.pressure[j-3]])
def locate(t,j,p):
 e=jar.SEND[j]
 if t<e-p.span[j-3]:return spot(t,j)
 if t>=e-p.join:return spot(t,j,True)
 return arc(t,j,p)
def level(t,j,p):
 q=jarcamera.camera(t,3)
 x,y=arc(t,j,p)
 return y-local(q.m,t,x)[1]
@lru_cache(None)
def on_water(j,p):
 a,b,*unused=anchors(j,p)
 return brentq(lambda t:level(t,j,p),a,b)
def seed(t,j):
 return 41.*(t-jar.START)*1.1+72*seq[j]
def surf(t,j):
 age=t-jar.SEND[j]
 f=S(age,-.284,-.063)
 return (21.4+9.3*event(age,-.128,.31))*f,f,92.*(t-jar.AT)-40*j
def form(t,j,p):
 e=jar.SEND[j];i=seq[j]
 start,end,*_=anchors(j,p)
 launch=on_water(j,p)
 f=S(t,start,end)
 r,a,ang=surf(t,j)
 radius=jar.LAYOUT[i][2]
 # A slow preparation under the glass, then match its small shape at the neck.
 release=S(t,start+(end-start)*.24,end)
 u=S(t,start+(end-start)*.42,end)
 rad=1.23*radius*(1.-f)+(.91+.09*u)*lerp(21.,r,release)*f
 rad=rad*(1.-p.corn*event(t,start,.88*(end-start))*.331)
 thin=lerp(.83,1.16,release)
 theta=seed(t,j)
 turns=round((seed(end,j)-surf(end,j)[2])/180.)
 rhythm=event(t,start,end-start)
 theta=lerp(theta,ang+turns*180.,f)+p.turn*rhythm
 alpha=lerp(1.,a,u)
 shade=mix(jar.GOLD,P,release)
 z=event(t,launch-.071,.144)*S(t,start,start+.039)*(1.-S(t,end-.035,end))
 rad*=1.+p.bloom*z
 dot=lerp(radius*.178,r*.193,f)
 return rad,thin,theta,alpha,shade,dot,z
