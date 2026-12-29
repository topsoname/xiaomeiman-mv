"""An almost weightless check, the pressure of the pad, and the spring.
The visible overlap of the near tufts with the far rim precedes contact
by about three frames, not the nine frames of the original trajectory.
"""
from paper import *
from indicate import keys,xy
import detent, cabinet, shorepaw as paw, kitlook as fur
from surf6_glass import MARK,END,ramp,tint
FIRST=184.94979-MARK
SOFT=185.02010-MARK
SHOT=185.59033-MARK
RETURN=185.6661-MARK

def windup(u):
 # The arm arcs up inside the two controls. The paw first clears the
 # knurled wheel and only then comes forward over the red shutter.
 x=keys(u,((1.875,-136.,0.),(2.193,-136.7,-3.),
    (2.263,-146.,-321.),(2.397,-205.,-323.),(2.518,-224.,0.),(2.639,-223.,0.)))
 y=-91.-160.*S(u,1.891,2.381)-10.3*event(u,2.172,.457)
 return x,y
class Travel(detent.Travel):
 def __init__(self,c):
  super().__init__(c)
  if -.339<c<=.208:
   x,y=windup(c+2.687)
   self.x=x+3.8*self.ready
   self.y=y-6.51*self.ready
   self.gap=-225.-self.y
   return
  if not .208<c<END-MARK:return
  # Do not let the approaching camera consume the last beat of air.
  # The wrist leads, the pads roll from the middle toe, the shoulders
  # settle after the face has stopped moving.
  air=keys(c,((.208,26.,.0),(.313,28.63,4.6),(.409,27.12,-19.7),
    (.49,23.41,-82.),(.542,16.26,-229.),(.577,6.32,-311.),
    (FIRST,0.,0.)))
  leave=S(c,RETURN-.01,RETURN+.226)
  self.gap=air+6.51*self.ready+31.5*leave-5.3*S(c,1.57,1.87)
  at=S(c,FIRST,SOFT)
  full=S(c,1.106,SHOT)
  self.down=.34*at+.66*full+.014*event(c,SOFT,.11)-.013*event(c,.828,.149)
  # The light mechanism rebounds faster than the paw. No second tap.
  if c>RETURN-.028:self.down=max(-.014,detent.decay(c-RETURN+.028,51.,.804))
  self.press=.217*at+.321*event(c,FIRST-.008,.165)+.503*full+.28*event(c,1.143,.175)
  self.press*=1.-S(c,RETURN-.022,RETURN+.138)
  self.y=-225.+13.*self.down-self.gap
  self.sit=at
  self.full=full
  self.z-=6.32*leave

_portrait=cabinet.portrait
def portrait(t):
 f,r,q=_portrait(t)
 if 185.768<t<END:
  # The close portrait had a second invisible lower key on the wrist.
  # Let the pads clear the cap once and settle above it as the cat
  # shifts its weight off that leg to follow the loose pin.
  relax=S(t,185.768,186.063)
  r.y-=22.51*relax
  r.x+=18.31*relax
 return f,r,q

_fur=paw.Sleeve.fur
def forecoat(s,v):
 if not 183.541<=v.t<END or s.tuft is None:return _fur(s,v)
 t=v.t
 q=s.h
 v.path(s.path,fur.FUR)
 with v.at():
  v.clipshape(s.path)
  # Warm light returned by the release touches the same underside as
  # the deformed silhouette. The edge inks are drawn last on both passes.
  k=S(t,183.707,184.39)
  glint=k*(.59+.41*S(t,184.801,184.95)-.41*S(t,185.734,185.964))
  m=s.scale
  with v.at(*xy(s.point),m):
   ramp(v,-46.,-25.,89.,38.,[(.0,-21.),(.0,6.)],
      [tint(0xfff9b86d,0.),tint(0xffffac78,.109*glint),tint(0xffe58262,.381*glint)],
      [.0,.334,1.])
  # Small, soft occlusion under the cheek. It belongs to the whole
  # shoulder, and ends at the scarf rather than forming a separate cuff.
  with v.at(*xy(q.head),q.s,q.tilt):
   side=4.*sin(radians(q.yaw))
   v.curve([(61.,9.),(61.,36.,29.,49.,side,49.),
      (-35.,49.,-62.8,31.,-61.,9.),()],0xffe3ad7f,a=.328*k)
 v.path(s.path,fur.INK,5.22*s.scale)
 s.tuft.ink(v,fur.INK)
_enter=paw.enter
def enter(q,*args):
 from types import SimpleNamespace
 from capsole import Fringe
 if args:return _enter(q,*args)
 u=q.t
 x,y=windup(u)
 # The paw starts behind the deck, rises over the dial and comes forward
 # at the top of the arc, before the oblique angle reveals its depth.
 z=-134.+81.*S(u,2.214,2.345)
 r=SimpleNamespace(x=x,y=y,z=z,gap=-225.-y,press=.0,t=u-2.687,ready=.0,hold=.0)
 s=paw.Sleeve(q,complex(x,y),1.,0.,0.,0.,.64*S(u,2.106,2.349),
   tuft=Fringe(paw.Straight(),r))
 k=S(u,1.92,2.061)*(1.-S(u,2.227,2.349))
 if k>.001:
  # While the arm clears the turn wheel it is strongly foreshortened.
  # Change to a single continuous dorsal arc, subdivided into two
  # cubics so it can unfold into the longer held pose without a cusp.
  d,_,_,_,_,_,last=s.upstroke
  e=d+36.-1.j
  g=last+complex(-31.,.62*(d-last).imag+15.)
  de,eg,gh=(d+e)*.5,(e+g)*.5,(g+last)*.5
  p,q1=(de+eg)*.5,(eg+gh)*.5
  center=(p+q1)*.5
  s.upstroke=tuple(lerp(old,new,k)for old,new in zip(s.upstroke,(d,de,p,center,q1,gh,last)))
  arc=s.upstroke
  ops=[]
  for verb,pts in s.path:
   if verb==sk.Path.kClose_Verb:ops.append(());continue
   cells=pts if verb==sk.Path.kMove_Verb else pts[1:]
   ops.append(tuple(x for node in cells for x in (node.x(),node.y())))
  ops[2]=paw.arc(*arc[1:4])
  ops[3]=paw.arc(*arc[4:])
  s.path=shape(*ops)
 return s
_mount=paw.mount
_contact=paw.contact
def mount(q,f,r,*args):
 s=_mount(q,f,r,*args)
 s.touches=r.gap<22.
 return s
def contact(v,s):
 # The second pass is needed only over the top. Double-inking the
 # fingers in mid-air otherwise darkens them at the start of the dolly.
 if not getattr(s,'touches',True):return
 _contact(v,s)
def install():
 if getattr(detent,'_surf6_press',False):return
 detent._surf6_press=True
 detent.Travel=cabinet.Travel=Travel
 cabinet.portrait=portrait
 paw.Sleeve.fur=forecoat
 paw.enter=enter
 paw.mount=mount
 paw.contact=contact
