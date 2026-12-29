"""The porthole becomes an instant print. A single waterline carries us
past the girl and cat. Let the same sun colour the sky of the new shot."""
from paper import *
from acting_curves import Curve as K
from indicate import xy
from brises import wash
from graphics import cloud
from coastline import drift
from prints import pawseal
import summer as day, singalong as dog, saltwind as wind
import breezy as b
T=b.T0

depth=K(59.468,561.,59.582,478.,59.682,390.,59.829,269.,59.986,144.,60.139,49.,60.259,0.)
board=K(59.366,373.,59.493,302.,59.591,171.,59.695,48.,59.779,26.,60.069,0.)
def progress(t):
 # Start under the last sung vowel. Leave the print nearly in place
 # when the two ears rise just above the rail.
 return drift(res(t,58.716,59.962),.395,.367)
class Bridge(b.Gate):
 def __init__(self,t,drop):
  self.abs=t
  self.drop=drop
  super().__init__(t-T)
 def foot(self,i):
  pos,tilt,pressure,z=super().foot(i)
  if i:return pos,tilt,pressure,z
  t=self.abs
  lift=K(59.65,376.,59.853,244.,60.014,42.,60.132,-63.,60.212,-30.,60.313,2.2,60.389,.0)
  reach=K(59.671,-18.,60.071,-43.,60.181,-18.,60.33,.0)
  s=S(t,59.958,60.206)
  swing=-8.*(1.-S(t,60.09,60.292))
  bend=K(59.796,0.,60.008,14.,60.135,23.,60.242,11.,60.332,.0)
  right=reach(t)-bend(t)
  return pos+right+1.j*(lift(t)-self.drop),tilt+swing,pressure+.6*b.breath(t,60.21,60.307,60.387),z-106*(1.-s)
 def bridge(self,v):
  z,r,q,w=self.foot(0)
  # The inside of the elbow is below the upper rail when the toes appear.
  # Follow the same lifted wrist to clear the lip in front.
  if self.abs>60.282:return
  face=self.style
  c=face.back
  with v.at(*xy(z)):
   p=shape((-69.,-35.),(-84.,-28.,-95.,-10.,-87.,26.),
        (-82.,54.,-63.,102.,-7.,134.),(121.,131.),
        (28.,61.,89.,37.,52.,-24.),(-69.,-35.),())
   b.weld(v,p,c,7.6,face)
def passage(v,t):
 z=board(t)
 with v.at(.0,z):
  wind.railings(v)
  m=depth(t)
  g=Bridge(t,m)
  # At the highest pose, the outermost toe is already above the top
  # edge. Move the elbow behind the rail as the paw rolls toward us.
  with v.at(.0,m):
   g.torso(v)
   g.pup.draw(v)
   g.paw(v,1)
   g.bridge(v)
   if t<60.132:g.paw(v,0)
  b.rail(v,g)
  if t>=60.132:
   with v.at(.0,m):g.paw(v,0)

def coastward(t):
 u=t-55.034;p=sat(u/(T-55.034))
 e=progress(t)
 y=S(t,59.143,60.028)
 x=lerp(959.,525.-18.*(1.-S(t-T,-.172,.58)),e)
 r=lerp(375.+42.*p,383.5,y)
 ang=(-4.72-1.91*(1.-S(t-T,-.21,.513)))*S(t,59.227,60.119)
 k=S(t,59.169,60.166)
 return x,lerp(461.,496.,y),ang,r,1.-k,k
def shore(v):
 t=v.t
 h=lerp(-52.,113.*767./926.,S(t,59.135,60.079))
 u=t-55.034
 # Keep the sky and the new water in adjacent layers.
 sky=S(t,59.347,59.829)
 r=158.+631.*S(t,59.306,59.896)
 if t<59.896:
  v.all(L)
  v.dot(-41.,h-107.,r,mix(R,P,sky))
 else:v.all(P)
 old=1.-S(t,59.288,59.777)
 if old>.0:
  with wash(v,old),v.at(-959.,h-409.):
   day.bay.sky(v,u,1.)
   day.bay.air(v,u)
 y=h-409.
 age=t-T;scale=767./926.
 q=lambda:v.at(-383.*scale,h-594.*scale,scale)
 with q():
  cloud(v,-62.+age*31.,158.,325.*sky)
  cloud(v,925.-11.*age,522.,341.*sky)
  if sky>0.:
   with wash(v,sky):
    wind.hill(v,-81.,617.,1.117,L)
    wind.hill(v,883.,616.,-.747,L)
 # Once both views overlap, fill the gap below the two shorelines.
 if t>59.288:v.box(-612.,h,1260.,770.,U,a=S(t,59.288,59.334))
 with v.at(-959.,y):
  if old>0.:
   with wash(v,old):
    day.bay.water(v,u,1.)
 with q():
  if sky>0.:
   with wash(v,sky):wind.wavelets(v,age,594.)
  if t<=59.48:return
  passage(v,t)
  z,k,a,b=wind.spot(age)
  wind.leaf(v,*xy(z),k,a,b,N,C)

def turn(v):
 t=v.t;u=t-55.034;p=sat(u/(T-55.034))
 if t<58.706:return day.at_the_pier(v,u,p)
 if t>=60.411:return dog.daylight(v,t-T)
 v.all(C)
 x,y,ang,r,corner,k=coastward(t)
 w=2.*lerp(r+12.,767.*402./720.,k)
 h=2.*lerp(r+12.,767.*444./720.,k)
 rc=(r+12.)*corner+3.*k*767./720.
 y0=767.*42./720.*k
 with v.at(x,y,1.,ang):
  with v.at():
   h0=819.+7.*p+10.-y+313.*S(t,59.117,59.501)
   if t<59.839:v.clip(-1500.,-700.,3000.,h0+700.)
   z=S(t,59.761,60.28)
   if z>.0:
    for xx,yy,a in ((14.,23.,.065),(8.,14.,.108)):
     v.sq(xx*767./720.,y0+yy*767./720.,w,h,D,rc+k*767./720.,z*a)
   v.sq(0,y0,w,h,C,rc)
   with v.at():
    v.clip(-r,-r,2*r,2*r,r*corner)
    shore(v)
   v.sq(0.,.0,2*r,2*r,N,r*corner,1.-corner,2.86*767./720.)
   v.sq(0,y0,w,h,N,rc,1.,lerp(3.36,4.17*767./720.,k))
  z=S(t,59.91,60.336)
  if z>0.:
   with v.at(0.,0.,767./720.):
    for s in (-1.,1.):v.line(s*53.,421.,s*323.,421.,N,2.2,z)
    pawseal(v,.0,425.,30.*z,-9.,R)
 # A little parallax. The bench and the resting hand keep their own
 # weight while the glimpse of the sea slips towards the left.
 a=1.-S(t,58.87,59.291)
 if a>0.:
  with wash(v,a),v.at(.293*(x-959.),.293*(y-461.)):
   day.pair(v,u,p)
 day.words(v,1.-S(t,58.84,59.156),1.-S(t,59.135,59.578))
 dog.first(v,t-T)
 dog.words(v,t-T)
