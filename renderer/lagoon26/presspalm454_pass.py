"""Hold a wrist gently, then let the fingers curl away from one another.

Arm, elbow, story clock, five fingertips and camera are shared with the
unfolding that follows. Joint rotations take place before projection.
Use from the image in the water through the first moving arm.
"""
from functools import wraps
import numpy as np
import suncurve as rig
from paper import S,sk,pm
import clasp6_cut as shade
import handlight as pen
from handlight import xy

def widen(a,f):
 # The wrist carrying the fingers on the chest ends up just across
 # the long axis of the stripes. Its mate rests across it.
 phi=f*((11.81+2.29*a.hold) if a.s<0 else (3.12+1.66*a.hold))
 u,v=a.long,a.rad
 a.long=rig.arc(u,v,phi)
 a.rad=rig.arc(v,-u,phi)

def sculpt(a,p,angles,yaw):
 axes=np.column_stack([a.local(d)for d in (a.long,a.rad,a.palm)])
 diff=np.diff(p[1:],axis=1)
 lengths=np.linalg.norm(diff,axis=2,keepdims=True)
 x,y,z=(diff@axes/lengths).transpose(2,0,1)
 lat=np.arcsin(np.clip(z,-1.,1.))+np.deg2rad(angles)
 lon=np.arctan2(y,x)+np.deg2rad(yaw)
 co=np.cos(lat)
 q=np.stack([np.cos(lon)*co,np.sin(lon)*co,np.sin(lat)],axis=-1)@axes.T
 out=p.copy()
 out[1:,1:]=p[1:,:1]+np.cumsum(lengths*q,axis=1)
 return out

def grip(a,pts,f):
 i=a.g.t*60.
 if a.s<0:
  # Foreshorten the index and lift the little finger toward the ring.
  tilt=np.array([[5.7708,12.7386,17.3124],[2.194,1.808,1.496],
                 [2.59,3.91,6.6],[3.14,7.12,11.84]])
  aim=np.array([[1.47,-2.85,-5.41],[.56,-1.21,-2.69],
                [.93,3.06,1.32],[3.4,8.24,10.16]])
  return sculpt(a,pts,f*S(i,12319.,12287.)*tilt,f*aim)
 # The palm turns first. The flexion of each distal joint follows
 # that finger's position relative to the dome of the rear wrist.
 pressure=np.clip(np.array([rig.CLOSE(a.t-.032*d)for d in [1.,2.,.2,2.2]])[:,None],0.,1.)
 angles=np.array([[8.1,28.,42.],[8.6,32.,50.],[7.9,25.1,43.],[13.8,38.,53.]])
 firm=np.array([[7.5,25.3,41.],[11.63,32.2,49.],[8.3,25.5,39.5],[6.7,21.4,28.5]])
 angles=angles+pressure*(firm-angles)
 angles*=np.array([.89,.96,.958,1.])[:,None]
 angles*=np.array([.979,.994,.997,.855])[:,None]
 angles*=np.array([1.014,.988,1.014,.926])[:,None]
 yaw=np.array([[2.48,-3.01,-7.31],[-1.67,-2.54,-1.7],
               [.84,2.8,4.39],[.41,5.53,8.45]])
 # The ring and little finger release last, with no second accent.
 k=f*np.array([S(i,12322.+d,12290.+d)for d in (-4.,.4,2.6,5.9)])[:,None]
 return sculpt(a,pts,k*angles,f*yaw)

def fade(a):
 i=a.g.t*60.
 return S(i,12135.5,12151.)*S(i,12338.,12293.)

def install():
 arm=rig.Arm
 original=arm.fingers
 setup=arm.__init__
 if getattr(original,'_presspalm454',False):return
 @wraps(setup)
 def pose(a,*args,**kwargs):
  setup(a,*args,**kwargs)
  k=fade(a)
  if k>.0:widen(a,k)
 @wraps(original)
 def finger(a):
  q=original(a)
  k=fade(a)
  return grip(a,q,k)if k>.0 else q
 finger._presspalm454=True
 arm.__init__=pose
 arm.fingers=finger
 color()
 taper()
def light(d,v,f):
 if d.arm.s<0 or not d.i:return
 # The joint turns toward the shaded side of the palm at the distal arc.
 grade=S(-d.raw[-1,2]+d.raw[-2,2],4.,14.)*f
 if grade<.01:return
 tip=d.tip;n=d.axis[-1];r=d.r[-1]
 shift=d.side[-1]*.39
 v0=tip+r*.61*n
 e0=tip-(r*2.24)*n
 with v.at():
  v.clipshape(d.path)
  # Keep the indigo lip.
  line=sk.Path()
  pm(pen.INK,1.,2.32).getFillPath(d.path,line)
  v.clipshape(line,True)
  depth=.74
  stops=[.0,.34,.65,.77,.88,1.]
  tone=[.0,.06,.36,.92,.94,1.]
  shade.wash(v,d.path,depth*grade,(e0,v0),stops,tone,0xfffac2ac)
  p=shade.edge(d.path,-(n-shift)*3.2)
  v.clipshape(p,True)
  shade.wash(v,d.path,depth*.86*grade,(e0,v0),[.0,.21,.56,1.],[.0,.58,.78,1.],0xfff6c7af)
def color():
 wrist=shade.clasp
 suit=shade.cloth
 old=pen.Phalanx.lip
 import nautical as dress
 clavicle=dress.pencil
 @wraps(clavicle)
 def shorter(v,p,q,r,h=2.9,*args,**kwargs):
  i=v.t*60
  if h==2.7 and 12135.5<i<12338:
   f=S(i,12135.5,12151.)*S(i,12324.,12295.)
   # Let one edge fade into the base tone near the inner ends.
   if p.real>0:
    # The far mark peeks out only after the knuckle crosses the rib.
    h*=1.-.975*f
    if h<.13:return
    p+=f*(r-p)*.27
    q+=f*(r-q)*.18
   else:
    p+=f*(r-p)*.396
    q+=f*(r-q)*.13
  return clavicle(v,p,q,r,h,*args,**kwargs)
 dress.pencil=shorter
 @wraps(old)
 def lit(d,v):
  if d.i and d.arm.s>0:
   a=fade(d.arm)
   if a>0.:light(d,v,a)
  return old(d,v)
 @wraps(wrist)
 def under(v,pair,amt):
  wrist(v,pair,amt)
  a,b=pair
  k=fade(a.a)*S(a.a.g.t*60.,12305.,12287.)
  if k<.001:return
  w=pen.camera(a.a.wrist)
  with v.at():
   v.clipshape(a.limb.front)
   v.clipshape(b.limb.front,True)
   for d,r in [(1.,.41),(.59,.47),(.32,.42)]:
    c=shade.edge(b.limb.front,d*(-1.81+8.7j))
    shade.wash(v,c,r*k*.7,(w,67.),[.0,.53,.82,1.],[.96,1.,.8,.0],0xffefb599)
 @wraps(suit)
 def underdress(v,F,pair,amt):
  suit(v,F,pair,amt)
  a=pair[0]
  k=fade(a.a)*S(a.a.g.t*60.,12315.,12289.)
  if k<.001:return
  w=a.limb.d[2].points[2]
  with v.at():
   for m in pair:v.clipshape(m.limb.full,True)
   for d,r in [(1.,.42),(.59,.31),(.36,.41)]:
    c=shade.edge(a.limb.front,d*(-3.9+9.73j))
    shade.wash(v,c,r*k,(w,139.),[.0,.46,.77,1.],[1.,1.,.84,.0],0xffebb799)
 shade.cloth=underdress
 shade.clasp=under
 pen.Phalanx.lip=lit
def taper():
 # The fine inner stroke stops closer to the knuckle on the convex hand.
 from handlight import direction,smooth4,lerp,pairwise,INK,SKIN
 before=pen.Phalanx.line
 @wraps(before)
 def run(self,v):
  a=self.arm
  alpha=fade(a)
  if alpha<=0:return before(self,v)
  idx=self.i
  A=self.high;B=self.low
  f=S(a.t,205.3,206.18)
  t=(.133+.058*f)if idx else .577
  delta=alpha*(.108,.175,.126,.16)[idx-1]
  k=lerp(A[0],A[1],t+(.32*f if idx==1 else .0)+delta)
  j=lerp(B[0],B[1],t+delta)
  p=[xy(k),*smooth4(k,*A[1:]),*self.edgetip,*smooth4(*B[1:][::-1],j)]
  v.path(self.path,SKIN)
  brush=1.19
  v.curve(p,INK,brush*2.)
  for H,root in [(A,k),(B,j)]:
   if idx==1 and H is A and f>.756:continue
   r=direction(H[1]-H[0])
   p=root-(10.3+alpha*1.84)*r+(.59*alpha)*r*1j*a.s
   v.curve([xy(p),pairwise(p+.39*(root-p),root-4.11*r+brush*r*1.11j,root+1.18j*r),
    xy(root-1.18j*r),pairwise(root-5.46*r-1.21j*r,p+2.3*r,p)],INK)
 pen.Phalanx.line=run
