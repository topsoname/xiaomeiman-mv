"""The soft upper paw, its pressure on silk, and the delayed response of the
other two bows. All centres and stitch marks ride the same tension curve."""
from paper import *
from indicate import xy,turn
from dataclasses import dataclass
import haberdashery as h
from haberdashery import mitten,Silk
import spool,pinwhorl
from stitch_stage import mount
BEGIN=120.552
DONE=123.219
def moment(u):
 # The elbow has a fractional hold at the apex. Paw contact at 121.67,
 # the broad part of the pad at 121.74, release into a smile after that.
 return u-.058*S(u,.962,1.345)*(1.-S(u,1.488,1.771))
class Joined(mitten.Arm):
 def curve(self,ops):
  p=super().curve(ops)
  if ops[:2]!=mitten.OUTLINE[:2]:return p
  x=self.blend*(.21+.79*self.g.home)*(1.-.47*self.g.high)
  if x<=.00001:return p
  q=[complex(v.x(),v.y())for v in p.getPoints(p.countPoints())]
  q[0]+=17.*x
  q[1]+=(14.-9.j)*x
  q[3]-=(16.+5.j)*x
  q[4]-=(7.+2.j)*x
  lead=q[3]-q[4]
  q[2]+=(lead/abs(lead))*27.*x-(16.+5.j)*x
  s=sk.Path();j=0
  for verb in p.getVerbs():
   if verb==sk.Path.kMove_Verb:s.moveTo(*xy(q[j]));j+=1
   elif verb==sk.Path.kCubic_Verb:
    s.cubicTo(*xy(q[j]),*xy(q[j+1]),*xy(q[j+2]));j+=3
   elif verb==sk.Path.kLine_Verb:s.lineTo(*xy(q[j]));j+=1
   elif verb==sk.Path.kClose_Verb:s.close()
   else:raise ValueError(verb)
  assert j==len(q)
  return s
def arm(u):
 p=complex((h.X(u)-1351.)*.69,(h.Y(u)-464.)*.527)
 m=Joined(mitten.pose(moment(u),p))
 m.blend=1.-S(u,2.536,2.966)
 return m
def pulse_at(u,x):
 # First the bow on the right, then a smaller wave runs back down the silk.
 distance=max(0.,1045.-x)
 age=u-1.504-distance/1778.
 if age<.0 or age>.748:return .0
 strength=13.4*exp(-distance/740.)*S(distance,17.,224.)
 return strength*(event(age,.0,.267)-.474*event(age,.189,.321)+.186*event(age,.422,.307))
def slope(u,x):
 return degrees(atan2(pulse_at(u,x+9.)-pulse_at(u,x-9.),18.))
def anchor(x,y,u):
 return (x,y+pulse_at(u,x))
def thread(v,u):
 if u<1.384 or u>=2.981:return spool.strand(v,u+h.ZERO)
 w=moment(u)
 k=mitten.PUSH(w)
 z=spool.centre(h.ZERO+u)
 def p(x,y):return anchor(x,y,u)
 strand=shape(p(-36.,834.),(*p(128.,766.),*p(275.,815.),*p(398.,842.)),
   (*p(511.,866.),*p(599.,823.),*p(713.,795.)),
   (*p(838.,764.),*p(904.,772.),*p(1045.,805.+14.*k)),(1334.,930.,1938.,929.,*xy(z)))
 v.path(strand,R,4.5)
 n=sk.PathMeasure(strand,False)
 width=sk.PathMeasure(shape(*spool.POINTS),False).getLength()/77.
 for i in range(77):
  a,b=n.getPosTan(min(n.getLength(),(i+.5)*width))
  v.bar(a.x()-b.y()*19.,a.y()+b.x()*19.,10.8,degrees(atan2(b.y(),b.x())),N,2.72)
@dataclass(frozen=True)
class Pressed(Silk):
 glint:float=.0
 @property
 def accent(self):
  return mix(super().accent,C,.341*self.glint)
def bows(v,u):
 if u<1.384 or u>=2.981:return h.jewels(v,u)
 w=moment(u)
 for i,(x,y,r,k)in enumerate(h.bows(w)):
  tension=pulse_at(u,x)
  form=h.fold(w) if i==2 else .0
  spin=.57*slope(u,x)
  catch=event(u,1.479,.311)if i==2 else .625*abs(tension/10.3)
  silk=Pressed((J,N,R)[i],i*.23-.3,.4+.0047*tension,.07-.0028*tension,glint=catch)
  with v.at(x,y+tension,k,r+spin):silk.both(v,form)
def portrait(v,u):
 z=complex(h.X(u),h.Y(u))
 with v.at():
  v.disc(*xy(h.HOOP),h.RADIUS+.05)
  h.bust(v,u)
 bows(v,u)
 mitten.outline(v,arm(u))
 with v.at(*xy(z),h.SIZE):
  g=h.expression(u);c=h.cloth(g,u)
  h.tails(v,c);h.collar(v,c,.0j);h.knot(v,c)
  face=h.Head(g);face.show(v,8.23,False)
  for a,b,d,w in h.tips(face):h.stroke(v,a,b,d,w)
def stage(v):
 t=v.t;u=t-h.ZERO
 v.all(C)
 thread(v,u);h.hoop(v,u);portrait(v,u)
 spool.flower(v,t);h.labels(v,u)
 if t>=122.579:pinwhorl.glint(v,t)
def rate(t):
 if 121.031<t<122.463:return (5 if 121.538<t<121.863 else 3,.183)
def install():mount('palm',BEGIN,DONE,stage,rate)
