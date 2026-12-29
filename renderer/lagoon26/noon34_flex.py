"""Let the index roll away from the middle finger before reaching the cap.

V6 GothicSong01, apply after shore32_credit. The fingertip and base follow
the original 3-D animation exactly. Only the in-between joints and the line
where the index uncovers the middle finger change, before the camera lift.
"""
from copy import copy
from functools import wraps
from math import radians,sin,cos
import sunhands as hand
import dayfinger as df
from paper import S,sk

def arc(f,start,peak,finish):
 return S(f,start,peak)*S(f,finish,peak)

def aim(q,r):
 # Re-solve the original two bones around the palm and the new distal
 # direction. Use the same pole and exact lengths as dayfinger.rotate.
 bend=11.8*arc(q.t*60.,714.65,722.52,729.61)
 if bend<.00001:return
 u=q.finger
 a=radians(df.A(u)+.582*getattr(q,'pad',q.drop)+bend)
 b=radians(df.B(u))
 direction=df.vec(cos(a)*cos(b),sin(a)*cos(b),sin(b))
 joint=r.end-df.DIST[2]*direction
 pole=df.vec(-.17-.69*u,-1.,-.03+.267*u+.872*S(u,.317,.0))
 _,_,r.knuckle,r.joint,r.slip=df.bend(*df.REST[:3],r.palm,joint,pole)

def web(path,q):
 # The web gives up contact last. Match the old line and quadratic as
 # cubics at rest. At full opening they share a single cubic split at 1/2.
 c=arc(q.t*60.,714.6,719.96,726.92)
 if c<.0001:return path
 data=list(path)
 if len(data)!=18 or any(data[i][0]!=verb for i,verb in
     ((10,sk.Path.kQuad_Verb),(11,sk.Path.kLine_Verb),
      (12,sk.Path.kQuad_Verb),(13,sk.Path.kCubic_Verb))):return path
 pose=hand.Plate(q.box,431.)
 x=(pose(480.,742.)-pose(450.,742.))/30.
 y=(pose(465.,742.)-pose(465.,712.))/30.
 def carry(z,dx,dy):return z+(x*dx+y*dy)*c
 def pair(z):return z.real,z.imag
 a=[[complex(p.x(),p.y())for p in pts[(0 if i==0 else 1):]]
    for i,(_,pts)in enumerate(data)]
 width=1.08
 mid=carry(a[11][0],1.2,5.6*width)
 knuckle=carry(a[12][0],.7,17.5*width)
 end=carry(a[12][1],.1,18.4*width)
 a[13][0]=carry(a[13][0],-.13,13.8*width)
 a[13][1]=carry(a[13][1],-.1,6.2*width)
 start=a[10][1]
 left=start+(start-a[10][0])*1.1
 right=end+(knuckle-end)*1.3
 u,v,w=(start+left)*.5,(left+right)*.5,(right+end)*.5
 a0,b0=(u+v)*.5,(v+w)*.5
 centre=(a0+b0)*.5
 def mix(z,t):return z+(t-z)*c
 out=sk.Path()
 for i,(verb,_)in enumerate(data):
  if i==11:
   out.cubicTo(*pair(mix((2*start+mid)/3.,u)),
               *pair(mix((start+2*mid)/3.,a0)),*pair(mix(mid,centre)))
   out.cubicTo(*pair(mix((mid+2*knuckle)/3.,b0)),
               *pair(mix((end+2*knuckle)/3.,w)),*pair(end))
   continue
  if i==12:continue
  pts=[n for z in a[i] for n in pair(z)]
  if verb==sk.Path.kMove_Verb:out.moveTo(*pts)
  elif verb==sk.Path.kLine_Verb:out.lineTo(*pts)
  elif verb==sk.Path.kQuad_Verb:out.quadTo(*pts)
  elif verb==sk.Path.kCubic_Verb:out.cubicTo(*pts)
  elif verb==sk.Path.kClose_Verb:out.close()
  else:return path
 return out

def install():
 if getattr(hand.Arm,'_noon34_flex',False):return
 edge=hand.index
 ink=hand.detail
 class Arm(hand.Arm):
  _noon34_flex=True
  def __init__(self,q,j):
   super().__init__(q,j)
   if not j and self.f is not None and 714.65<60.*q.t<729.61:aim(q,self.f)
 @wraps(edge)
 def index(f,q,*args,**kw):
  if not 712.52<q.t*60.<729.61 or args or kw:return edge(f,q,*args,**kw)
  return web(edge(f,q,(.054,.216,17.,-2.,6.)),q)
 @wraps(ink)
 def detail(v,m,q,j,f):
  # Hold only the crease until the contour takes over. Never alter the
  # cached stage or any of the camera, face and hand transformations.
  if not j and 716.<60.*q.t<723.23:
   k=.061*arc(60.*q.t,716.,721.07,723.23)
   q=copy(q)
   q.finger-=k
  return ink(v,m,q,j,f)
 hand.Arm=Arm
 hand.index=index
 hand.detail=detail
