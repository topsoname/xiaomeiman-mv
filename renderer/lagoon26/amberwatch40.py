"""A warm reflection, held behind the regular cool key. The image of
the minute hand is made legible at video scale by giving each tip a broad nib.
The reflection has its own motion, but the pupil and lid stay in charge."""
from reefshine40 import *
import reefshine40 as sketch
from dataclasses import dataclass
@dataclass(frozen=True)
class Etching:
 scale:float
 chime:float
 roll:float
 blue:float
 light:float
 drop:float
 ruby:float
 lens:float
profiles=[
 Etching(.25,1.,.41,.147,.646,.84,.5,1.),
 Etching(.137,.908,.52,.087,.641,.25,.34,1.),
 Etching(.214,1.24,.63,.084,.617,.641,.37,1.08),
 Etching(.333,1.241,.57,.118,.691,.67,.4,1.06),
 Etching(.09,1.124,.781,.141,.773,.71,.39,1.21),
 Etching(.174,1.216,.891,.069,.83,.619,.36,1.16),
 Etching(.17,1.126,.71,.122,.816,.0,.237,1.093),
 Etching(.214,1.198,.792,.0,.837,.734,.24,1.039),
 Etching(.186,1.203,.841,.087,.812,.295,.307,1.088),
 Etching(.202,1.177,.836,.108,.84,.358,.338,1.12),
 Etching(.223,1.234,.853,.082,.828,.435,.312,1.081)]
def draw(v,f,s,q,look,c):
 pts,lit=exposure(f,s)
 p=pts[0]
 w=smooth(f)
 rise=S(f,5079.52,5086.92)
 hit=S(f,5082.38,5090.1)*(1.-S(f,5093.,5099.38))
 a=rise*(1.-S(f,5093.55,5097.68))
 warmth=S(lit,3.,113.)
 life=S(f,5078.,5089.12)*(1.-S(f,5107.6,5125.12))
 u=look.real*3.95
 y=look.imag*1.6-2.84
 shift=np.array([-5.1,2.88])
 pos=shift+(p-shift)*w*q.scale
 pos[1]+=q.drop*w
 # Use the same crease as the white mark above but turn the grazing
 # highlight along the lower cup. It stops short of the feathered edge.
 with v.at(u*s,y,float(s),0.,1.):
  v.clipshape(ovalpath(.0,.0,18.66,24.85))
  if q.blue>.0:
   d=q.blue*w
   v.curve([(-10.,1.82),(-5.65,3.31,4.76,4.09,10.,1.29),(10.,13.),(-10.,13.),()],0xff79a5ff,a=d)
   v.curve([(-3.24,3.53),(.14,3.936,3.46,3.284,5.78,2.89),
      (3.16,3.721,.12,4.12,-3.24,3.53),()],0xffffe2ab,a=2.38*d)
  pen=mix(c,0xffffdb81,q.ruby*life*(.5+.5*warmth))
  g=1.-.493*a
  # Relative, projected disk and star offsets from the very same post.
  cell=pts[65:]-p
  if warmth*w>.001:
   v.path(polygon(pos+cell*q.lens*1.411),0xffffbf58,a=w*warmth*q.ruby*.553)
   v.path(polygon(pos+cell*q.lens*1.169),0xffffcb68,a=w*warmth*q.light)
  if a>.0001:
   branch=pts[1:65]-p
   p0,p1=branch[0],branch[16]
   sub=np.asarray([p0,p1]).T
   scale=np.linalg.norm(sub,axis=0)
   # Lay a brush across the projected major axis. Retain just the
   # projected shear needed to follow the turning star at this size.
   norm=sub/scale
   U,S0,B=np.linalg.svd(norm)
   M=(U@B)@np.linalg.inv(sub)
   r=2.79*q.chime*(.86+.14*hit)
   b=branch@M.T
   off=q.roll*b*r+(1.-q.roll)*branch*9.2*q.chime
   v.path(polygon(pos+off*1.213),0xffffae4c,a=.366*a)
   v.path(polygon(pos+off),mix(0xffffbc52,0xffffeeac,.66*hit),a=a*q.light*1.12)
  amp=1.-.272*a
  v.oval(*pos,3.22*amp,3.68*amp,pen,g)
  if life>.001:v.dot(*pos,1.217-.366*a,0xfffffcf0,life*.961)
class Window(sketch.Enamel):
 def oval(self,x,y,w,h,c,*args,**kw):
  if abs(w-3.22)<.0001 and abs(h-3.68)<.0001 and c==GLOW:
   return draw(self.v,self.v.t*60.,self.s,self.k,self.p,c)
  return self.v.oval(x,y,w,h,c,*args,**kw)
def apply(index):
 previous=harbour.iris
 if getattr(previous,'_pearl40',False):return
 def iris(v,s,a,p,h):
  if 5071.87<v.t*60.<5129.72 and a==1.:
   return previous(Window(v,s,a,p,profiles[index]),s,a,p,h)
  return previous(v,s,a,p,h)
 iris._pearl40=True;harbour.iris=iris
def install():apply(8)
