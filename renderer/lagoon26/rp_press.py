"""Hand-drawn pressure arcs and a cast that travels towards the paw."""
from paper import *
from rp_tint import gradient,field,edge,brush
import imprint as mark

def contact(u):
 # Keep the metrical impact and the little drag of the paper. Start the
 # release 42 ms earlier so all four toe beans can be read before the iris.
 return u-.0255*S(u,.887,1.033)

class Foot(mark.Foot):
 def __post_init__(self):
  super().__post_init__()
  u=contact(self.u)
  f=self.bear
  hang=event(u,.366,.402)
  take=event(u,.299,.464)
  rise=event(u,.988,.371)
  self.angle+=2.8*take+3.2*rise
  self.x-=17.*take+11.*rise
  self.y-=10.*hang
  self.sx*=1.036+.038*f+.032*rise
  self.sy*=.997-.049*f+.058*rise
  self.bend+=.043*hang+.087*f-.046*rise

 def contours(self):
  # Compression widens the four toes but stops at the wrist. A shared
  # tangent on both sides keeps the foreleg planted on the desk.
  base,roots=super().contours()
  def profile(a):
   out=[]
   for x,y in zip(a[0::2],a[1::2]):
    h=max(.0,y-68.)
    bend=h*h/(h+110.)*(.036+.098*self.bear)
    taper=1.-(.074+.054*self.bear)*S(y,89.,343.)
    out.extend([x*taper-bend,y])
   return tuple(out)
  return [profile(a)for a in base],roots

 def cast(self,v,p):
  # The wrist stays higher than the knuckles, even under full load.
  # As the paw approaches the glass, its offset and penumbra both vanish.
  a=self.elevation
  x=5.4+37.*a
  y=7.3+31.*a
  with v.at(self.x+x,self.y+y,self.sx,self.angle,self.sy):
   v.c.skew(.035+.006*a,.0)
   brush(v,p,.0,.0,N,.203-.067*a,2.4+11.*a)
  with v.at(self.x+x*.725,self.y+y*.694,self.sx,self.angle,self.sy):
   v.c.skew(.018,.0)
   brush(v,p,.0,.0,D,.196-.108*a,1.+4.8*a)
  if a<.98:
   with v.at(self.x+5.,self.y+7.,self.sx,self.angle,self.sy):
    gradient(v,(0.,.0),(0.,222.),
          [op(D,.352*(1.-a)),op(D,.235*(1.-a)),op(D,0.)],[.0,.629,1.],p)

 def draw(self,v,shadow=True):
  if self.y>914.:return
  outline,seams=self.contours()
  p=shape(*outline)
  if shadow:self.cast(v,p)
  with v.at(self.x,self.y,self.sx,self.angle,self.sy):
   v.path(p,0xfffff3e2)
   # A thin cool edge from the blue emulsion, and reflected warmth from
   # the top of the sheet. Preserve clean ink right to the tip of a toe.
   with v.at():
    v.clipshape(p)
    gradient(v,(-122.,-108.),(153.,308.),[op(WH,.419),op(C,0.),op(0xffedc3a0,.327)],
             [.0,.427,1.])
    field(v,-87.,-86.,177.,116.,0xffffda94,.134)
   edge(v,p,-19.-4.*self.bear,-4.,0xff9cacc7,.262)
   edge(v,p,11.,10.,0xffffdb9b,.416)
   v.path(p,N,11.65)
   for i,z in enumerate(seams):self.seam(v,z,i)
   v.curve([(-152.,82.),(-143.,94.,-130.,112.,-120.,118.),
            (-129.,117.,-148.,102.,-152.,89.),()],N)
   v.curve([(154.,76.),(151.,88.,139.,109.,126.,114.),
            (134.,103.,142.,85.,149.,77.),()],N)

def install():
 mark.Foot=Foot
 mark.contact=contact
