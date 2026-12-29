"""Turn the flukes on the same peduncle that throws off the last bead of water.

Only the live breach is changed. The airborne whale and the photograph of
the calf keep their own drawings, times and palettes. The direction of pitch
is inspired by Fish et al., Passive cambering and flexible propulsors (2006).
For the stylized three-quarter view we retain a fraction of the physical bend.
"""
from copy import copy
from math import atan2,cos,sin
import numpy as np
from paper import S
from voyage_whale import Whale,beta,pathxy,rotation

BEGIN=166.756
END=169.697

def axle(m):
 p=np.array([m.x[-1],m.y[-1],m.z[-1]])
 phase=m.clock*2.13
 slope=m.dy[-1]/(m.x[-1]-m.x[-2])+.06-.088*cos(phase+1.74)
 roll=1.0-.23*cos(phase*.8)
 vec=np.array([1.,slope,m.dz[-1]/(m.x[-1]-m.x[-2])])
 vec/=np.linalg.norm(vec)
 side=np.array([.0,-sin(roll),cos(roll)])
 axle=side-np.dot(vec,side)*vec
 axle/=np.linalg.norm(axle)
 norm=np.cross(axle,vec)
 return p,np.array([vec,axle,norm])

def flex(m,centre,R):
 # Finish the wet stroke with exactly the original release points.
 t=m.v.t
 if t<=167.435:return m.proj
 natural=-.378*cos(m.clock*2.13+1.784)
 current=atan2(R[0,1],R[0,0])
 settle=S(t,167.435,167.951)*(1.-.63*S(t,168.145,168.971))
 angle=.281*settle*(natural-current)
 # A shallow turn under the flexible chord. The two tips trail the
 # crest by different amounts as the shoulder rolls out of the water.
 turn=.073*S(t,167.445,167.965)*(1.-S(t,168.098,168.64))
 turn*=1.-1.66*S(t,168.04,168.568)
 swivel=rotation(0,0,turn*180./np.pi)
 def project(xyz):
  q=(np.asarray(xyz).reshape(-1,3)-centre)@R.T
  x,b,d=q.T
  a=angle*(1.-.178*np.minimum(1.,(b/175.)**2))
  # Constant curvature for the first 46 units of chord, straight aft.
  s=np.clip(x,0.,46.)
  g=s*(a/46.)
  cx=np.sinc(g/np.pi)
  cy=np.sinc(.5*g/np.pi)**2*.5*g
  span=np.maximum(0.,x-46.)
  tx=x+s*(cx-1.)+span*(np.cos(g)-1.)-np.sin(g)*d
  tz=s*cy+span*np.sin(g)+d*np.cos(g)
  points=np.stack([tx,b,tz],axis=1)@R
  return m.proj(centre+points@swivel.T)
 return project

def unit(v):
 return v/max(1.e-6,np.linalg.norm(v))
def cubic(a,b,c,d,n):
 return beta([a,b,c,d],np.linspace(0.,1.,n))
def lead(base,foil,k,l,amount):
 # Join surfaces with a common tangent on both sides of the saddle.
 t0=unit(base[-1]-base[-3]);t1=unit(foil[k+1]-foil[k-1])
 a=base[-1]
 bridge=cubic(a,a+l*t0,foil[k]-amount*t1,foil[k],k+1)
 return np.r_[bridge[:-1],foil[k:]]

def pose(m):
 loc,R=axle(m)
 project=flex(m,loc,R)
 size=m.scale
 hi,lo=m.upper[:-7],m.lower[:-7]
 v=m.v
 def lobe(side,st):
  turn=R.copy()
  turn[1]*=side
  def xy(ctrl):return project(loc+np.asarray(ctrl)@turn)
  thick=.81 if side<0 else 0.
  arc=beta([(0.,0.,0.),(28.,55.,-8.),(-4.,99.+11.*thick,-9.),(164.,175.,9.)],np.linspace(0.,1.,85))
  notch=beta([(164.,175.,9.),(131.+5.*thick,105.-4.*thick,22.),(117.,54.,15.),(58.,0.,0.)],np.linspace(0.,1.,85))
  arc[:,0]-=18.;notch[:,0]-=18.
  sill=36.1 if side>0 else 31.5
  radius=21.7 if side>0 else 22.4
  return lead(st,xy(arc),33,sill*size,radius*size),xy(notch)[::-1]
 top,upper=lobe(1,hi)
 base,lower=lobe(-1,lo)

 q=copy(m)
 q.upper=np.r_[hi[:-1],top,upper[-2::-1]]
 q.lower=np.r_[lo[:-1],base,lower[-2::-1]]
 q.outline=pathxy(np.r_[q.upper,q.lower[::-1]],True)
 q.tail=lambda:None
 def lining():
  m.abdomen()
  behind=7
  w=np.clip((m.stations+497.)/821.,0.,1.)
  band=np.clip((.20+.30*np.sin(np.pi*w*1.3)+.10*np.sin(np.pi*w*2)).clip(0.,1.),m.top,m.bottom)
  back=m.surface(band)[:len(hi)+m.start]
  deep=m.surface((m.bottom*2.+band)/3.)[:len(hi)+m.start]
  # Extend the ivory stripe two sections under the new fill. Both
  # lobes share the same contour as the back and the lower edge.
  H=hi[-behind:-1]
  B=lo[-behind:-1]
  body=pathxy(np.r_[H,top,upper[-2::-1],lower[1:],base[-2::-1],B[::-1],
                 deep[-behind][None],back[-behind][None]],True)
  v.path(body,m.mid)
  split=lead(hi,.455*lower+.545*base,48,43.*size,34.*size)
  flush=lead(back,base,40,40.*size,36.*size)
  shade=lead(deep,base,39,41.*size,29.*size)
  v.path(pathxy(np.r_[hi[-behind-2:-1],split,flush[::-1],back[-2:-behind-3:-1]],True),m.bright)
  v.path(pathxy(np.r_[B,base[:40],shade[39::-1],deep[-2:-behind-1:-1]],True),m.low,.0,.45)
  # Shade the far lobe with its upper-surface bend.
  split=.52*upper+.48*top
  start=upper[0]
  crease=unit(.5*(upper[13]+lower[13])-start)
  tip=upper[0]-12.*size*crease
  split=lead(np.array([start,start,tip]),split,35,25.*size,27.*size)
  v.path(pathxy(np.r_[upper,split[::-1]],True),m.low)
  r=start;d=crease
  n=np.array([-d[1],d[0]])*m.stroke*.459
  v.path(pathxy(np.array([r-n,r+n,r-18.*d*size]),True),m.ink)
 q.abdomen=lining
 return q

def brush(q):
 # A dense polyline leaves little bright ticks in Skia at near-vertical
 # turns. Trace the same sampled lobes in tangent-continuous cubic spans
 # for the ink pass only. Keep each tip, notch and saddle an exact knot.
 v=q.v
 edge=pathxy(np.array([q.upper[-1]]))
 def arc(points):
  der=np.gradient(points,axis=0,edge_order=2)
  lo=points+der*(7./3.)
  hi=points-der*(7./3.)
  knots=np.c_[lo[:-1:7],hi[7::7],points[7::7]]
  for span in knots.tolist():edge.cubicTo(*span)
 arc(q.upper[-1:-86:-1])
 arc(q.upper[-85:-170:-1])
 for point in np.r_[q.upper[-170::-1],q.lower[:-168]].tolist():edge.lineTo(*point)
 arc(q.lower[-169:-84])
 arc(q.lower[-85:])
 count=len(q.upper)+len(q.lower)
 ink,stroke=q.ink,q.stroke
 def trace(p,c,sw=0,a=1.):
  if c==ink and sw==stroke and p.countPoints()==count:p=edge
  return v.path(p,c,sw,a)
 # Local to this drawing. No change to Paper or the view of the spray.
 q.v=copy(v)
 q.v.path=trace
 return q

def install():
 if getattr(Whale,'_shore15',False):return
 draw=Whale.draw
 def surface(m):
  if type(m) is not Whale or not BEGIN<m.v.t<END:return draw(m)
  draw(brush(pose(m)))
  return m
 Whale.draw=surface
 Whale._shore15=True
