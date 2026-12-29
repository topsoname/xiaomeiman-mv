"""A held, audible intake. Key times are on the music clock.
All bones are in the native drawing's coordinate system, in depth.
"""
from paper import *
from acting_curves import Curve as K
from stagebody import vec,local,project,smooth,lerp3,Rxyz,Bone
from indicate import xy,turn

# Phrasing of the two intakes and the voiced releases. We see only
# the end of the first inhale. Do not start another cycle on the beat.
LINE=K(201.906,0.,201.986,.069,202.106,.546,202.18,.868,202.28,1.,
 202.53,.942,202.836,.845,203.22,.703,203.486,.646,203.828,.559,
 204.218,.421,204.586,.332,204.852,.256,205.236,.122,205.344,.122,
 205.384,.126,205.445,.227,205.532,.518,205.623,.825,205.717,.923,
 205.814,.923,206.191,.717,206.637,.57,206.997,.512,207.415,.255,
 207.886,.165,208.653,.132)
def air(t,delay=.0):return LINE(t-delay)-LINE(202.72-delay)
# The first gesture says 'me'. The second time she lets herself believe it.
HEART=K(202.29,.03,202.545,.22,202.765,.31,202.96,.241,203.155,.321,
 203.34,.518,203.611,1.,203.762,.924,203.973,.841,204.352,.971,
 204.541,.937,204.816,.796,205.177,.698,205.321,.714,205.648,.544,205.912,.42)
RELEASE=K(205.062,0.,205.351,.124,205.49,.497,205.681,.89,205.919,1.)
PITCH=K(202.18,-2.23,202.546,-.76,202.72,0.,203.109,2.78,
 203.278,2.46,203.729,-4.83,203.884,-5.17,204.339,-1.67,
 204.795,.66,205.086,.319,205.427,-2.28,205.784,1.71)
YAW=K(202.185,2.38,202.72,0.,203.179,-1.13,203.694,1.84,204.143,1.44,
 204.588,-1.46,205.258,-4.68,205.593,-6.81,205.844,-4.161)
BANK=K(202.18,2.28,202.72,0.,203.087,-.32,203.737,2.03,204.006,1.77,
 204.643,-1.63,205.362,-5.259,205.704,-6.12,205.88,-5.1)
TORSO=K(202.133,.23,202.72,0.,203.155,-.72,203.675,.43,204.038,.55,
 204.813,-.15,205.193,-.621,205.511,-.948,205.765,-.752,205.946,-.53)
def pressure(t):
 return .57*event(t,202.584,.411)+.95*event(t,203.488,.367)+.63*event(t,204.253,.414)
def resolve(t):
 return S(t,204.556,205.312)
def point(p):return complex(*project(p))
class Bones:
 def __init__(self,t,level=1.,stagger=1.,task=True):
  self.t=t
  self.level=level
  self.lag=stagger
  self.core=a=level*air(t)
  self.chest=b=level*air(t,.042*stagger)
  self.back=k=level*air(t,.069*stagger)
  self.shoulders=c=level*air(t,.084*stagger)
  self.arms=d=level*air(t,.115*stagger)
  self.breath=e=level*air(t,.137*stagger)
  self.press=f=(HEART(t)-HEART(202.72)) if task else 0.
  self.lean=lean=TORSO(t) if task else 0.
  self.yielding=g=resolve(t) if task else 0.
  self.open=j=RELEASE(t) if task else 0.
  origin=local(599.,1287.,-87.)
  self.rib=Bone(origin,Rxyz(-.97*k-.88*f,1.12*lean,.74*lean),
       origin+vec(7.7*lean,-1.91*a-6.28*b-4.28*f,9.8*a+4.6*b+3.4*f))
  # An upward, outward motion of the shoulder blades lags the ribcage.
  self.lifts=[]
  self.acromia=[]
  for i in (-1,1):
   root=local(597.+i*74.,830.,-34.)
   lift=b*.917+c*11.28+6.76*f+i*(.53*c+2.17*lean)+(4.72 if i<0 else 2.3)*j
   self.lifts.append(lift)
   q=self.rib(root)+vec(i*(c*4.-9.4*f),-lift*.479,5.26*c+7.18*f+6.*j)
   self.acromia.append(Bone(root,self.rib.r@Rxyz(-2.8*f,-i*(b*2.36+2.41*f+1.66*j),-i*.116*lift),q))
  joint=local(594.,746.,-8.)
  a=YAW(t) if task else 0.
  bnk=BANK(t) if task else 0.
  h=PITCH(t) if task else 0.
  target=self.rib(joint)+vec(-3.69-4.*g,-2.30+7.75*e+12.08*f-1.18*g,7.8*f+5.*e)
  self.head=Bone(joint,Rxyz(h-1.69*e,a,bnk),target)
 def shoulder(self,i):return self.acromia[int(i>0)]
 def torso(self,x,y,z):
  L=self.rib(local(x,y,z))
  u=smooth(abs(x-600.),64.,299.)
  u*=1.-.71*smooth(y,878.,1268.)
  m=local(x,y,z)
  a=self.acromia[0](m)
  b=self.acromia[1](m)
  return lerp3(L,np.where((x>600.)[...,None]if np.ndim(x) else x>600.,b,a),u)
@lru_cache(32)
def pose(t):return Bones(t)
