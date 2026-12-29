"""Tint one facet of the rangefinder while the lower lip catches the
same glint as the water. Fade into the later reflection on the lift."""
from paper import *
from relay import ray,pool,tint
from indicate import xy
from softstop26 import e
import saltprint,daybox,daywind,windward,portrait_title
def glass(v,m):
 t=v.t
 a=S(t,7.201,7.794)*(1.-S(t,12.564,13.397))
 if a<.001:return
 o=m(635.,759.8)
 x=(m(678.41,759.8)-o)*.01
 y=(m(635.,803.21)-o)*.01
 slide=S(t,9.3,11.663)
 capture=e(t,10.57,11.627,12.765)
 with v.at():
  v.c.concat(sk.Matrix.MakeAll(x.real,y.real,o.real,x.imag,y.imag,o.imag,0.,0.,1.))
  # A machined, understated lip. Break it on both sides where it meets
  # the sunlight. No zoom or tilt is transmitted to the horizon.
  v.arc(0.,0.,112.,179.-13.*slide,93.,0xffaccde6,3.3,.753*a)
  v.arc(0.,0.,112.,304.-13.*slide,93.,0xffffc67b,2.96,a*(.47+.32*capture))
  v.arc(0.,0.,139.,86.,71.,0xff90b4d1,1.84,.47*a)
  for j in range(16):
   b=12.+22.5*j
   v.line(*pt(.0,.0,118.1,b),*pt(.0,.0,121.6,b),C,1.83,a*.473)
  v.disc(.0,.0,99.1)
  shade=sk.Paint(pm(WH))
  shade.setShader(sk.GradientShader.MakeLinear([(-14.,-88.),(19.,97.)],[
    tint(0xff79c9fa,.326*a),tint(0xff75ade6,.068*a),tint(0xff496ec6,.284*a),
    tint(0xff7eb6eb,.421*a),tint(0xff4262bf,.149*a)],[.0,.39,.527,.81,1.]))
  v.c.drawCircle(.0,.0,101.,shade)
  w=1.-S(t,11.977,12.567)
  x=62.-87.*slide
  y=lerp(42.,15.,slide)+4.9*sin(2.187*t)
  with v.at(0.,y,1.,-3.+10.*slide):
   pool(v,x,0.,81.,41.,0xffff9b61,a*(.205+.291*capture))
   v.curve([(-113.,-7.),(-36.,3.,64.,.0,112.,-10.),(57.,4.,-55.,6.,-113.,-7.)],0xffffdf9e,0.,a*(.31+.516*capture))
   for j in range(6):
    dx=sin(t*2.994+1.992*j)
    v.oval(x+(13.+6.4*j)*dx,5.+j*5.88,25.-2.*j+4.*dx,2.44,0xffffd990,(.213+.098*dx+.371*capture)*a)
   if capture>0.:
    ray(v,x,1.43,13.*capture,.873*capture,-9.,.68)
   v.arc(x,-1.65,11.1,-181.,181.,0xffffc575,1.62,.611*capture)
def install():
 import distant,shutter
 distant.install();saltprint.install()
 if getattr(daybox,'_salthouse',False):return
 daybox._salthouse=True
 base=shutter.samples
 def exposure(t):
  if 12.615<t<13.992:
   n,span=base(t)
   weight=S(t,12.615,12.99)*(1.-S(t,13.758,13.992))
   return max(n,7 if weight>.24 else 3),lerp(span,.398,weight)
  return base(t)
 shutter.samples=exposure
 old=daybox.ellipse
 def layer(m,v,x,y,rx,ry,r,col,*a,**kw):
  value=old(m,v,x,y,rx,ry,r,col,*a,**kw)
  if x==635. and y==759.8 and m.z==459. and 7.05<v.t<13.428:glass(v,m)
  return value
 daybox.ellipse=layer
