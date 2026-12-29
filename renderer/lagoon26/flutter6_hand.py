"""Articulate a reaching foreleg in the unmirrored model space.
The wrist turns last and the pads yield a little where the flower grazes them.
"""
from paper import *
from indicate import turn,xy
from breezy import breath
from acting_curves import Curve
from dataclasses import dataclass

K=Curve
INK=0xff162746
FUR=0xfffff2e1
PEACH=0xffcc8c72
PAD=0xffff6241
BLEU=0xffb5b9cd
UNDER=0xffffda93
# Shoulder, wrist, and the tips of the digits are distinct pivot groups.
ROOT=322.+536.j
WRIST=164.+327.j
TUCK=K(70.438,.838,70.641,.856,70.832,.913,71.139,.969,71.247,.978,
       71.361,.964,71.498,1.012,71.594,1.056,71.706,1.05,71.94,.943,
       72.079,.913,72.213,.979,72.291,1.)
ANGLE=K(70.49,-7.81,70.74,-3.31,71.05,.82,71.282,2.3,71.409,1.2,71.587,-.921,
        71.718,-2.102,71.987,-6.36,72.087,-5.25,72.257,-.19,72.298,.0)
TILT=K(70.38,-7.35,70.62,-8.22,70.89,-3.21,71.132,.61,71.355,-2.51,
       71.512,.44,71.613,5.96,71.738,.5,71.902,-8.6,72.121,4.854,72.293,.0)
MASK=shape((0.,137.),(226.,137.),(238.,325.),(241.,350.),
    (252.,369.,272.,378.,274.,396.),
    (282.5,421.,299.,444.,322.,463.),
    (319.,486.,322.,510.,324.,529.),
    (313.8,558.,307.,585.,305.,604.),(304.,613.),(289.,627.),(0.,731.),())
def wedge(v,p,dx,dy,col,a):
 q=sk.Path(p);q.offset(dx,dy)
 with v.at():
  v.clipshape(p)
  v.clipshape(q,True)
  v.all(col,a)

@dataclass
class Arm:
 t:float
 def __post_init__(self):
  t=self.t
  self.press=breath(t,71.524,71.623,71.775)
  self.length=TUCK(t)
  self.rotation=ANGLE(t)
  self.curl=TILT(t)
  self.rotation2=self.rotation+self.curl
  self.pivot=ROOT+(WRIST-ROOT)*self.length*turn(self.rotation)
  self.B=turn(self.rotation2)
  self.ys=1.+.043*self.press
  self.xs=1.-.044*self.press
  self.elbow=min(1.,max(.0,(1.-self.length)*5.9))
 def joint(self,x,y):
  d=complex(x,y)-WRIST
  return self.pivot+self.B*complex(d.real*self.xs,d.imag*self.ys)
 def points(self,*pairs):
  z=[]
  for x,y in zip(pairs[::2],pairs[1::2]):z.extend(xy(self.joint(x,y)))
  return tuple(z)
 def pads(self,v):
  # The pad on the leading side is broadest at first contact.
  with v.at(*xy(self.pivot),self.xs,self.rotation2,self.ys):
   v.c.translate(-WRIST.real,-WRIST.imag)
   p=shape((120.,297.),(126.,274.,145.,271.,161.,280.),
    (188.,292.,188.,310.,163.,321.),(154.,324.,152.,338.,135.,336.),
    (121.,335.,113.,321.,120.,297.),())
   v.path(p,PAD)
   wedge(v,p,-1.4,-5.,0xffbc3328,.312)
   v.curve([(127.,291.),(130.,282.,144.,277.,151.,281.),
        (138.,281.,129.,291.,127.,291.)],0xffffb580,.0,.785)
   for j,(x,y,w,h,r) in enumerate(((90.7,304.1,32.,27.8,29.),(105.1,263.8,29.,36.,-29.),
                 (143.9,243.4,29.4,36.8,-11.),(184.,260.,26.7,33.4,17.6))):
    k=self.press*(1. if j==0 else .157)
    with v.at(x+1.3*k,y,1.-.102*k,r,1.+.065*k):
     v.oval(.0,.0,w,h,0xffdc422e,.868)
     v.oval(-.5,-1.3,w-.52,h-1.94,PAD)
     v.oval(-4.75,-.29*h,6.4,3.83,0xffffc595,.876)
 def gesture(self,v):
  e=self.elbow
  a=turn(self.rotation)
  top=self.joint(206.,290.)
  low=self.joint(132.,365.)
  u=low+(47.-8.*e+87.j)*a
  w=top+(14.-6.*e+65.j)*a
  p=shape((317.,615.),(225.-18.*e,533.+25.*e,*xy(u),*xy(low)),
      self.points(120.,358.,115.,354.,106.6,343.6),
      self.points(63.,344.1,35.,303.,72.3,276.),
      self.points(60.2,250.,82.6,221.1,113.4,230.2),
      self.points(119.,200.,155.,190.5,171.3,224.4),
      self.points(207.,212.,225.8,257.,206.,290.),
      (*xy(w),247.-4.*e,391.+18.*e,349.,466.),
      (417.,523.),(336.,642.),())
  v.path(p,FUR)
  # Warm on the leading toes, blue on the far side of the arm.
  wedge(v,p,-14.,-21.,BLEU,.336)
  wedge(v,p,6.8,9.,UNDER,.523)
  with v.at():
   v.clipshape(p)
   v.curve([(252.,379.),(251.,406.,288.,473.,329.,494.),
    (324.,488.,303.,421.,294.,403.),()],PEACH,.0,.371)
  self.pads(v)
  v.path(p,INK,7.86)
 def draw(self,v):
  with v.at():
   v.c.clipPath(MASK,False)
   v.c.drawPaint(sk.Paint(BlendMode=sk.BlendMode.kClear))
   self.gesture(v)
  # Join the paw at the original collar, with the contour of the chest
  # in front and one clean, tapered line underneath the far shoulder.
  v.curve([(269.,374.),(265.8,407.,298.,451.,319.,474.),
    (321.,479.,326.,480.,329.,472.),(301.,443.,277.,403.,277.,374.),()],INK)
  v.curve([(302.4,616.),(303.,577.,315.,545.,329.,524.),
    (316.,559.,311.,585.,311.,617.),(309.,624.,304.,622.,302.4,616.)],INK)
