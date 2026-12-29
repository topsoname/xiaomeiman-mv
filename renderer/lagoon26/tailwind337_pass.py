"""A laugh reaches two tied ends through cloth; drive it with the real knot."""
from functools import lru_cache
import numpy as np
import glee as scene
import hankie as h
import isle6_cat as cat

start=6709.35
stop=6809.
K=64
s=np.linspace(.0,1.,K+1)
def ease(s):
 u=np.clip(s,.0,1.)
 return u*u*(3.-2.*u)
def bernstein(s):
 b=1.-s
 return np.array([b**3,3.*b*b*s,3.*s*s*b,s**3]).T
BS=bernstein(s[0:K//2+1]*2.)
# From hankie.tails. The tips, fork and crease still respond to the base breeze.
def points(*xy):
 z=np.array([p for row in xy for p in row])
 return z[::2]+1j*z[1::2]
def paths(c):
 a=c.wind;r=c.rise;b=c.lag;g=c.tip
 lower=points((7.,4.),(49.,51.+6.*b,69.,58.+21.*b,113.,59.+26.*b),
     (178.,64.+34.*b,207.,29.+23.*g,256.,69.+41.*g),
     (211.,57.+41.*g,191.,95.+41.*g,140.,104.+35.*g),
     (74.,115.+38.*b,40.,68.+6.*b,7.,15.))
 upper=points((13.,-12.),(56.,-9.+4.*r,72.,-22.+11.*r,121.,-42.+24.*r),
     (172.,-62.+25.*r,215.,-62.+34.*a,247.,-22.+51.*a),
     (197.,-37.+43.*a,171.,-6.+39.*a,121.,6.+29.*a),
     (76.,19.+21.*r,57.,14.+14.*r,15.,14.))
 fold=points((17.,22.),(54.,57.,64.,65.+18.*b,106.,74.+25.*b),
     (65.,59.+17.*b,50.,44.,34.,23.))
 return upper,lower,fold
def sample(z):return np.r_[BS@z[:4],(BS@z[3:7])[1:]]
def screen(z,c):return (z.real*c.length+1j*z.imag*c.width)*h.turn(c.angle)*scene.MAIN.size
def unscreen(z,c):
 p=z*h.turn(-c.angle)/scene.MAIN.size
 return p.real/c.length+1j*p.imag/c.width
def anchor(u):
 o=scene.MAIN
 return o.head(u)+o.size*cat.kerchief(cat.glance(o,u),u).root
@lru_cache(maxsize=1)
def track():
 f=np.linspace(6665.,6810.,1161)
 p=np.array([anchor(x/60.-scene.ZERO) for x in f])
 # Isolate the nod from the sharp entrance in the preceding cut.
 p=np.r_[0j,(np.diff(p)*ease((f[1:]-6709.)/5.)).cumsum()]
 l=np.arange(-32,33)
 kernel=np.exp(-.5*np.square(l/16.8))
 return f,np.convolve(np.pad(p,(32,32),mode='edge'),kernel/kernel.sum(),mode='valid')
def driver(f,a):
 # Two propagation times, one decaying (opposite) return.
 up,lo,lag,back,ret,strength=.162,.219,-.31,.365,.217,.811
 tip=(lo if a else up)
 weight=ease((s-.097)/.279)*(1.-lag*(s-.45))
 delay=np.r_[0.,(.5*(weight[:-1]+weight[1:])/K).cumsum()]
 weight/=delay[-1];delay/=delay[-1]
 pos=f-60.*tip*delay
 k,p=track()
 def dy(t):
  return np.interp(t-1.12,k,p)-np.interp(t+1.12,k,p)
 follow=dy(pos)-back*dy(pos-ret*60.)
 return follow*(weight*tip*60./2.24)*strength*h.S(f,start,start+6.)*h.S(stop-f,0.,18.)
def twist(f,a,mid):
 vec=driver(f,a)
 tilt=mid[-1]-mid[0]
 angle=(vec*tilt.conjugate()/abs(tilt)).imag
 return angle/abs(tilt)
def sail(c,f,a,path,fold):
 e=screen(sample(path),c);d=screen(sample(path[::-1]),c)
 m=(e+d)*.5
 # Integrate the rotated spine, then carry both edges by the local frame.
 theta=twist(f,a,m)
 shift=np.r_[.0,(np.diff(m)*np.expm1(1j*(theta[1:]+theta[:-1])*.5)).cumsum()]
 factor=np.expm1(1j*theta)
 x=shift+m
 left=x+(e-m)*(factor+1.)
 right=x+(d-m)*(factor+1.)
 y=None
 if a:
  z=screen(fold,c)
  # Place the crease in the cloth coordinate of the nearest station.
  # Use distance along the local run to keep the seam continuous.
  r=np.interp(fold.real,unscreen(m,c).real,s)
  pick=lambda d: np.interp(r,s,d)
  y=unscreen(z+pick(shift)+(z-pick(m))*pick(factor),c)
 return (left,right),y
def geometry(c,f):
 up,lo,fold=paths(c)
 u,_=sail(c,f,0,up,fold)
 l,y=sail(c,f,1,lo,fold)
 return u,l,y
def flat(z):
 return np.vstack((z.real,z.imag)).T.reshape(-1).tolist()
# Project the two centreline arcs back onto the original four cubics.
# At zero drive this recovers the identical degree, segmentation & AA.
Q=np.linalg.pinv(BS[:,1:3])
ends=BS[:,::3]
def segments(q):
 u=q[np.arange(0,K,K//2)[:,None]+np.arange(K//2+1)]
 p=(Q@(u.T-ends@u[:,::(K//2)].T)).T
 return np.column_stack((p,u[:,-1]))
def edge(vec,c):
 p=unscreen(vec[0],c);q=unscreen(vec[1][::-1],c)
 return h.shape(h.xy(p[0]),*(flat(z) for z in np.vstack((segments(p),segments(q)))),())
def paint(v,c):
 f=v.t*60.
 if f<=start or f>=stop:return original(v,c)
 u,l,y=geometry(c,f)
 with v.at(*h.xy(c.root),c.length,c.angle,c.width):
  lo=edge(l,c);up=edge(u,c)
  h.edge(v,lo,c.hue,7.38)
  h.edge(v,up,c.hue,7.53)
  with v.at():
   v.clipshape(lo)
   v.curve([h.xy(y[0]),flat(y[1:4]),flat(y[4:])],h.INK)
original=scene.tails
def install():
 if scene.tails is original:scene.tails=paint
