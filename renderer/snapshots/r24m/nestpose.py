"""The last double portrait. All gestures use one camera and one song clock.
At the nuzzle both cheeks share a landmark. They continue to roll about it.
"""
from paper import *
from stagebody import local,project,Bone,Rxyz,vec,bend,lerp3
from indicate import xy,keys,turn,stamp
from acting_curves import Curve as K
from stir import CLEAR
from softair import LINE
from cmath import phase

TOUCH=206.9825
SHUTTER=208.465
ANKLE=local(650.,1436.,-62.)
NECK=local(664.,732.,32.)
CHEEK=local(450.,690.,147.)
JOWL=local(291.,750.,217.)
ROOT=local(322.,937.,198.)
LEDGE=local(276.,974.,320.)
HAND=local(343.,1116.,334.)
HUMAN=np.array((local(925.,860.,25.),local(741.,1505.,136.),HAND))
# One locked composition. The pauses are tied to the last breath and
# the two sung syllables, with only the ears moving during the first pause.
SLOW=K(201.88,1.19,202.68,1.03,203.534,.957,204.41,1.05,205.536,1.,
       205.919,.806,206.477,.327,206.974,.0,207.29,-.051,208.54,.015)
BANK=K(201.97,17.5,202.813,16.09,203.642,17.24,203.928,17.25,
       204.581,14.53,205.482,12.32,205.809,12.27,
       206.157,10.35,206.384,9.39,206.791,3.71,
       207.035,.51,207.27,-1.12,207.792,-.68,208.644,.16)
PRESS=K(206.91,.0,TOUCH,.062,207.096,.716,207.251,1.,207.557,.735,207.719,.759,208.387,.56,208.53,.554)
KITTEN=K(203.65,10.3,204.618,8.8,204.912,10.1,205.44,6.37,205.845,4.27,206.203,-2.18,
       206.352,-2.38,206.844,.746,207.171,-.647,207.652,.25,208.51,.0)
PEEK=K(203.732,1510.,204.162,1304.,204.567,1152.,204.661,1140.,
       204.757,1134.,205.097,1002.,205.49,880.,205.732,879.,
       205.817,878.,206.036,862.,206.366,807.,206.731,770.,207.052,758.)
INTO=K(203.784,236.,204.157,221.,204.621,209.,204.867,217.,
       205.22,231.,205.585,252.,205.81,255.,
       206.19,254.,206.456,264.,206.813,278.,207.028,282.)
REACH=K(204.631,1.,205.071,.743,205.439,.495,205.721,.488,206.126,.127,206.49,.0)
def rise(t,damping=.728,hz=7.035):
 return (PEEK(t)-756.)/182.
def lean(t):return REACH(t)
def point(P):return complex(*project(P))
def unit(p):return p/np.maximum(.00001,np.linalg.norm(p,axis=-1,keepdims=True))
def xyz(z,d):return local(z.real,z.imag,d)
def distal(q,P):return point(q(P))
def track(t):
 # Keep eye and wrist motion readable. Neither the portrait nor the
 # lettering is rescaled while the cat climbs into her arms.
 scale=.805
 return complex(900.-627.*scale,1093.-1254.*scale),scale

class Stage:
 def __init__(self,t,lift=None,degree=1.,approach=None):
  self.t=t
  p=self.squeeze=PRESS(t)
  self.lift=a=rise(t) if lift is None else lift(t)
  b=self.air=LINE(t)-LINE(SHUTTER)
  c=self.relax=SLOW(t)
  q=self.roll=BANK(t)*degree
  u=self.bring=lean(t)
  self.rib=bod=Bone(ANKLE,Rxyz(-1.3*b-1.1*p,4.*c,2.22*c-.32*p),
      ANKLE+vec(2.16*c-4.1*p,-10.*b+2.*p,14.*b))
  # Tilt from the base of the skull. Do not bob the entire picture.
  from softair import HEART,PITCH,YAW
  d=1.-S(t,204.265,205.746)
  breath=HEART(t)*d
  self.head=Bone(NECK,Rxyz(2.46*c-1.28*p+.7*d*PITCH(t),-3.1*c+1.45*p+.54*d*YAW(t),q),
      bod(NECK)+vec(1.94*p,3.3*c+5.35*p+9.517*breath,5.65*c+6.84*p+4.8*breath))
  h=self.facepin=self.head(CHEEK)
  # The kitten's gaze is a stable target even when the shoulders move.
  # Do not orbit the upper body around the girl's chin while approaching.
  f=self.free=1.-S(t,206.49,TOUCH)
  self.rotate=k=KITTEN(t)
  rot=Rxyz(-6.34*f+2.1*p,3.8*u-2.8*f,k)
  centre=local(INTO(t),PEEK(t),h[2]+37.+rot[2]@(JOWL-CHEEK))
  delta=centre-rot@(JOWL-CHEEK)-h
  if approach is not None:delta=approach(self,delta)
  self.nape=T=h+f*delta
  self.skull=Bone(CHEEK,rot,T)
  self.jowl=self.skull(JOWL)
  self.center=point(self.jowl)
  # Support from below. The kitten can turn its head without sweeping the
  # already planted paws across the hand.
  rest=self.skull(ROOT)
  self.body=Bone(ROOT,Rxyz(-6.*f,12.2*u+2.8*f,-3.*u+1.15*f-.35*p),
       rest+vec(5.4*c-8.74*p,6.1*p-9.*f,3.3*c+3.26*p))
  u0=1.-S(t,205.746,206.532)
  self.reach=u0
  from softair import pressure
  prep=1.-S(t,204.163,205.139)
  self.clasp=prep
  ledge=self.body(LEDGE)+vec(-14.5*u0-4.82*f+5.1,7.*u-5.*p+11.5,-32.*u0)
  heart=self.rib(local(536.-9.*breath,963.-24.*breath+4.6*pressure(t),310.+13.*breath))
  rest=local(272.,1241.,299.)
  cupped=lerp3(rest,ledge,S(t,205.077,205.566))
  P=self.grip=lerp3(cupped,heart,prep)
  self.palm=Bone(LEDGE,Rxyz(4.58*u0-3.61*prep,15.*u0-1.96*p-12.*prep,
              -8.17*u0-2.5*f-.21*p+13.54*prep+2.13*breath),P)
  self.wrist=W=self.palm(HAND)
  self.ratio=point(self.grip)-self.center
  self.shoulder=A=bod(HUMAN[0])+vec(-7.*p-16.*c,-5.*b-16.*p+10.62*REACH(t)-7.*breath,12.*p)
  self.upper,self.fore,E,target,self.strain=bend(*HUMAN,A,W)
  self.arm=(A,E,W)
  self.elbow=E
  self.camera=track(t)
 def film(self,P):
  tr,k=self.camera
  return tr+k*point(P)
@lru_cache(12)
def pose(t):return Stage(t)
