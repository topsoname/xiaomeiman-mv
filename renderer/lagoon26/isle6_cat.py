"""The sun winks, the kitten recognises it, and the two laugh.
The existing head, collar and smile retain their original pivots."""
from paper import *
from indicate import xy,turn
from dataclasses import replace
from cmath import phase
from relay import tint,pool
import glee as g
import harbour as h
from isle6_sea import CLOSE
START=110.888
_day=g.sol
_old_cat=g.cat
_whiskers=g.cheeks
def reply(v,u,o,appears=1.):
 if not START<=v.t<CLOSE:return _day(v,u,o,appears)
 w=u-.122*S(u,1.166,1.439)*(1.-S(u,1.856,2.589))
 z=o.sun(u)
 with v.at(*xy(z-o.sun(w))):_day(v,w,o,appears)
 k=S(u,.0,.334)
 laugh=event(u,1.496,.597)
 with v.at(*xy(z),o.radius/90.,-3.8+4.7*event(u,.796,.416)):
  v.arc(.0,.0,84.34,207.,31.+9.*laugh,0xffffbd77,3.11,k*(.56+.19*laugh))
  v.arc(.0,.0,84.34,245.+9.*laugh,6.4,0xffffdac6,2.54,.63*k)
  pool(v,48.,9.,17.,11.,C,.147*k)
def lashes(v,s,o,look,u):
 # Both iris reflections stay behind the rising lower lid.
 # Draw in the same local frame as kitlook.iris.
 k=S(u,.19,.484)*(1.-S(u,1.19,1.393))*S(o,.486,.922)
 if k<.003:return
 p=look.real*3.95
 y=1.6*look.imag-2.84
 h=event(u,.776,.44)
 with v.at():
  # Clip against the inside of the lashes, not the outer eye. The
  # larger gleam would otherwise overprint the thin far eyelid.
  width=11.59+1.38*o
  blink=S(o,.69,.0)
  v0=3.54*(1.-o)+.37
  size=2.04+10.4*o
  a=(-width,v0+1.18)
  b=(width+.27,v0-.99*blink)
  a1=(-width+.68+4.6*blink,v0-1.21*size)
  b1=(width-.95-4.6*blink,v0-1.2*size)
  f=S(o,.002,.895)
  a2=lerp(a1[0],-width+4.,f),lerp(a1[1],v0+size*.451,f)
  b2=lerp(b1[0],width-2.42,f),lerp(b1[1],v0+size*.451,f)
  v.c.scale(float(s),1.)
  v.clipshape(shape(a,(*a1,*b1,*b),(*b2,*a2,*a),()))
  v.c.scale(float(s),1.)
  with v.at():
   clip=sk.Path()
   clip.addOval(xywh(p,y,18.59,24.73))
   v.clipshape(clip)
   # The dark water goes blue near the horizon and catches light in
   # short horizontal marks, just as in the porthole.
   v.curve([(p-9.,y+1.48),(p-4.1,y+1.87,p+.12,y+2.09,p+9.6,y+.17),
      (p+8.27,y+4.32,p+3.12,y+5.39,p-5.84,y+4.81),
      (p-8.61,y+4.22,p-9.,y+2.8,p-9.,y+1.48),()],0xff5992ca,a=(.182+.106*h)*k)
   # Upright gleam across a moving pupil. The small dot is still the
   # one in the original design.
   xx=p+3.42
   yy=max(y-2.44,-7.28*o)
   pool(v,xx,yy,6.18,6.35,P,k*(.314+.365*h))
   v.oval(xx,yy,4.66*o,5.93*o,0xffffedb9,k)
   v.oval(xx-.73,yy-.733,2.54,2.76,WH,k)
   v.line(p+.86,y+2.53,p+3.9,y+2.19,J,.62,.667*k)
   v.line(p+3.,y+3.62,p+4.77,y+3.5,L,.36,.643*k)
   if h>0.:
    v.star(xx-.24,yy+.443,4.7*h,WH,h*k,-12.,1.12)
def chine(v,path,dx,dy,color,k):
 if k<=.001:return
 with v.at():
  v.clipshape(path)
  v.c.translate(dx,dy)
  v.clipshape(path,True)
  v.all(color,k)
class Looking(g.Head):
 def __init__(self,q,u):
  super().__init__(q)
  self.u=u
  self.fill=S(u,.063,.413)
 def eye(self,v,s,level):
  super().eye(v,s,level)
  q=self.q
  e=self.facial
  center=e(80.7*s,-9.7+q.lift*4.)
  slope=e(80.7*s+4.,-9.7)-e(80.7*s-4.,-9.7)
  ax=degrees(phase(slope))+s*(1.8+4.37*sin(radians(q.yaw)))
  with v.at(*xy(center),3.44*abs(slope)/8.,ax,3.36*(1.+.033*q.lift)):
   lashes(v,s,level,q.target,self.u-.016*s)
 def ear(self,v,s,w):
  e=self.ears(s)
  p=e.path(h.PINNA)
  v.path(p,h.FUR)
  a=event(self.u,.8,.43)
  chine(v,p,-14.7,5.73,0xffffd38d,(.491+.171*a)*self.fill)
  with v.at():
   v.clipshape(p)
   e.mark(v,h.DARK if s<0. else h.FOLD)
  v.path(p,h.INK,w)
 def stage(self,v):
  for s in (-1,1):self.ear(v,s,8.13)
  v.path(self.contour,h.FUR)
  k=self.fill
  chine(v,self.contour,-9.4,8.91,0xffffd38d,.421*k)
  chine(v,self.contour,9.1,-9.7,0xfff4c9a3,.455*k)
  v.path(self.contour,h.INK,8.13)
  self.features(v)
def cheeks(head):
 # Give the far whiskers some negative space as the cheeks turn. The
 # tips carry on just a little after the muzzle comes to rest.
 u=head.u
 for j,(a,b,d,w) in enumerate(_whiskers(head)):
  i=j%3
  left=j<3
  lag=u-.018*i-(.0 if left else .026)
  r=S(head.q.yaw,2.,22.) if left else .0
  extra=-r*(13.5+3.4*i) if left else -4.2*S(u,.287,.51)
  wave=(-4.-1.91*i)*event(lag,.845,.328)+3.4*event(lag,1.102,.23)
  wave+=(-3.67+.7*i)*event(lag,1.421,.403)
  z=complex(extra,wave)*turn(head.q.roll*.511)
  yield a,b+z*.413,d+z,w
def glance(o,u):
 q=o.pose(u)
 catch=event(u,.812,.391)
 hear=event(u,.819,.322)
 bounce=event(u,1.074,.224)
 g=complex(.16,-.15)*catch
 near=q.near+3.79*hear-1.89*bounce
 far=q.far-1.79*event(u,.904,.347)+.68*event(u,1.126,.294)
 return replace(q,near=near,far=far,target=q.target+g,
   roll=q.roll-1.57*catch+.28*bounce,
   mouth=q.mouth+.079*event(u,.861,.391))
def kerchief(q,u):
 c=g.scarf(q,u)
 # One short, delayed ripple as the head rises into the sunlight.
 a=event(u,.332,.384)
 b=event(u,.477,.387)
 r=event(u,1.474,.462)
 d=event(u,1.709,.414)
 return replace(c,wind=c.wind+.38*a-.21*b-.26*r+.16*d,
    rise=c.rise+.28*a-.51*b-.445*r+.12*d,
    tip=c.tip+.47*b-.14*event(u,.733,.378)-.39*d,
    lag=c.lag+.22*b-.31*d)
def card(v,u,o):
 if not START<=v.t<CLOSE:return _old_cat(v,u,o)
 q=glance(o,u)
 pose=Looking(q,u)
 with v.at(*xy(o.head(u)),o.size):
  cloth=kerchief(q,u)
  chest=shape((-116.,65.),(-116.,183.,-133.,304.,-146.,392.),
      (212.,397.),(185.,255.,131.,161.,119.,73.),())
  v.path(chest,h.FUR)
  k=pose.fill
  chine(v,chest,-15.,3.88,0xffffda96,.443*k)
  with v.at():
   v.clipshape(chest)
   with v.at(.0,.0,1.,cloth.angle):
    v.curve([(-141.,91.),(-86.,119.,52.,127.,119.,71.),
      (129.,177.),(76.,213.,-44.,212.,-103.,165.),
      (-136.,132.,-138.,121.,-141.,91.),()],0xffffab77,a=.491*k)
  v.path(chest,h.INK,8.32)
  g.tails(v,cloth)
  g.collar(v,cloth,.0j)
  g.knot(v,cloth)
  with v.at(*xy(cloth.root),1.,.583*cloth.angle+cloth.wind*.97):
   v.curve([(-14.,-29.),(-3.,-35.,12.,-36.,20.,-29.),
      (27.,-24.,31.,-17.,31.,-11.),(21.,-23.,4.,-30.,-14.,-29.),()],0xffffab76,a=.733*k)
  pose.stage(v)
  for a,b,d,w in cheeks(pose):g.stroke(v,a,b,d,w)
def install():
 if getattr(g,'_isle6_cat',False):return
 g._isle6_cat=True
 g.sol=reply
 g.cat=card
