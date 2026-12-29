"""The lower eyelight moves a beat ahead of the glint. Keep one limb, in perspective."""
from paper import *
from relay import ray,pool,tint
from softstop26 import e
import salthouse as lens,vista31
base=lens.glass
def glass(v,m):
 t=v.t
 a=S(t,7.201,7.794)*(1.-S(t,12.564,13.397))
 if t<=10.242 or t>=12.618:return base(v,m)
 halo=S(t,10.242,11.409)*(1.-S(t,11.801,12.618))
 flash=e(t,10.921,11.425,12.138)
 horizon=S(t,10.84,11.812)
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
  x=62.-87.*slide
  y=lerp(42.,15.,slide)+4.9*sin(2.187*t)
  with v.at(0.,y,1.,-3.+10.*slide):
   pool(v,x,0.,81.,41.,0xffff9b61,a*(.205+.291*capture))
   pool(v,x,-4.,104.,48.,0xffffae6b,.49*halo)
   pool(v,x+6.,-12.,86.,36.,0xffff7d44,.286*halo)
   pool(v,x,.0,82.,11.4,0xffffe2a2,.411*halo)
   r=lerp(11.1,20.03,halo)
   y0=lerp(-1.65,7.1-4.6*horizon,halo)
   # Warm horizon travels on the glass through the entire head-down glance.
   with v.at():
    v.clipshape(shape((-112.,-80.),(111.,-80.),(112.,-10.),(64.,.0,-36.,3.,-113.,-7.),()))
    v.dot(x,y0,r,0xffff7849,.734*halo)
    v.arc(x,y0,r-.7,-183.,168.,0xffffeaa1,2.13,halo*.87)
   v.curve([(-113.,-7.),(-36.,3.,64.,.0,112.,-10.),(57.,4.,-55.,6.,-113.,-7.)],0xffffdf9e,0.,a*(.31+.516*capture))
   v.oval(x,1.14,63.,2.3,0xffffe5a6,.67*halo)
   for j in range(6):
    dx=sin(t*2.994+1.992*j)
    yfac=sin(t*4.+2.14*j)
    v.oval(x+(13.+6.4*j)*dx,5.+j*5.88,25.-2.*j+4.*dx,2.44,0xffffd990,(.213+.098*dx+.371*capture)*a)
    if j in (0,2,3,5):v.oval(x+9.*yfac,7.+j*4.8+yfac*.97,(31.-2.3*j)*(1.+.21*yfac),2.9,0xfffef6d7,(.48+.18*yfac)*halo)
   v.arc(x,y0,r,-181.,181.,0xffffc575,1.62,.611*capture*(1.-S(halo,0.,.39)))
   ray(v,x,1.43,lerp(13.*capture,4.+14.5*flash,halo),lerp(.873*capture,.32+.64*flash,halo),-9.,.68)
def install():
 vista31.install()
 lens.glass=glass
