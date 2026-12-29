"""Window only. Keep the six vertices and full reach of the existing
breakwater. Let the lit outer shelf take the colour of the water while
the dark bevel ends clear of the steamer's after cabin."""
import clarity28 as glass
from paper import D,shape
from rp_tint import gradient
from math import sin,cos
_base=glass.ground
_outline=((-92.,188.),(-58.,154.),(-2.,149.),(96.,173.),(280.,176.),(304.,183.))
class Shelf:
 def __init__(self,v):self.v=v
 def __getattr__(self,name):return getattr(self.v,name)
 def poly(self,points,*args,**kw):
  v=self.v
  if len(points)!=6 or tuple(points)!=_outline:return v.poly(points,*args,**kw)
  # Project the break in the upper plane down the bevel. The colour
  # change is registered on the rock, not on a particular time/boat x.
  x,y,dx,h=143.,173.72,72.,27.
  q=dx*h/(dx*dx+h*h)
  gradient(v,(x,y),(x+q*h,y-q*dx),
           [D,D,0xff325799,0xff4879ce,0x004879d2],
           [0.,.018,.047,.63,1.],shape(*points,()))
  # Tiny slivers at water level follow the existing waterline's phase.
  a=v.t*2.731
  d=sin(a*.841+.62)
  e=cos(a*.743+1.83)
  v.poly([(141.,173.76),(206.+3.*e,174.9),(184.,176.7+d*.31),(158.,176.41)],0xff83a8e0,a=.81)
  v.poly([(144.+5*d,184.75),(176.,183.13),(205.+6.*e,182.41),(198.,183.58)],0xff97b6e8,a=.68+d*.176)
  v.poly([(151.,187.4+d*.65),(182.+7.*e,186.5),(192.+6.*e,186.8),(158.,188.3+d*.65)],0xffb6d1f8,a=.454-d*.147)
def ground(v,l):
 return _base(Shelf(v) if 46.279<v.t<50. and not l.wide else v,l)
def install():
 glass.ground=ground
