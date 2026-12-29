"""A widening lens on the star. Outside the ring the near pier
accelerates rightwards. Inside it, the whale rises at the same scale."""
from graphics import *
import wharf, voyage
from harbor import focus
from wavelet import ORIGIN,crossing
BEGIN=165.672
CUT=166.14
DIVE=166.353
# Axial depth is expressed in design units. Initially the point on
# the water is one focal length ahead, the edge of the dock much nearer.
F0=1570.
PIER=526.
class Channel:
 def __init__(self,t):
  self.t=t
  self.u=u=t-163.01
  self.b=b=t-CUT
  self.p=p=sat(b/3.25)
  self.f=f=.57*sat(u/3.13)+.43*sc(u/3.13)
  self.old=y=660-45*f
  self.travel=k=ease((t-BEGIN)/(166.306-BEGIN))
  self.tilt=a=S(t,165.72,DIVE)
  self.F=F0*(1-.30*k)
  self.push=F0-self.F
  self.shift=155*k
  # Move off the moon, then follow the whale back into the sky.
  self.pan=pan=-243*a + 113*S(b,.23,1.39) + 155*p + 142*S(b,-.033,1.096)
  self.center=960+pan
  self.horizon=H=lerp(y,792+280*sc(p),a)+202*S(b,1.795,3.067)
  self.height=lerp(ORIGIN[1]-y,57,S(t,165.964,166.314))
  # The moon and the stripe of reflected light leave the fin together.
  self.mx=self.center+(1056-24*f-960)*self.F/F0+57.*S(b,1.148,2.278)
  self.nod=a*(-18+680*p-280*sc(p))-74*event(b,-.311,1.302)+22*event(b,.721,.87)
  self.my=H+(315-32*f-y)*self.F/F0+self.nod
  self.mr=(166+3*f)*self.F/F0
  self.ox=ORIGIN[0]+pan+self.shift
  self.oy=H+self.height
 def above(self,v):
  t,u,f,p,k=self.t,self.u,self.f,self.p,self.travel
  v.all(mix(D,mix(voyage.DEEP,U,.52),S(p,.45,1)))
  # Keep the old stars aloft and bring in the new sky from the top.
  with v.at(self.center,self.horizon+self.nod,self.F/F0):
   v.c.translate(-960,-self.old)
   voyage.night(v,u,59*f,-57*f,amount=1.-S(k,.43,1.),avoid=((93,71,795,622),(818,50,1210,553),(1178,512,1381,661)))
  if k>.114:
   z=1.14*self.mr
   voyage.night(v,self.b,-156*p,126*p,amount=S(k,.114,.97),avoid=((1399,89,1850,734),
       (self.mx-z,self.my-z,self.mx+z,self.my+z)))
  voyage.moon(v,self.mx,self.my,self.mr,u,1-S(p,.5,.85))
 def shore(self,v):
  # As we get closer to the waterline the little beacon and ferry
  # recede behind the blue waves. They keep their original speed.
  u=self.u
  f=self.f
  k=self.travel
  m=self.F/F0
  h=self.horizon
  offset=self.center-m*960+self.shift*.064
  drop=.082*(748.-self.old-self.height)
  with v.at(offset,h+drop,m):
   voyage.headland(v,u,f,0.)
  def shelter(x,y,w):
   feet=1.-.97*S(x+.34*w-922*k,1070-61*f,1290-56*f)*(1.-k)
   star=1.-.95*event(u,1.659,1.92)*(1.-S(abs(x-self.ox)-.3*w,51.,157.))*(1.-k)
   return feet*star
  voyage.pool(v,u,h,self.mx,k*(.37+.59*self.p),drift=266*f-395*self.p,shelter=shelter,end=1490+638*S(k,0,.51))
  with v.at(offset,h,m):
   voyage.mirror_lights(v,u,f,0.)
   voyage.ferry_moon(v,u,0.)
 def dock(self):
  k=F0/(1660-259*self.f)
  base=PIER/F0
  z=PIER-self.push
  m=self.F/z
  scale=m*k*base
  x=m*((619.-156.*self.f)*k*base+self.shift)
  y=m*(94.*k*base-(ORIGIN[1]-self.old-self.height))
  return x,y,scale
 def pair(self,v):
  x,y,g=self.dock()
  # Extremal corner across all planks, including the receding side.
  left=self.center+(x-(512+226)*825*g/1536)/(1.+239.*825*g/(1536*self.F))
  if left>2040:return
  y0=self.horizon
  # Pull focus from the flower in her hair to the impact site. Match
  # the horizontal variance of a defocus disk with a Gaussian on paper.
  z=(PIER-self.push)*2.23
  target=lerp(z,self.F*2.23,S(self.t,165.773,166.021))
  lens=36.*self.F/1920.
  bokeh=1920./36./4.*lens**2/2.8*(target-z)/((target-lens)*z)
  with v.at():
   v.clip(left-149.,-81.,2450.,1370.)
   with v.at(self.pan),focus(v,bokeh):
    wharf.sit(v,960.+x,y0+y,825.*g,self.u,'dusk',y0,self.F,(-226,1760),crossing=True)
 def words(self,v):
  if self.t>=166.151:return
  t=self.t
  with v.at(-64*S(t,165.844,166.262)):
   a=1.-S(t,165.815,166.047)
   b=1.-S(t,165.854,166.08)
   c=1.-S(t,166.006,166.151)
   v.sing('danswer',270,166,100,C,'m650',1.11,stop=2,how='rise',a=a)
   v.sing('danswer',461,323,147,C,'m900',1.08,start=2,stop=6,how='bloom',accent=P,a=b)
   v.sing('danswer',515,472,90,C,'m650',1.13,start=6,stop=9,how='track',a=c)
 def under(self,v):
  self.above(v)
  self.shore(v)
  if self.u<2.73:
   with v.at(self.ox-ORIGIN[0],self.oy-ORIGIN[1]):
    crossing(v,self.u,self.mx,self.my,self.mr)
 def over(self,v):
  if self.t<166.305:self.pair(v)
  self.words(v)

def cross(v):
 from breakwater import Swell
 from fanwater import cast
 ch=Channel(v.t)
 ch.under(v)
 h=Swell(ch)
 h.reflection(v)
 # Wait for the iris of white foam to cover the water; the broad
 # underwater shadow must not be exposed by its translucent rim.
 if ch.b>.12:voyage.swim_pose(v,ch.b).draw()
 h.paint(v)
 cast(v,h)
 ch.over(v)
