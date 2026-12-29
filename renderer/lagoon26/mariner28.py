"""The same landmark from the bench, the other pier, and the prints.
Positions, mullion occultations, sidelight and glare follow the Blender
bearings. Everything is inked again at the final exposure size.
"""
from paper import *
from relay import pool,ray,wavelet,tint
from dataclasses import dataclass
import cape28 as tower
import json,hashlib
raw=(Path(__file__).parent/'blender'/'LongLight01-rays.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='fcb8e017b66eadb433a6509d2c261c07b996f2688c0d3f4ad2ccf764edf5fe75'
guide=json.loads(raw)
assert guide['profile']==tower.profile and guide['total']==2133 and guide['worst']<.001
for tag,rows in guide['plates'].items():
 a=min(map(int,rows.keys()))
 tower.data['long_'+tag]=(a,np.asarray([rows[str(n)]for n in range(a,a+len(rows))]))
del raw,rows,guide
@dataclass(frozen=True)
class PaperLight:
 amber:float=.857
 day:float=.89
 sky:float=.98
 glint:float=.966
 spray:float=.692
 dusk:float=.634
settings=PaperLight()
class Beacon(tower.Lantern):
 def __init__(self,scene,t):
  super().__init__('long_'+scene,t)
  self.label=scene
  self.short=scene in ('left','right','postcard','lantern')
  self.night=scene in ('lantern','right')
  self.nightwash=scene=='lantern'
  if self.night:
   self.paint=mix(0xfff2f4ee,0xffaac6f4,.762 if self.nightwash else .265)
   self.sky=0xff708ddb if self.nightwash else 0xff8fb8ec
   self.iron=0xff30427a
   self.carmine=0xffad344b
   self.edge=0xffff976c
   self.eve=0xffecf4ff
   self.sill=0xff416198
   if scene=='right':
    # The night lamp comes alive as the ferry meets the crescent.
    # Keep cool glass in that half until just before the encounter.
    switch=S(t,192.411,192.613)
    self.aim=lerp(-.319,self.aim,switch)
    self.flash*=switch
    self.onwater*=switch
  elif self.short:
   self.iron=0xff546fa2
 def glint(self,v,scale=1.):
  x,y=self.pivot
  c=self.flash
  p=S(self.aim,-.173,.731)
  w=scale*(settings.sky if self.night else settings.day)
  z=(.195+.805*p)*w
  # With the shutters facing away one can only see the dim wick.
  h=(.22 if self.night else .113)*w+.665*c*w
  x*=.615
  with v.at(x,y):
   pool(v,.0,.0,74.,62.,P,.144*h)
   pool(v,.0,.0,39.,32.,0xffffdb92,.475*h)
   pool(v,.0,.0,21.7,19.4,C,.685*h)
   if c>.001:
    v.oval(0.,.0,51.*c,3.18,C,.534*c*w)
   amp=(.047+.131*p+.808*c)*z*settings.glint
   if amp>.008:ray(v,.0,.0,(26.33 if self.night else 21.7)*(.61*p+.39*c),amp,4.67,.937)
def base(v,l,dark=D):
 v.poly([(-92.,188.),(-58.,154.),(-2.,149.),(96.,173.),(280.,176.),(304.,183.)],dark)
 with v.at(0.,163.,l.lit,0.,1.):
  v.poly([(-33.,-2.),(-49.,-1.),(-66.,8.),(-13.,6.),(-3.,3.)],N)
  v.poly([(16.,-.12),(35.,-1.76),(82.,8.),(33.,5.)],0xff294783,a=.847)
  v.line(42.,2.47,57.73,4.6,0xff7695c5,2.56,.627)
def contour(v,l,level=1.,land=True,dark=D):
 if land:base(v,l,dark)
 l.tower(v)
 l.glint(v,level)
def glitter(v,l,k):
 if k<.015:return
 q=l.t
 scale=k*settings.spray
 with v.at(.0,189.):
  v.oval(62.,9.,288.,7.3,D,.518*scale)
  for i in range(15):
   h=i/14.
   p=3.2*q+i*2.722
   x=(7.+33.*h)*sin(p)+14.*sin(.65*p)
   y=6.+96.*h**1.151+.95*cos(1.819*p)
   color=[D,N,L,C,R,R,D,C,L,P,N,L,C,C,L][i]
   a=scale*(.904-.497*h)*(.715+.285*sin(p+.52))
   wavelet(v,x,y,19.+8.*sin(p)+4.*h,4.2+1.52*cos(.93*p),color,a)
   f=l.onwater
   if f>.011 and i>=7:
    wavelet(v,x-4.,y+3.,18.-6.*h,2.6,0xffffeb9a,.788*scale*f)
def flank(v,l,distance=428.):
 # Aim follows the lamp, never the movement of the camera across the inlets.
 a,b=l.p(*(l.source+l.axis*distance))
 x,y=l.pivot
 u=min(1.,abs(a-x)/294.)
 if u<.047:return
 paint=sk.Paint(AntiAlias=True)
 m=settings.dusk*S(u,.047,.769)*(.635+.365*S(l.aim,-.4,.42))
 paint.setShader(sk.GradientShader.MakeLinear([(x,y),(a,b)],
  [tint(P,.32*m),tint(0xfffdedc9,.207*m),tint(C,.114*m),tint(C,0.)],[0.,.188,.56,1.]))
 v.c.drawPath(shape((x,y-5.),(a,b-41.),(a,b+41.),(x,y+5.),()),paint)
def stamp(v):
 # This boat and its passenger go past the far light. The original crop
 # masks the bottom of the tower, including the start of its own reflection.
 age=min(v.t,179.52)
 if age>179.24:
  u=sat((age-179.24)/.28)
  age=179.24+.28*u*(1.+u*(1.-u))
 with v.at():
  v.clip(-216.,-82.,75.,128.)
  with v.at(-192.,53.-173.*.429,.429):
   contour(v,Beacon('postcard',age),.757,dark=N)
 v.poly([(-216.,45.),(-192.,42.),(-169.,47.),(-210.,53.),(-216.,53.)],N)
def behind(v):
 l=Beacon('reverse',v.t)
 with v.at(94.,780.-173.*.587,.587):
  glitter(v,l,1.)
  contour(v,l,.832,dark=N)
def turn(style):
 global settings
 settings=style
