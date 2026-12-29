"""The two lifted fingers, their web and the strands behind them.
Use the undisturbed original thumb, folded fingers, wrist and forearm.
"""
from paper import *
from acting_curves import C as Track
from indicate import xy,turn
NAVY=0xff152648
CREAM=0xfffcf2e3
WINDOW=[(87,554),(142,554),(151,553),(183,535),(180,488),(210,482),(233,488),
        (272,546),(285,589),(306,642),(327,670),(350,700),(347,700),(331,690),(320,687),
        (263,688),(219,691),(195,680),(155,642),(118,616),(88,602),()]
def cut(v,path):
 p=sk.Paint(AntiAlias=True)
 p.setBlendMode(sk.BlendMode.kClear)
 v.c.drawPath(shape(*path),p)
def tresses(v):
 with v.at():
  v.c.clipPath(shape(*WINDOW),sk.ClipOp.kIntersect,False)
  v.all(NAVY)
  cut(v,[(74,546),(111.,546.),(106.,572.,116.,589.,117.,595.),
         (111.,604.,107.,613.,99.,630.),(72.,654.),()])
  cut(v,[(115.,543.),(113.,562.,117.,583.,128.,594.),
         (126.,571.,129.,542.,129.,539.),()])
  cut(v,[(144.,540.),(141.,556.,141.,574.,157.,591.),
         (163.,578.,154.,551.,159.,531.),()])
  cut(v,[(112.,627.),(116.,622.,121.,613.,124.6,610.5),
         (124.,632.,125.,643.,127.,649.),(108.,648.),()])
  cut(v,[(169.,607.),(153.,620.,152.,647.,153.,668.),
         (159.,679.,172.,687.,180.,690.),(197.,684.,208.,677.,221.,678.),
         (184.,656.,169.,623.,169.,607.),()])
  cut(v,[(217.8,572.),(202.,615.,211.,640.,247.,655.),
         (218.,641.,217.,593.,217.8,572.),()])
  cut(v,[(323.,588.),(313.,603.,302.,633.,330.,661.),
         (309.,632.,316.,605.,323.,588.),()])
  # Faces of the flyaway and the inner curl.
  v.curve([(207.,550.),(197.,560.,187.,582.,189.,600.),
           (190.,581.,201.,562.,207.,550.),()],CREAM)
  v.curve([(304.,514.),(289.,532.,274.,560.,276.,581.),
           (282.,548.,300.,529.,305.,512.),()],CREAM)

class Digit:
 def __init__(self,points,roll,pitch):
  self.roots=points
  self.poses=[]
  self.tip=points[0]
  self.depth=0.
  self.joints=[(self.tip,self.depth)]
  for i,(a,b) in enumerate(zip(points,points[1:])):
   axis=(b-a)/abs(b-a)
   d=turn(roll[i])*axis
   w=radians(pitch[i])
   f=d*cos(w)
   self.poses.append((self.tip,axis,f,d))
   self.tip+=abs(b-a)*f
   self.depth+=abs(b-a)*sin(w)
   self.joints.append((self.tip,self.depth))
 def bend(self,x,y):
  z=complex(x,y)
  n=0
  for pivot in self.roots[1:-1]:
   if ((z-pivot)/(pivot-self.roots[n])).real<0.:break
   n+=1
  pos,axis,f,d=self.poses[n]
  w=(z-self.roots[n])/axis
  weight=S(abs(z-self.roots[0]),2.,49.)
  return lerp(z,pos+f*w.real+d*(1j*w.imag),weight)
 def at(self,*p):
  return sum((xy(self.bend(x,y))for x,y in zip(p[::2],p[1::2])),())

def contour(m,i):
 return [(226.6,705.6),
   (225.5,692.2,*m.at(128.4,607.2,102.6,589.2)),
   m.at(88.,578.,98.,556.,119.,562.4),
   m.at(156.1,572.8,229.8,645.2,258.8,673.8),
   (262.3,677.3,268.6,679.4,270.1,673.6),
   (271.,664.,*i.at(220.7,552.1,191.1,512.6)),
   i.at(178.5,495.8,195.4,481.7,214.,494.9),
   i.at(261.,528.6,288.8,619.2,309.6,652.3),
   (*i.at(320.,669.),336.,687.4,348.1,702.5)]
def hand(v,m,i):
 t=contour(m,i)
 v.curve(t+[(341.,698.),(333.,693.8),(322.,694.),(301.,708.4),(280.,699.4),(255.,692.1),(232.,695.),()],CREAM)
 v.curve(t,NAVY,3.11)
 v.curve([(258.8,673.3),(263.,674.,272.,679.,283.,665.),(280.,678.,264.,683.,258.8,673.3),()],NAVY)

INDEX=(288.+681.j,249.+599.j,224.+548.j,202.+505.j)
MIDDLE=(249.+692.j,184.+631.j,145.+599.j,113.+577.j)
# Deliberately different travels. An unfolding at "笑", a smaller
# squeeze on "就" and a gentle return just after the vowel of "好".
FAN=Track(187.81,-.43,188.073,-.564,188.136,-.746,188.258,.13,188.308,.246,
          188.405,.029,188.531,.053,188.74,-.183,188.83,-.128,189.053,.196,
          189.145,.139,189.338,.071,189.65,-.235)
CURL=Track(187.84,.54,188.117,.834,188.33,.079,188.435,.31,188.533,.284,
           188.79,.488,189.12,.076,189.27,.124,189.543,.631,189.66,.751)
def pose(t):
 a,b,c=[FAN(t-d) for d in (0.,.015,.029)]
 h,g,k=[CURL(t-d)for d in (.0,.033,.057)]
 index=Digit(INDEX,(8.76*a-.84*h,9.2*b-2.2*g,9.8*c-2.5*k),(7.*h,11.*g,24.*k))
 a,b,c=[FAN(t-d) for d in (.021,.036,.047)]
 h,g,k=[CURL(t-d)for d in (.019,.038,.067)]
 middle=Digit(MIDDLE,(-7.776*a+.22*h,-8.255*b+.48*g,-8.37*c+1.19*k),(7.*h,18.*g,31.*k))
 return middle,index
def pose_hand(c,t):
 v=Paper(c,t)
 tresses(v)
 hand(v,*pose(t))
