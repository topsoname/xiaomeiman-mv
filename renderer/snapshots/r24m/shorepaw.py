"""The visible paw is part of a single shoulder and chest contour.
Keep the position of the three toe tufts independent of the shoulder.
"""
from paper import *
from indicate import xy,turn
from kitlook import INK,FUR
def arc(a,b,c):return (*xy(a),*xy(b),*xy(c))
def unit(z):return z/max(.001,abs(z))

class Sleeve:
 def __init__(self,q,p,m,press,sag,curl,fullness=.64,crook=.66,tuft=None):
  # The local frame stays horizontal to the button. The wrist is free to
  # flex while the pad compresses against the projected cap.
  def foot(x,y):
   return p+complex(x*(1.+.084*press),y*(1.-.122*press))*m
  def rib(x,y):return q.head+complex(x,y)*q.s
  self.foot=foot
  self.tuft=tuft
  self.press=press
  self.scale=m
  self.h=q
  self.point=p
  self.anchor=rib(-29.,33.)
  self.chest=rib(24.,76.)
  self.under=rib(-12.,129.)
  wh=S(q.t,2.047,2.454)
  a=foot(-43.,-31.)
  b=foot(-43.,-54.6)
  c=foot(-27.2,-76.)
  d=foot(-2.,-76.)
  e=foot(26.,-78.-curl)
  g=foot(46.-4.*sag,-65.-curl-8.*sag)
  high=foot(68.-5.*sag,-44.-curl-10.*sag)
  lo=foot(40.,-16.-1.8*sag)
  # Upper curve slides under the cheek, just before the shoulder blade
  # rises. The two silhouettes overlap well beyond the whisker fan.
  k=wh*fullness
  shoulder=rib(-21.,12.7-6.*k)
  joint=rib(-35.,52.)
  lead=lerp(joint,high+m*complex(18.+3.*k,18.-7.*sag),wh)
  support=lerp(rib(-52.,44.),shoulder-complex(38.,-6.-13.*k)*m,wh)
  raise_wrist=S(q.t,3.013,3.16)*(1.-S(q.t,3.358,3.536))
  high-=m*raise_wrist*3.3j
  lead-=m*raise_wrist*4.1j
  support-=m*raise_wrist*2.9j
  end=rib(48.,23.)
  br=rib(77.,128.)
  # The return swing is a continuation of the armpit, all the way
  # down to the belly. Never ink an end-cap inside the chest.
  pit=rib(-37.-1.*k,80.)
  lift=max(0.,(lo-pit).imag/m+21.)
  pit+=m*lift*1.j
  belly=rib(-13.,128.)+1.j*lift*m
  # The back edge of the elbow is below the camera deck. Its height
  # can lag the upward movement of the head without stretching the paw.
  raised=S((p-q.head).imag/m,52.,114.)
  elbow=lerp(pit,foot(118.-6.*sag,67.-26.*sag-13.*raised),wh)
  elbow+=m*wh*complex(-4.3*crook,4.7*crook)
  pit=lerp(pit,elbow+m*(10.1+25.j),wh)
  wrist=lo-2.69*m+5.45j*m
  low=lo+m*(2.77+4.18j)
  brush=unit(1.+2.243j-.43j*sag)
  ret=m*unit(wrist-lo)
  off=wh*(1.-.302*sag)
  u=unit((1.+.619j)*(1.-wh)+(.89+.567j)*wh)
  p1=low+m*(21.41+6.72*off)*brush
  p2=elbow-(.27+.117*wh)*abs(elbow-low)*unit(1.+.16j+.209j*off)
  # Bend the wrist while it is lifted. With the return curve swept
  # left-to-right, it passes BEHIND the corner of the rewind wheel.
  flex=(.814-.039*crook)*wh*(1.-S(q.t,3.03,3.219))
  p1+=m*flex*(4.-1.j)
  p2+=m*flex*(12.-14.j)
  elbow+=m*flex*(1.-8.j)
  self.upstroke=(d,e,g,high,lead,support,shoulder)
  self.lowstroke=(low,p1,p2,elbow)
  path=[xy(a),arc(b,c,d),arc(e,g,high),
    arc(lead,support,shoulder),
    arc(rib(-6.,9.),rib(37.,12.),end),
    arc(rib(64.,41.),rib(73.,82.),br),xy(belly),
    arc(belly-18.*q.s*(1.+.5j),pit+24.j*q.s,pit),
    arc(pit-14.j*m,elbow+9.*m*u,elbow),
    arc(p2,p1,low),
    arc(low-5.29*m*brush,wrist-5.17*ret,wrist),
    arc(wrist+ret*3.5,foot(27.,0.),foot(0.,0.)),
    arc(foot(-28.,0.),foot(-43.,-9.),a),()]
  self.divider=lo.real
  if tuft is not None:path[-3:-1]=tuft.edge(a,wrist,unit(ret))
  self.path=shape(*path)
 def fur(self,v):
  v.path(self.path,FUR)
  v.path(self.path,INK,5.22*self.scale)
  if self.tuft is not None:
   self.tuft.ink(v,INK)
   return
  p=self.foot
  for i in (-1.,1.):
   v.curve([xy(p(i*14.,-2.7)),(*xy(p(i*14.+1.,-8.)),*xy(p(i*14.5+1.,-15.+2.*self.press)))],INK,2.9*self.scale)
 def draw(self,v):
  from notice import band
  self.fur(v)
  band(v,self.h)
def mount(q,f,r,*args):
 p=f.vec(r.x,r.y,r.z)
 m=f.weight(r.x,r.y,r.z)
 sag=.71*r.down+.29*r.sit
 h=3.6*r.ready+6.*r.hold
 from capsole import Fringe
 return Sleeve(q,p,m,r.press,sag,h,*args,tuft=Fringe(f,r))
class Straight:
 A=np.array(((1.,0.,0.,0.),(0.,1.,0.,0.),(0.,0.,0.,1.)))
 def vec(self,x,y,z):return complex(x,y)
 def weight(self,x,y,z):return 1.
def enter(q,*args):
 from capsole import Fringe
 from types import SimpleNamespace
 u=q.t
 swing=S(u,1.88,2.335)
 rise=S(u,2.001,2.466)
 x=-136.-87.*swing-6.*event(u,2.046,.426)
 y=-91.-160.*rise-8.*event(u,2.232,.392)
 r=SimpleNamespace(x=x,y=y,z=-53.,gap=-225.-y,press=.0,t=u-2.687,ready=.0,hold=.0)
 return Sleeve(q,complex(x,y),1.,0.,0.,0.,*args,tuft=Fringe(Straight(),r))

def contact(v,s):
 # Only the pad lies on top of the cap. The joint and the return edge
 # stay behind the deck even at the lowest stop.
 with v.at():
  m=s.scale
  c=s.point
  v.clip(c.real-53.*m,c.imag-26.*m,s.divider-c.real+53.*m,41.*m)
  s.fur(v)
