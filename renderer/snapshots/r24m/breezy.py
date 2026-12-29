"""A breeze comes over the gate. A puppy sees a falling leaf,
reaches the rail, follows it and answers the singer with one clear woof."""
from shibainu import *
from dataclasses import replace
from math import atan2

T0=60.116
CLICK=62.525-T0
H=833.
RAIL=854.
def breath(t,b,c,d):
 return S(t,b,c)*(1.-S(t,c,d))

# The head has weight. Each ear is delayed behind the skull but stays
# pinned at its root. Its tip moves only once after a change in direction.
HEADY=K(-.33,327.,-.086,261.,.086,181.,.348,92.,
        .619,27.,.836,12.,1.036,22.,1.439,17.,1.782,23.,
        2.013,20.,2.145,31.,2.383,-1.,2.511,2.2,2.685,9.2)
SIDE=K(-.2,28.,.207,16.,.547,-15.,.741,-18.,1.26,-4.8,1.502,.0,
       1.93,7.9,2.203,7.,2.43,1.7,2.68,4.)
ROLL=K(-.106,13.2,.397,9.14,.843,4.7,1.124,7.63,
       1.575,13.32,1.858,11.22,2.099,5.8,2.384,-1.66,2.603,.23)
YAW=K(-.18,-11.62,.373,-6.672,.76,-8.11,1.117,-4.67,
       1.537,-.61,1.845,2.1,2.194,1.55,2.523,-.92)
PITCH=K(-.21,-7.5,.5,-3.2,.774,1.16,1.492,-5.76,
       1.89,-3.55,2.161,-5.,2.385,5.14,2.71,2.85)
LOOKX=K(.0,-5.,.497,-1.5,.693,3.5,1.076,11.,1.591,17.,
          1.959,14.,2.285,12.7,2.443,10.7)
LOOKY=K(.0,2.5,.324,-.96,.663,.22,.88,-5.5,1.459,-4.2,
         1.834,2.1,2.122,1.67,2.315,-4.4,2.526,-3.1)
CALL=K(-.17,.0,.451,.0,.722,.126,1.034,.289,1.462,.086,
       1.643,.35,1.819,.276,2.043,.0,2.123,.0,2.3,.896,2.392,1.,
       2.493,.883,2.582,.717,2.845,.448)
def key(u):
 g=1.-breath(u,.764,.844,.965)
 p=.804*breath(u,1.302,1.622,1.943)+.894*breath(u,2.041,2.38,2.655)
 a=1.84*breath(u,.091,.382,.736)-2.52*breath(u,.542,.828,1.294)
 a+=1.31*breath(u,1.479,1.694,1.938)
 a-=2.83*breath(u,2.237,2.413,2.624)
 b=-3.2*breath(u,.319,.625,.935)+4.84*breath(u,.865,1.,1.212)
 b+=2.32*breath(u,1.614,1.873,2.185)+3.18*breath(u,2.283,2.434,2.623)
 return Turn(SIDE(u),HEADY(u),ROLL(u),YAW(u),PITCH(u),a,b,
    complex(LOOKX(u),LOOKY(u)),g,p,CALL(u),.87*breath(u,.682,1.712,2.227))
# A warm white bib on a sturdy neck.
BODY=((261.,553.),(267.,611.,229.,658.,205.,683.),(226.,677.),
    (184.,711.,121.,752.,111.,805.),(99.,886.,173.,984.,342.,1027.),
    (527.,1056.,651.,950.,636.,832.),
    (630.,782.,581.,731.,569.,683.),(583.,695.),
    (575.,660.,538.,624.,519.,562.),())
BIB=((315.,613.),(292.,657.,292.,682.,268.,711.),(292.,702.),
      (268.,729.,268.,767.,266.,781.),(283.,768.),
      (282.,801.,296.,842.,312.,892.),(474.,902.),
      (500.,853.,493.,768.,490.,694.),(522.,724.),
      (520.,707.,518.,694.,511.,680.),(534.,697.),
      (509.,654.,474.,637.,472.,611.),())
BAND=((247.,595.),(280.,614.,343.,638.,404.,637.),
    (451.,626.,502.,605.,514.,589.),(526.,629.),
    (507.,680.,445.,705.,382.,699.),(317.,695.,263.,661.,234.,639.),())
# Each foot describes three small arcs on top of the rail, and the outer
# toe rolls round the front edge. They are close to us on the camera axis.
PAW=((-104.,5.),(-113.,-50.,-67.,-83.,-17.,-83.),
      (39.,-83.,97.,-53.,84.,10.),(80.,34.,63.,44.,45.,45.),
      (35.,49.,23.,56.,1.,52.),(-17.,56.,-38.,50.,-50.,38.),
      (-75.,41.,-97.,29.,-104.,5.),())
SOCK=((-89.,27.),(-84.,-18.,-45.,-58.,9.,-60.),
      (37.,-60.,70.,-54.,97.,-26.),(95.,65.),(-101.,61.),())
NAILS=(
 ((-50.,40.),(-59.,30.,-61.,14.,-59.,1.),
   (-53.,14.,-53.,25.,-40.,42.)),
 ((-3.,54.),(2.,41.,.0,21.,-6.,4.),
   (10.,23.,8.,44.,5.,54.)),
 ((39.,48.),(51.,28.,48.,10.,42.,-4.),
   (56.,11.,57.,35.,49.,47.)))
LEFT=local(249.,676.,51.)
RIGHT=local(477.,685.,46.)
BONES=((LEFT,local(166.,757.,72.),local(264.,814.,195.)),
       (RIGHT,local(573.,751.,31.),local(506.,816.,185.)))
FLIGHT=K(-.15,258.,.042,182.,.22,74.,.345,-31.,.457,-91.5,
          .527,-78.,.725,.0,.798,1.7,.94,.0)
SWING=K(-.186,47.,.177,53.,.414,26.,.578,5.47,.765,.0,.965,.0)
SHELF=K(-.272,.0,.015,1.47,.178,.24,.457,2.12,.716,1.46,.82,.95,
      1.238,1.53,1.94,.72,2.173,.45,2.31,2.55,2.571,1.04)
HIDE=.461
class Gate:
 def __init__(self,u,style=DAY):
  self.u=u
  self.style=style
  self.g=g=key(u)
  self.pup=Peep(g,style)
  self.map=Bone(POLL,Rxyz(-1.6+.27*g.pitch,.39*g.yaw,.238*(g.roll-2.71)),
        POLL+vec(.827*g.dx,.877*g.dy,5.*g.breath))
  self.chest=Fabric(self.lower,81.)
  self.neck=Fabric(self.high,157.)
  self.tag=self.neck(409.,683.)
 def lower(self,A):
  x,y=project(A).T
  shoulder=smooth(y,698.,871.)*S(self.u,.049,.839)
  z=local(x,y,67.+48.*np.cos(.0063*(x-392.)))
  p=self.map(z)
  return lerp3(p,z,.78*shoulder)
 def high(self,A):
  p=self.map(A)
  q=self.pup.root(A)
  return lerp3(p,q,.55)
 def joints(self,side):
  pos,angle,p,z=self.foot(side)
  s=1.-2.*side
  a,b,c=BONES[side]
  shoulder=self.lower(a)
  target=pos-37.*s-18.j
  wrist=local(*xy(target),z)
  U,F,E,W,d=bend(a,b,c,shoulder,wrist,vec(-s,.11,-.87))
  elbow=complex(*project(E))
  a=complex(*project(shoulder))
  return a,elbow,target,d
 def upper(self,side):
  s=1.-2.*side
  pos,r,p,z=self.foot(side)
  a,e,j,d=self.joints(side)
  A=complex(s,0.)
  def pm(w,h):return pos+complex(w*s,h)*turn(r)
  a=a+4.j
  e=lerp(.5*(j+a),e,.56)
  b=a-.45*A*45.
  outer=pm(-62.,-17.)
  return shape(xy(b),
        stamp(a-68.*A+24.j,e-37.*A-21.j,outer),
        stamp(pm(-68.,17.),pm(11.,24.),pm(46.,-21.)),
        stamp(pm(54.,-47.),a+76.*A+76.j,a+66.*A+29.j),
        stamp(a+48.*A-15.j,a+18.*A-27.j,b),())
 def torso(self,v):
  c=self.style
  p=self.chest.path(BODY)
  arms=[self.upper(side)for side in (0,1)]
  both=un(p,arms[1])
  weld(v,both,c.back,8.,c)
  with v.at():
   v.clipshape(p)
   self.chest.mark(v,BIB,c.face)
   self.neck.mark(v,BAND,c.collar)
  tag(self.u,v,self.tag,c)
 def foot(self,side):
  u=self.u
  h=H
  if side:
   pos=complex(499.+SWING(u),h+FLIGHT(u))
   tilt=K(.0,21.,.247,41.,.397,27.,.534,7.,.747,-1.,.915,.0)(u)
   press=.49*breath(u,.622,.737,.928)+.15*SHELF(u)
   z=96.+119.*S(u,.252,.64)
  else:
   pos=complex(261.,h+SHELF(u))
   tilt=2.74*(1.-S(u,-.25,.29))+.53*cos(4.*u)
   press=.31*SHELF(u)
   z=224.
  # Paw orientation and contact pressure affect the pads separately.
  return pos,tilt,press,z
 def paw(self,v,side):
  pos,angle,p,z=self.foot(side)
  s=-1. if side else 1.
  x,y=xy(pos)
  c=self.style
  k=.934 if side else 1.
  w=k*s*(1.+.042*p)
  h=k*(1.-.046*p)
  with v.at(*xy(pos),w,angle,h):
   ca=shape(*PAW)
   v.path(ca,c.back)
   with v.at():
    v.clipshape(ca)
    v.path(shape(*SOCK),c.face)
   # Open the cuff where the foreleg is continuous with the shoulder.
   # The curve terminates in a taper roughly three toe widths from tip 1.
   settle=S(self.u,.597,.842) if side else S(self.u,.131,.511)
   v.curve([PAW[1][-2:],*PAW[2:6]],c.line,7.68)
   def arc(row,start,finish,mode):
    a=complex(*row[0]);b,c0,d=[complex(*p)for p in np.array(row[1]).reshape(3,2)]
    s=np.linspace(start,finish,33)
    t=1.-s
    pos=t**3*a+3.*s*t*t*b+3.*s*s*t*c0+s**3*d
    u=np.gradient(pos)
    n=1.j*u/np.maximum(np.abs(u),1.e-8)
    k=np.linspace(.0,1.,len(s))
    if mode<0:k=1.-k
    w=3.87*((1.-settle)+settle*smooth(k,.15 if mode>0 else .0,.88 if mode>0 else .458))
    v.poly([xy(z)for z in np.r_[pos+n*w,(pos-n*w)[::-1]]],c.line,0.,1.,True)
   arc(PAW[:2],.0,1.,1)
   arc((PAW[5][-2:],PAW[6]),.0,1.,-1)
   for crease in NAILS:v.curve(crease,c.line)
 def paint(self,v):
  self.torso(v)
  self.pup.draw(v)
  if self.u<HIDE:self.paw(v,1)
  rail(v,self)
  if self.u>=HIDE:self.paw(v,1)
  self.paw(v,0)

def rail(v,q):
 v.box(-231.,845.,1482.,204.,N)
 v.box(-231.,849.,1482.,14.,0xff324877)
 v.line(-167.,863.,932.,863.,C,2.78,.94)
 for x in (6.,766.):
  v.dot(x,888.,13.,C)
  v.dot(x,888.,6.,0xffa6c6e5)
def tag(t,v,z,c=DAY):
 p=7.7*sin(5.1*t)*cos(1.45*t)+2.2*CALL(t-.064)
 f=.937+.057*cos(t*7.23-.33)
 with v.at(*xy(z),1.,p):
  v.dot(.0,.0,7.,c.bead)
  v.line(.0,.0,.0,11.,c.bead,4.)
  sparkle(v,.0,44.,36.,-.23*p,f,c)
