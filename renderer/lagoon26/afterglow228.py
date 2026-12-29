"""Gold from the last wave. Roughness carries the moving caustic very
softly across the shadow side of the palm. Same slow clock as the sea."""
import numpy as np
from paper import S,sk,sat
import lead6_tide as tide,shore22_scene as sea
import stormpetrel34 as rail
from functools import lru_cache
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from indicate import xy
from kindwind import WIND
def glimmer(t,side):
 _,_,_,_,h,sy,r,_,_=rail.locate(t)
 span=np.sqrt(max(.01,r*r-(h-sy)**2))
 # Last broad highlight band, in the lower half of the camera.
 d=np.linspace(129.,204.,4)[:,None]
 x=side*span*np.linspace(.48,.93,11)[None]
 u=(t-206.)*.711-tide.phase(t)
 a=sea.angle(x,d,u)
 gust=np.interp(x,sea.KNOTS,[WIND(t-.135-.00067*z-.00063*14.)for z in sea.KNOTS])
 energy=a*(.506+.663*gust)*(1.-sea.smooth(abs(x),.63*span,1.21*span))
 end=1.-.61*S(t,212.812,214.186)
 return float(energy.mean())*end
@lru_cache(1)
def trace():
 f=np.arange(12432.,12858.,2.)
 x=np.array([[glimmer(t/60.,s)for s in(-1,1)]for t in f])
 q=gaussian_filter1d(x,3.86,axis=0,mode='nearest')
 return CubicSpline(f,q)
def passby(ink):
 a=ink.a;n=a.g.t*60.
 old=float(trace()(n)[int(a.s>0)])
 from afterlight228 import key
 k=S(old,.055,.26) if key in ('K','L','M') else S(old,.067,.597)
 above=S(a.palm[2],.588,.721)
 return old,k,above
def softlight(ink,c):
 raw,k,h=passby(ink)
 tip,digit,rim,arm,base=c
 return (tip*(.72+.31*h+.21*k),digit*(.72+.157*k+.33*h),rim*(.89+.09*h+.08*k),
  arm*(.85+.168*h+.036*k),base*(.65+.52*k+.21*h))
def bounce(v,ink,k,A,B):
 if A<=.0001:return
 from afterlight228 import flush,gradient,pen
 raw,r,h=passby(ink)
 a=ink.a
 heel=pen.camera(a.at(34.,-32.,5.))
 center=pen.camera(a.at(61.,-15.,5.))
 z=pen.camera(a.at(54.-76.*r,-11.-3.*r,3.))
 w=pen.camera(a.wrist);e=pen.camera(a.elbow)
 u=pen.direction(w-e);cent=heel*.55+z*.45
 # Lay a warm wash along the heel, with one taper returning towards
 # the elbow. Preserve a narrow shadow line under the hand.
 with v.at():
  p=sk.Path(ink.full)
  p.offset(*xy(complex(-3.4*a.s,-(8.+r*11.))))
  v.clipshape(p,True)
  flush(v,cent,96.+74.*r,[(0.,0xffffb459,.78),(.25,0xffffc664,.71),
    (.6,0xffffd57e,.48),(1.,0xfff6af61,.0)],k*A*(.33+.67*r))
  if B:
   p.offset(*xy(complex(.0,3.3+3.5*r)))
   v.clipshape(p)
   flush(v,z,107.+59.*r,[(0.,0xfffff6ae,.81),(.39,0xffffefa2,.67),(.78,0xffffdf9b,.24),(1.,0xffffdc8c,.0)],k*B*r)
