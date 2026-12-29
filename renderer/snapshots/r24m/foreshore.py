"""One light caught on a thread, one returning from the sun."""
from chochin import *
import brine,skiff,canvasail,lamplit
from moonwake import blend
from h_sail import sea_line
class Lamp:
 def __init__(self,t,j):
  self.t=t
  self.j=j
  u=self.u=t-line.O[j]
  p=line.bob(j)
  a,b=line.angles(j,u)
  self.a=a;self.b=b
  anchor=complex(1424. if j else 496.,(461. if j else 424.)-p.L)
  home=anchor+p.L*line.unit(a)
  self.turn=-.064+.011*sin(4.42*u+.23)+.003*j
  self.spin=7.*sin(2.39*u+.39-.4*j)
  if not j:
   # Most of the rise comes from opening the ribs between the hoops.
   self.gain=g=S(u,-.401,-.102)
   k=S(u,-.364,-.071)
   self.q=.102+.893*S(u,-.312,-.061)-.050*event(u,-.051,.216)
   self.color=S(u,-.315,-.179)
   self.print=S(u,-.395,-.175)
   self.wire=S(u,-.308,-.183)
   rise=36.*event(u,-.26,.313)
   self.width=self.height=(1.+.034*event(u,-.209,.344))*g
   self.center=home+1j*((784.-home.imag)*(1.-k)-rise)
   self.profile=2.49
  else:
   f=S(u,-.428,-.075)
   self.q=1.-.005*f
   self.width=lerp(211./338.,1.,f)
   self.height=lerp(211./210.,1.,f)
   self.center=home+1j*((390.-home.imag)*(1.-f)-10.*event(u,-.279,.299))
   a*=f
   self.wire=S(u,-.317,-.19)
   self.color=S(u,-.317,-.131)
   self.print=S(u,-.365,-.162)
   self.profile=2.+.49*f
   self.gain=S(u,-.238,-.116)
  self.axis=line.unit(a)
  self.angle=-degrees(a)
  self.sun=(1.-S(u,-.411,-.178)) if j else 0.
  self.light=PaperLight(j,u,self.q,self.turn*(1.-self.sun),self.profile,108.*self.color if j else 108.)
  self.knot=self.center+self.axis*self.height*(self.light.h+11.5)
  self.star=self.knot+line.unit(b)*p.T*self.width
 def draw(self,v,reading=1.):
  j=self.j
  u=self.u
  if self.width<.001:return
  lamp=self.light
  if self.sun>.001:
   arc=pattern(201,lamp.a,lamp.b,0.,lamp.k)
   x,y=arc.T
   points=np.c_[np.r_[x,-x[::-1]]*self.width,np.r_[y,y[::-1]]*self.height*self.q]
   with v.at(*coord(self.center),1.,self.angle):
    tone=mix(P,0xffffdf98,self.sun)
    for k,s in ((1.09,.37),(1.28,.21)):
     v.poly(points*k,tone,2.,s*self.sun,True)
  pole=self.center-self.height*self.axis*(lamp.h-5.)
  w=self.wire
  v.line(*coord(pole),*coord(pole-self.axis*1173.),C,3.21,.962*w)
  thread=w if j else S(u,-.256,-.184)
  tip=lerp(self.knot,self.star,S(u,-.256,-.209) if not j else w)
  v.line(*coord(self.knot-18.*self.width*line.unit(self.b)),*coord(tip),P,4.21*thread,thread)
  with v.at(*coord(self.center),self.width,self.angle,self.height):
   lamp.skin(v,self.print,self.print,self.sun)
   lamp.lids(v,self.color)
   blend(v,self.color,lamp.sign,self.spin)
   lamp.label(v,self.spin,reading)
  if j:v.star(*coord(self.star),28*self.gain,P,1.,32.*u+68.*self.b)
def comet(t,p):
 # Take the star down past the warm letter and meet the lower
 # end of the cord during the first opening of the shade.
 s=res(t,159.627,160.046)
 x=lerp(783.,p.star.real,S(s,.471,1.))+22.8*event(s,0.,.974)
 y=lerp(445.,p.star.imag,S(s,0.,.815))+12.47*event(s,.38,.62)
 return complex(x,y)
def pull(v,lt):
 u=lt.t
 pos=comet(u,lt)
 phi=lerp(105.+43.*(u-159.45),180.+32.*lt.u+68.*lt.b,S(u,159.627,160.046))
 r=32.+11.*event(u-157.801,1.516,.259)-3.*S(u,159.691,159.926)
 speed=event(u,159.671,.404)
 if speed>.001:
  pts=[]
  for t in np.linspace(u-.088*speed,u,13):pts.append(coord(comet(t,Lamp(t,0))))
  v.poly(pts,P,3.2*speed,.68*speed)
 v.star(*coord(pos),r+8.*event(u,159.961,.172),P,1.,phi)
class Strand:
 def __init__(self,t):
  self.t=t
  self.u=t-skiff.SHEET
  u0=self.u-2.
  self.h=skiff.Skiff(self.u)
  self.waterline=y=697.+129.*S(u0,-.082,.756)
  self.loft=m=S(u0,-.069,.976)
  coast=S(u0,-.041,4.24)
  self.scale=1.-.686*m-.18*coast
  self.px=lerp(self.h.x,1260.-522.*coast,S(u0,-.058,.721))
  self.left=Lamp(t,0)
  self.right=Lamp(t,1)
  self.ink=1.-S(t,159.79,159.952)
  self.day=S(t,161.376,161.568)
 def sunlight(self,v):
  t=self.t
  m=self.loft
  lamp=self.right
  if t<161.372:
   x=lerp(1394.,lamp.center.real,S(t,160.04,161.372))
   y=lerp(398.,390.,m)
   r=lerp(272.,211.,m)
   nimbus(v,x,y,r,0xffffdf98)
  else:lamp.draw(v)
 def boat(self,v):
  h=self.h
  with v.at(self.px,self.waterline,self.scale):
   v.c.translate(-h.x,-h.horizon)
   brine.vessel(v,h)
   canvasail.paint(v,canvasail.Sheet(h.u,h.boat))
 def lyrics(self,v):
  a=self.ink
  if a>.001:
   v.sing('dwarm',326,358,119,C,'m700',1.21,0,3,how='rise',lead=.122,a=a)
   v.sing('dwarm',504,564,222,P,'m900',1.07,3,5,how='bloom',lead=.20,a=a)
 def sky(self,v):
  v.all(D)
  stars(v,self.u,81,178,C,21,1.,((104,178,1376,687),))
  self.sunlight(v)
 def sea(self,v):
  y=self.waterline
  sea_line(v,self.u,y,shine=1.-self.day)
  lamplit.reflection(v,self.t-160.25,y,self.left,0,self.left.gain)
  lamplit.reflection(v,self.t-160.25,y,self.right,1,self.day)
 def paint(self,v):
  self.sky(v)
  self.sea(v)
  self.boat(v)
  self.lyrics(v)
  self.left.draw(v)
  pull(v,self.left)
def waterlights(v):
 if v.t>=162.789:
  from homewater import arrive
  arrive(v)
 else:Strand(v.t).paint(v)
