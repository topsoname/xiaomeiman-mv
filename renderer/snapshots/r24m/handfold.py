"""Right palm on the sternum, left hand across it. A pair of elastic
contacts is released from the outside in. Points are in 3-D cel space.
"""
from paper import *
from stagebody import vec,local,project,Rxyz,Bone,bend
from indicate import xy,turn
from acting_curves import Curve as K
import softair as sa
from dataclasses import dataclass
from cmath import phase

# Thumb and four rows from the index to the little finger. The metacarpals
# are arched across the back of each hand. A fingertip is the centre of its
# last pad, a nail's breadth behind the outline.
REAR=(
 ((499.,977.,157.),(534.,930.,146.),(567.,904.,131.),(588.3,885.1,124.)),
 ((555.,937.,171.),(615.,901.,162.),(647.,889.,146.),(680.,893.,131.)),
 ((583.,950.,180.),(643.,917.,171.),(672.,910.,153.),(702.,917.1,131.)),
 ((608.,972.,178.),(661.,938.,165.),(688.,933.,145.),(710.,936.1,128.)),
 ((627.,993.,166.),(668.,967.,154.),(688.,959.,140.),(704.,955.35,125.)))
FRONT=(
 ((663.,1052.,218.),(665.,1012.,192.),(673.,983.,161.),(680.,959.,126.)),
 ((639.,1013.,238.),(579.,984.,234.),(544.,974.,217.),(520.,973.,195.)),
 ((621.,1037.,249.),(558.,1006.,245.),(522.,996.,225.),(498.,994.,197.)),
 ((597.,1062.,246.),(545.,1031.,242.),(517.,1020.,224.),(496.,1015.,196.)),
 ((575.,1085.,235.),(540.,1058.,229.),(523.,1051.,213.),(506.,1042.,192.)))
def native(coords):return np.array([local(*q)for q in coords])
F0=np.array([[native(row)for row in g]for g in(REAR,FRONT)])
ARM0=np.array([native(row)for row in(
 ((257.,853.,-42.),(219.,1474.,109.),(487.,1092.,210.)),
 ((909.,859.,-38.),(909.,1483.,111.),(666.,1162.,261.)))])
BRIDGE=local(581.,1024.,210.)
HEART=local(576.,957.,128.)
PRESS=K(202.211,.16,202.67,.199,202.823,.279,203.068,.163,203.176,.184,
 203.556,.94,203.643,.971,203.82,.81,204.037,.731,204.402,.894,
 204.78,.68,205.032,.429,205.331,.255,205.529,.083,205.715,-.114,205.882,-.24)
PALM=K(202.16,-.37,202.579,-.118,202.782,.0,203.063,-.057,203.296,.161,
      203.632,1.,203.778,.924,204.055,.732,204.426,.923,204.61,.861,
      205.047,.428,205.293,.302,205.653,-.118,205.818,.365,206.074,.88)
LIFT=K(205.233,0.,205.533,.051,205.71,.271,205.842,.729,206.05,1.)
OPEN=K(205.076,.0,205.341,.123,205.533,.441,205.682,.92,205.852,.986)

def vec2(v):return complex(*project(v))
def length(v):return np.linalg.norm(v,axis=-1)
def rot(u,a):
 u=u/np.linalg.norm(u)
 x,y,z=u
 r=radians(a)
 return np.eye(3)*cos(r)+(1.-cos(r))*np.outer(u,u)+sin(r)*np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
def rear(g):
 t=g.t
 b=PALM(t)
 k=PRESS(t)
 h=sa.pressure(t)
 w=OPEN(t)
 lift=LIFT(t)
 # Position the lower hand before placing the upper hand on its back.
 p=g.rib(HEART)+vec(8.*b-3.71*k-21.*w-71.*lift,
        -28.*b+2.24*h-8.21*g.arms+13.6*w-58.*lift,
        12.2*g.chest-3.4*k+1.8*h+15.8*w+61.*lift)
 return Bone(HEART,g.rib.r@Rxyz(-3.41*b+1.78*k,2.04*b-7.6*w,-4.43*b+3.9*w),p)
def near(g,right):
 t=g.t
 b=PALM(t-.058)
 k=PRESS(t-.047)
 w=OPEN(t)
 a=LIFT(t)
 e=event(t,205.388,.34)
 # The hand slides only over the other hand, then breaks contact to
 # make room for the foreleg. The curve is continuous through release.
 v=vec(-4.32*k-10.2*b-13.*w-16.*a,
        -21.6*b+7.74*k+2.21*g.arms+35.9*w-9.74*a-2.1*e,
        -2.32*k+2.7*e+7.9*w+58.*a)
 return Bone(BRIDGE,right.r@Rxyz(2.26*b+4.81*w,4.33*b-3.88*k+4.16*w,
                     7.36*b-2.*k-6.04*w),right(BRIDGE+v))

def pose_digit(g,front,f,motion=1.):
 t=g.t
 k=t-.0178*f-.044*front
 b=PALM(k)
 a=PRESS(k)
 w=OPEN(k+.014*f)
 h=sa.pressure(k)
 i=f
 s=1 if front else -1
 # Roll towards the middle finger. The little finger yields first.
 if i==0:
  return 1.4*motion*(b-w),np.array((.8,1.34,2.1))*motion*(a+w)
 spread=(-2.13,-1.66,-.32,.493,1.62)[i]
 lean=(0.,1.,.44,.09,-.67)[i]
 roll=s*motion*(spread*(.312-1.55*w)+lean*(.78*w-1.96*b+.76*a))
 pressure=(1.78*a+.83*h-1.83*b)*(-.87 if front else 1.)
 catch=(.0,1.,.821,.84,.672)[i]*w
 curl=motion*(np.array((.31,.78,1.))*pressure+
       np.array((-7.6,-5.33,-1.36))*catch+
       np.array((.4,.25,-.2))*b*(i-2.))
 return roll,curl
def finger(g,m,f,hand,motion=1.):
 xyz=F0[m,f]
 out=np.empty_like(xyz)
 out[0]=hand(xyz[0])
 axis=xyz[-1]-xyz[0]
 bendaxis=vec(-axis[1],axis[0],0.)
 roll,angles=pose_digit(g,m,f,motion)
 rollmat=hand.r@Rxyz(0.,0.,roll)
 for i,v in enumerate(np.diff(xyz,axis=0)):
  out[i+1]=out[i]+rollmat@rot(bendaxis,angles[i])@v
 return out
class Hand:
 def __init__(self,g,m,bone,motion=1.):
  self.g=g
  self.m=m
  self.bone=bone
  self.fingers=np.array([finger(g,m,i,bone,motion)for i in range(5)])
  self.points=project(self.fingers)@np.array([1.,1.j])
  A,E,W=ARM0[m]
  a=g.shoulder(1 if m else -1)(A)
  q=bone(W)
  # Shoulder and wrist drive the elbow. Its preferred side is the
  # projected direction of the reference elbow, copied in arm space.
  self.upper,self.fore,elbow,e,self.error=bend(A,E,W,a,q)
  self.arm=np.array((a,elbow,e))
  self.wrist=vec2(q)
  self.elbow=vec2(elbow)
 def pt(self,x,y,z=None):
  return vec2(self.bone(local(x,y,(235. if self.m else 182.) if z is None else z)))
 def armpt(self,x,y,z=None):
  return vec2(self.fore(local(x,y,(231. if self.m else 186.) if z is None else z)))
 def centre(self,i,x):return vec2(lerp(self.fingers[i,int(x)],self.fingers[i,min(3,int(x)+1)],x%1.))
 def dot(self,i,u=2.8):return self.centre(i,u)
@lru_cache(20)
def pose(t,motion=1.):
 g=sa.pose(t)
 r=rear(g)
 return Hand(g,0,r,motion),Hand(g,1,near(g,r),motion)

def shelter(g,hand,t,motion):
 # The elbow opens with the palm. It can leave its original plane while
 # the shoulder stays fixed and the hand passes behind the kitten.
 a=S(t,204.935,205.344)
 k=S(t,204.963,205.363)
 loc=vec(-382.*a,13.*k+35.*event(t,204.935,.338),-16.*a)
 # As he starts the jump, turn her rear palm slightly further inward.
 # All fingertips stay behind the lifted foreleg, even at the fast cut.
 hide=21.54*S(t,205.197,205.359)*(1.-S(t,205.425,205.586))
 b=Bone(BRIDGE,hand.r@Rxyz(-19.*a,-14.*k,15.*a),hand(BRIDGE+loc)-vec(hide,.0,.0))
 h=Hand(g,0,b,motion)
 if a<=0:return h
 f=h.fingers[0]
 m=S(t,204.94,205.157)
 f[1:]=f[0]+(f[1:]-f[0])@Rxyz(-3.*m,2.*m,20.*m).T
 h.points[0]=project(f)@np.array([1.,1.j])
 A,E,W=ARM0[0]
 root=h.arm[0]
 q=b(W)
 palm=q-b(F0[0,2,0])
 wish=q-root+palm*length(E-W)/length(palm)
 pole=rot(q-root,-32.85*S(t,204.965,205.303))@lerp(h.arm[1]-root,wish,a)
 h.upper,h.fore,elbow,w,h.error=bend(A,E,W,root,q,pole)
 h.elbow=vec2(elbow)
 h.arm=np.array((root,elbow,w))
 return h
def accept(g,hand,t,motion):
 # Open a small separation in depth before the two sets of fingers pass.
 # The first metacarpal turns from the base of the thumb. Then the two
 # smaller joints curl into the cup of the hand.
 shift=17.5*S(t,204.927,205.104)*vec(-.015,-.083,1.)
 # Approach the cat across the plain panel of the blouse. Leave
 # negative space between the toes and the red sailor knot.
 slide=S(t,205.263,205.552)-.235*S(t,205.602,205.826)
 b=Bone(BRIDGE,hand.r,hand(BRIDGE)+shift+slide*vec(-35.44,10.,0.))
 h=Hand(g,1,b,motion)
 k=S(t,205.092,205.44)
 roll=event(t,204.907,.325)
 C=b(local(677.,1101.,237.))
 M=Rxyz(17.-6.*k+7.77*roll,-.2+8.2*k,-22.-6.*k)
 f=h.fingers[0]
 f[:]=C+(f-C)@M.T
 for i,d in enumerate(np.diff(f,axis=0)):
  a=-21.*k
  f[i+1]=f[i]+Rxyz(0.,.31*a,a*1.27**i)@d
 h.points[0]=project(f)@np.array([1.,1.j])
 return h
@lru_cache(24)
def clasp(t,motion=1.):
 g=sa.pose(t)
 r=rear(g)
 return shelter(g,r,t,motion),accept(g,near(g,r),t,motion)
