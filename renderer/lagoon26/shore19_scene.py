"""Aboard the paper boat, repeat the kitten's seaside wink once,
on the way into the existing smile. No changes to boat, music, glass
or album. Append after oa_scene on [9480,9660) at 60 fps.
"""
from dataclasses import dataclass,replace
from functools import cached_property
from paper import S,lerp,shape,N,F
from harbour import FUR,INK,Head,PINNA,mix,DARK,FOLD,stroke
from peepstage import Bust
from rp_tint import edge,field
import deckhand as deck

def ramp(t,a,b,c):
 return S(t,a,b)*(1.-S(t,b,c))
def motion(u):
 # The close side is visible from just after the sail clears her cheek.
 return S(u,.211,.608)*(1.-S(u,2.27,3.171))
def lean(u):
 return ramp(u,.566,.952,1.415)
def setdown(u):
 return ramp(u,1.12,1.44,1.917)
def pulse(u):
 return ramp(u,1.177,1.883,2.849)
def shift(t):
 return S(t,.211,.465)*(1.-S(t,2.671,3.171))
def position(h,old):
 # Sideways weight transfer before lifting a paw. The paper then drops
 # under the other shoulder. All these displacements are in hull space.
 z,k,a,g=old(h)
 t=h.u
 q=.585*motion(t)
 bias=lean(t)
 low=setdown(t)
 ease=pulse(t)
 dx=9.48*bias-6.82*low-2.31*ease
 dy=4.83*ramp(t,.463,.704,.973)-3.27*bias+3.78*low+7.23*ease
 side=deck.unit(h.boat[3])
 z+=h.z*q*complex(dx,dy)*side
 a+=q*(1.74*bias-2.436*low)
 yield_x=-4.21*bias+3.41*low+1.07*ease
 z+=h.z*side*(11.87+yield_x)*shift(t)
 z-=h.z*side*1.61j*ease*.585*motion(t)
 a+=q*(-.83*bias+.766*low)
 return z,k,a,g
def mitten(h,i,old):
 z,ang,p,l=old(h,i)
 q=motion(h.u)
 load=.585*q
 if not q:return z,ang,p,l
 lift=l*.327*q
 if i:
  p+=.782*load*ramp(h.u,.621,.986,1.317)
 else:
  p+=.746*load*ramp(h.u,1.222,1.445,1.781)
  v=deck.unit(ang+3.+8.5*l)
  z+=h.z*v*(-6.3-11.4j)*lift
  ang-=10.55*lift
 return z,ang,p,l


class Beam(Head):
 def __init__(self,q,k,draw):
  super().__init__(q)
  self.k=k
  self.draw=draw
 def ear(self,v,s,w):
  k=self.k
  e=self.ears(s)
  p=e.path(PINNA)
  v.path(p,FUR)
  with v.at():
   v.clipshape(p)
   if s>0:
    e.mark(v,((-13.,-125.),(-58.,-61.,-60.,-26.,-65.,3.),
      (7.,-8.),(-25.,-45.,-19.,-96.,-13.,-125.),()),mix(FUR,F,.396*k))
   e.mark(v,DARK if s<0 else FOLD)
  if s<0:edge(v,p,13.,7.,0xffffd887,.72*k)
  edge(v,p,-13.,-5.,0xffdaad98,.29*k)
  v.path(p,INK,w)
 def show(self,v,pen=8.45,beard=True):
  k=self.k
  for s in (-1,1):self.ear(v,s,pen)
  p=self.contour
  v.path(p,FUR)
  edge(v,p,-9.,-17.,0xffc99684,.286*k)
  edge(v,p,17.,9.,0xffffdf9d,.691*k)
  with v.at():
   v.clipshape(p)
   field(v,-114.,-92.,222.,191.,0xffffdb92,.393*k)
  v.path(p,INK,pen)
  self.features(v)
  if beard:
   for a,b,c,w in self.whiskers():stroke(v,a,b,c,w)

 def whiskers(self):
  # Foreshortening is greatest where the nose has turned towards the stay.
  for j,(a,b,c,w)in enumerate(super().whiskers()):
   if j>=3:
    yield a,b,c,w
    continue
   h=2.*b-.5*(a+c)
   def at(x):return a*(1-x)**2+2.*h*x*(1.-x)+c*x*x
   span=1.-self.draw*(.886,1.,.947)[j]
   yield a,at(.5*span),at(span),w

@dataclass(frozen=True)
class Passenger(Bust):
 glow:float=0.
 draw:float=0.
 @cached_property
 def head(self):return Beam(self.pose,self.glow,self.draw)

def profile(u,c):
 # The smile on the pier starts on the eye opposite the dark ear.
 # The sail bends. That lid goes first, then the lifted cheek follows.
 k=motion(u)
 draw=.137*(1.-.47*lean(u)+.24*setdown(u))*shift(u)
 q=c.pose
 l,r=q.left,q.right
 if u>1.016:
  l=1.-S(u,1.169+.162,1.433+.162*.713-.793*.073)
  r=1.-S(u,1.169-.089,1.433-.089-.793*.112)
 cue=ramp(u,1.032,1.199,1.652)
 grin=ramp(u,1.167,1.531,2.21)
 arc=ramp(u,1.093,1.579,2.362)
 pay=ramp(u,1.131,1.417,2.106)
 look=ramp(u,.981,1.266,1.796)
 ear=ramp(u,1.122,1.441,2.037)
 ph=.61*k
 a=k*.709
 q=replace(q,left=l,right=r,
    near=q.near+.776*k*(4.21*cue-2.6*grin),
    far=q.far-2.91*.776*k*cue+3.73*ph*ear,
    yaw=q.yaw+4.83*ph*look,
    pitch=q.pitch+a*(-3.7*cue-4.29*grin+2.91*pulse(u)),
    roll=q.roll+a*(.9*cue-6.25*arc)-2.02*ph*ear,
    target=q.target+a*(.056-.31j)*cue+complex(.31,-.087)*ph*look,
    mouth=q.mouth+.101*k*1.391*pay+.084*ph*look)
 return Passenger(q,c.center,c.size,c.breeze,c.slip,c.angle,c.short,c.pen,.902*k,draw)

def rim(v,h):
 # Contact the paper outside the mast, across the behind-the-paw span only.
 src,dst=deck.railing(h)
 travel=dst-src
 light=.94*motion(h.u)
 if light<.003:return
 length=abs(travel)/h.z
 with v.at(*deck.pair(src),h.z,deck.turn(travel)):
  left=length*.34-.81
  right=length*.5645+3.
  v.line(left,-.06,right,-.06,0xff984c3c,3.46,.482*light*.68)
  v.line(left,2.75,right,2.75,0xffd39258,2.61,.231*light*.68)
def seat(v,h):
 p,r,a,act=deck.position(h)
 z,ang,press,lift=deck.mitten(h,1)
 w=h.z*.859
 dst=z+w*deck.unit(ang)*complex(17.*(1.+.04*press),-33.*(1.-.085*press))
 x,y=deck.pair((dst-p)/deck.unit(a)/r)
 light=.902*motion(h.u)
 c=deck.sailor(h.u,act)
 with v.at(*deck.pair(p),r,a):
  c.ribbons(v)
  depth=10.3*shift(h.u)
  joint=motion(h.u)
  body=[(-78.,8.),(-115.,68.,-119.-.71*depth,118.,-123.-1.41*depth,209.),(x,209.),(x,y),
       (x-1.-3.14*joint,y-28.,x-10.,33.,58.,-4.)]
  shape0=shape(*body,())
  v.path(shape0,FUR)
  if light>.001:
   with v.at():
    v.clipshape(shape0)
    with v.at(*deck.pair(c.center+complex(8.,39.)),c.size):
     v.path(c.head.contour,0xffba725e,.0,.223*light)
   edge(v,shape0,11.,6.,0xffffd384,.716*light)
  v.path(shape(*body[:2]),N,6.52)
  v.path(shape(*body[3:]),N,6.52)

def held(h,i):
 z,ang,press,lift=deck.mitten(h,int(i>0))
 scale=h.z*.859
 frame=(*deck.pair(z),scale*(1.+.04*press),ang,scale*(1.-.085*press))
 k=.94*motion(h.u)
 sink=-1.85*press+1.61*lift
 y=30.4+sink-k*(2.8+3.75*lift+1.76*press)
 end=(-33. if i==1 else -27.+7.*lift)
 # Open crescent at the wrist. The two corners both join the original
 # chest. Draw the support stroke separately from the contact below it.
 bias=.741 if i<0 else .0
 x0=-20.2+k*(5.64+bias*16.2)
 y0=-19.8+4.7*lift+(-2.6-4.01*bias if i<0 else 6.727)*k
 tx=17.+4.53*k
 if i>0:
  # The wrist's incoming tangent points along the shoulder in world space.
  rho=motion(h.u)
  slope=complex((-1.-3.14*rho)/28.,-1.)*deck.unit(deck.position(h)[2]-ang)
  shift_x=12.*slope.real/slope.imag*frame[4]/frame[2]
  tx=lerp(tx,17.+shift_x,rho)
 row=[(x0,y0),
    (-19.-(3.51-3.58*bias)*k,-17.+(1.89 if i>0 else -5.03-8.52*bias)*k,-25.-6.5*k,-14.+(5.48 if i>0 else -1.45-.81*bias)*k,-25.3-7.38*k,-2.-1.1*k),
    (-26.1-7.72*k,9.,-23.1-5.1*k,y-1.4,-10.-2.45*k,y-1.37),
    (-6.,y+1.1,3.,y+1.6,9.5+1.41*k,y-1.32),
    (20.+3.85*k,y-1.15,26.9+4.5*k,18.9-4.19*k,26.+5.14*k,7.6-4.*k),
    (26.+6.*k,-12.4,tx,-21.,17.,end)]
 return frame,row,y,press,lift,k
def paws(v,h):
 rim(v,h)
 for i in (-1,1):
  frame,row,y,press,lift,k=held(h,i)
  path=shape(*row,())
  with v.at(*frame):
   with v.at(.0,.0,float(i),.0,1.):
    if k>0.:
     with v.at():
      v.clip(-72.,-5.,144.,88.)
      with v.at(2.42*i,7.83+3.*lift):
       v.path(path,0xffb45731,.0,k*(.224-.142*lift))
      with v.at(1.56*i,4.77):
       v.path(path,0xff723739,.0,k*(.167-.126*lift))
    v.oval(1.7,20.7-1.7*press,55.,28.,0xffba6439,.12*(1.-lift*.85)*max(0.,1.-k))
    v.path(path,FUR)
    if k>0.:
     with v.at():
      v.clip(-64.,-8.,128.,88.)
      edge(v,path,-2.*i,-6.,0xffc49987,.416*k)
    v.path(shape(*row),N,5.36)
    for j in (-1,1):
     x=(9.76+1.8*k)*j
     v.curve([(x,y-1.21),(x-2.8-1.4*k,y-6.,x-3.1-1.6*k,y-11.,x-1.3-.21*k,y-15.+1.37*k),
      (x+.51,y-13.,x+1.23+1.7*k,y-5.,x+2.3,y-1.62)],N)


def install():
 if getattr(deck,'_shore19',False):return
 pos,sail,mitten0,oldseat,oldpaws=deck.position,deck.sailor,deck.mitten,deck.seat,deck.paws
 def pose(h):
  return position(h,pos) if .211<h.u<3.171 else pos(h)
 def build(u,t):
  c=sail(u,t)
  return profile(u,c) if .211<u<3.171 else c
 def mitt(h,i):
  return mitten(h,i,mitten0) if .211<h.u<3.171 else mitten0(h,i)
 def torso(v,h):
  return seat(v,h) if .211<h.u<3.171 else oldseat(v,h)
 def tips(v,h):
  return paws(v,h) if .211<h.u<3.171 else oldpaws(v,h)
 deck.position,deck.sailor,deck.mitten,deck.seat,deck.paws=pose,build,mitt,torso,tips
 deck._shore19=True
