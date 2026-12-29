"""Optional tracing of the white kitten's forepaw on the seventh print.
Append after rp_press. The underlying landing, recoil and paper slip are
the existing animation. Draw only the forepaw and its own changing cast.
"""
import imprint as mark
import rp_press
from paper import S,N,op,D,C,WH,shape
from rp_tint import gradient,field,edge,brush

class Pad(rp_press.Foot):
 def contours(self):
  raw,unused=super().contours()
  f=self.bear
  l=self.curl
  def taper(q):
   a=[]
   for x,y in zip(q[::2],q[1::2]):
    p=S(y,44.,244.)
    a.extend((x*(1.-.115*p),y))
   return tuple(a)
  path=[taper(q) for q in raw]
  t0=(-109.+5.*l,-108.+26.*l-2.*f)
  t1=(-9.+3.*l,-157.+33.*l-6.*f)
  t2=(90.-4.*l,-125.+32.*l-6.*f)
  # The smaller outside toes turn back towards the sides of the paw.
  path[3]=(-174.,38.,-179.+l,-18.+23.*l,-164.+3*l,-63.+20.*l)
  path[4]=(-151.+5*l,-99.+26*l,-130.+4*l,-112.+24*l,*t0)
  path[5]=(-94.+6*l,-146.+31.*l,-54.+5*l,-188.+37.*l,*t1)
  path[6]=(32.+l,-194.+39.*l,75.-6.*l,-163.+34.*l,*t2)
  path[7]=(136.-6.*l,-114.+30.*l,151.-6.*l,-95.+25.*l,164.-2*l,-56.+19.*l)
  path[8]=(177.,-12.+22*l,171.,39.,151.,83.)
  path=[tuple(u+(v-u)*(.68 if 3<=i<=8 else .78)for u,v in zip(a,b))for i,(a,b)in enumerate(zip(raw,path))]
  # Match the tangents into the palm on both sides during compression.
  for i in (1,2,3,7,8,9):
   x,y=path[i][-2:]
   x0,y0=path[i][-4:-2]
   x1,y1=path[i+1][:2]
   slope=.54*(x-x0)/(y-y0)+.46*(x1-x)/(y1-y)
   path[i]=path[i][:-4]+(x+(y0-y)*slope,y0,x,y)
   path[i+1]=(x+(y1-y)*slope,y1)+path[i+1][2:]
  return path,tuple(path[i][-2:]for i in (4,5,6))

 def seam(self,v,root,k):
  x,y=root
  L=((32.,39.,29.)[k]+4.*self.bear-5.*self.curl)*1.04
  d=(6.3,3.,-4.)[k]
  turn=(-3.,-3.,2.6)[k]
  v.curve([(x-4.3,y-2.),(x-3.7+turn+.25*d,y+.37*L,x-2.4+.88*d+.72*turn,y+.87*L,x+d,y+L),
       (x+3.+d+.82*turn,y+.72*L,x+4.3+.44*d+turn,y+.23*L,x+4.4,y-2.),()],N)

 def cast(self,v,p):
  a=self.elevation
  x=5.+30.*a
  y=7.+26.*a
  with v.at(self.x+x,self.y+y,self.sx,self.angle,self.sy):
   v.c.skew(.035+.012*a,.0)
   brush(v,p,.0,.0,N,.177-.055*a,3.8+10.*a)
  with v.at(self.x+x*.725,self.y+y*.694,self.sx,self.angle,self.sy):
   v.c.skew(.019,.0)
   brush(v,p,.0,.0,D,.18-.105*a,1.45+5.*a)
  if a<.98:
   with v.at(self.x+.7,self.y+2.6,self.sx,self.angle,self.sy):
    v.c.skew(.013,.0)
    brush(v,p,.0,.0,D,.187*(1.-a),1.6,14.8)

 def draw(self,v,shadow=True):
  if self.y>914.:return
  outline,seams=self.contours()
  p=shape(*outline)
  if shadow:self.cast(v,p)
  with v.at(self.x,self.y,self.sx,self.angle,self.sy):
   v.path(p,0xfffff3e2)
   with v.at():
    v.clipshape(p)
    gradient(v,(-122.,-108.),(153.,308.),[op(WH,.419),op(C,0.),op(0xffedc3a0,.327)],[.0,.427,1.])
    field(v,-87.,-86.,177.,116.,0xffffda94,.134)
    field(v,2.,-166.,230.,116.,0xffff7446,.068*self.bear)
   edge(v,p,-19.-4.*self.bear,-4.,0xff9cacc7,.262)
   edge(v,p,11.,10.,0xffffdb9b,.416)
   v.path(p,N,11.65)
   for i,z in enumerate(seams):self.seam(v,z,i)

def install():
 if mark.Foot is not Pad:
  mark.Foot=Pad
