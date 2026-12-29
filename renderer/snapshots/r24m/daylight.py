"""Photography in the title card. Points are in the new frontal model at
rest. Two hinged arms close onto the same translated and rotated camera.
The torso, clavicles and neck have their own 3D joint transforms.
"""
from stagebody import *
from acting_curves import Curve as K
from dayeyes import MIRTH,WINK,BLINK
from cmath import phase

def point(p):return complex(*project(p))
def re(z):return z.real,z.imag
def turn(a):return complex(cos(radians(a)),sin(radians(a)))

# Do not use an oscillating head for either phrase. She catches the bird,
# smiles in recognition, glances at the camera and raises it, in that order.
THOUGHT=K(7.25,1.,7.932,.854,8.536,.783,8.76,.489,9.052,.369,9.483,-.043,
     9.887,.0,11.747,.0,12.184,.027,12.691,.0)
ROLL=K(7.268,3.17,8.423,2.338,8.861,1.748,9.417,-.384,9.903,-.084,
    11.74,-.016,12.240,.542,12.592,.81,13.471,4.98,13.801,5.15,14.197,5.29,
    14.534,5.23,14.755,4.72,15.252,1.36,15.475,1.124,16.14,1.094)
LOOK=K(7.24,.86,8.1,.37,8.734,.43,9.012,-.16,9.416,.174,10.044,.0,11.598,.0,
      11.9,-.26,12.11,-.6,12.447,.143,12.997,.076,13.77,-.04,14.38,.074,14.688,.313,15.27,-.469,15.5,-.54,16.12,-.58)
AIR=K(7.07,-.4,8.757,.69,9.087,.79,9.715,.237,11.345,-.153,11.746,-.17,
  12.538,.52,13.342,.68,14.134,.33,14.695,-.02,15.286,.407,15.596,.534,16.181,.561)
FINGER=K(11.731,.0,11.936,.088,12.204,.577,12.43,.866,12.607,1.,14.156,1.)
# Lens rises to find the sun behind her. Lift starts after the manual
# adjustment and hands the weight to the next shot on the accented chord.
LIFT=K(12.166,.0,12.534,.0,12.745,.057,13.104,.416,13.386,.786,13.659,.992,
        13.787,1.,14.204,1.)
RETAKE=K(7.221,-12.,8.822,-5.78,9.3,-1.5,9.894,.046,11.717,.278,12.14,8.311,12.528,5.471,13.19,.0)
# Peeking, then mating the sight with the open eye. The back of the
# camera and the iris are on one line once she is ready to expose.
SIGHT=local(702.71,681.3,359.)
SCOPE=local(635.,759.8,459.)
SEAT=K(14.603,.0,14.717,.036,14.963,.444,15.22,.938,15.345,1.,16.17,1.)
FALL=K(15.352,.0,15.445,1.77,15.558,2.385,15.72,2.385,15.861,2.421,15.953,4.973,15.987,5.1)
CARRY=K(7.26,1.,11.71,1.,12.13,.893,12.602,.776,13.166,.346,13.585,.007,13.783,.0)
NAPE=local(616.,521.,35.)
ROOT=local(604.,980.,-49.)
PLATE=local(616.,744.,428.)
TIE=local(619.,918.,139.)
SHOULDER=[local(354.,709.,3.),local(866.,711.,1.)]
ELBOW=[local(329.,1124.,102.),local(882.,1122.,101.)]
HEEL=[local(489.,878.,413.),local(739.,878.,411.)]
def liftframe(i):return 1 if i else -1
class Stage:
 def __init__(self,t,travel=1.,placing=None):
  self.t=t
  self.drop=FALL(t)
  breath=self.air=AIR(t)
  rest=THOUGHT(t)
  weight=BLINK(t)
  self.eye=WINK(t)
  self.finger=FINGER(t)
  high=self.lift=LIFT(t)
  self.camera=(1413.+34.j-.846*615.,.846)
  body=Rxyz(-.32*breath-.553*high,-.889*rest-.98*high,.26*rest)
  self.rib=Bone(ROOT,body,ROOT+vec(3.56*rest+1.27*high,-2.33*breath-2.3*high,3.56*breath+4.13*high))
  self.knot=self.rib(TIE)
  point0=self.rib(NAPE)+vec(-4.75*rest-1.67*high,1.23*weight+.91*self.eye-.15*breath,2.57*rest)
  self.head=Bone(NAPE,body@Rxyz(LOOK(t)*2.49-1.93*high,-rest*3.53-.825*high,ROLL(t)),point0)
  self.turn=ROLL(t)
  self.clavicle=[]
  for j,st in enumerate(SHOULDER):
   d=liftframe(j)
   r=LIFT(t-.024*d)
   a=vec(d*(-1.6*breath-.718*rest-4.116*r),-3.57*breath-8.85*r-1.74*rest*d,3.11*breath+12.5*r)
   self.clavicle.append(Bone(st,body@Rxyz(1.*r,d*2.11*r,-.745*d*r),self.rib(st)+a))
  centre=self.rib(PLATE)
  dx=-7.33*rest+5.1*high+5.41*sin(pi*high)
  dy=RETAKE(t)-1.144*breath-travel*192.1*high
  dz=-46.*high+45.*sin(high*pi)
  from daywind import site
  from dayeyes import PUPIL
  from sunpalm import Support,HEEL as SEATHEEL
  g=CARRY(t)
  fit=self.fit=SEAT(t) if placing is None else placing
  # The hand under the lens carries most of the load. As her other
  # finger settles, she levels the camera and brings it towards her.
  rx=.74*rest+.8*breath+3.25*sin(pi*high)-1.72*high-1.69*g
  ry=-1.64*rest+.165*breath+1.27*high+4.24*g
  rz=.718*rest-.195*breath-1.53*sin(pi*high)-.613*high-5.87*g
  r=Rxyz(rx*(1.-fit),ry*(1.-fit),lerp(rz,-.29,fit))
  plate=centre+vec(dx+18.6*g,dy-21.348*g,dz-17.27*g)
  self.socket=site(complex(*PUPIL[1][:2])).place(self)
  desired=self.socket+vec(.0,.0,76.)+r@(PLATE-SIGHT)
  self.box=Bone(PLATE,r,lerp3(plate,desired,fit))
  self.support=Support(self)
  self.link=[]
  for j,(a,b,c) in enumerate(zip(SHOULDER,ELBOW,HEEL)):
   heel=c if not j else SEATHEEL
   upper,fore,mid,w,slip=bend(a,b,c,self.clavicle[j](a),self.box(heel))
   self.link.append((upper,fore,mid,w,slip))
 def screen(self,p):return self.camera[0]+self.camera[1]*point(p)
@lru_cache(4)
def scene(t):return Stage(t)
