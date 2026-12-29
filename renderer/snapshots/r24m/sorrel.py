"""The five-petalled pin follows the tangent where the near ear
meets the skull. All coordinates are local to that attachment. The same
flower lands, rests, and leaves, without changing to a second drawing."""
from math import sin,cos,radians,pi
from paper import S,mix
from indicate import turn,xy
from dataclasses import dataclass
import kitlook as kit

@dataclass(frozen=True)
class Model:
 x:float=-3.06
 y:float=-6.82
 radius:float=18.63
 bank:float=-26.
 lean:float=37.45
 roll:float=156.8
 lift:float=.168
 shade:float=.93
 shadow:float=.21
STYLE=Model()
def socket(yaw,pitch,age,style=None):
 f=style or STYLE
 r=kit.tilt(-1.,age)
 x=f.x*(.97+.23*sin(radians(yaw)))
 y=f.y*(.99+.09*sin(radians(yaw)))
 return kit.earbase(-1.,yaw,pitch)+complex(x,y)*turn(r*.72)
def tangent(yaw,pitch,age,f=None):
 f=f or STYLE
 # When the cat looks down the plane of the pin faces us more directly.
 # Only a little of the hinge at the ear reaches its base.
 swing=kit.tilt(-1.,age)
 return (f.bank-.439*yaw-.215*pitch+.53*swing,
         f.lean-.43*yaw-.162*pitch-.137*swing,
         f.roll+.31*pitch+.308*swing-.134*yaw)
def station(q,f=None):
 return socket(q.yaw,q.pitch,q.age,f),tangent(q.yaw,q.pitch,q.age,f)
def project(x,y,z,cs,sn):
 return complex(x,cs*y-sn*z)
def profile(bearing,tilt,roll,f,wear=1.):
 # Centre plus two cubic halves per side. With the pitch and lift set to
 # zero the petal becomes the original .695 by 1.06 oval of the free flower.
 cs=cos(radians(tilt));sn=sin(radians(tilt))
 lobes=[]
 for i in range(5):
  up=turn(roll+72.*i-90.-bearing)
  # An individual petal has a firmer midrib, a concave back, and a
  # rounded lip. Near petals rise against the root of the two behind.
  stretch=1.+wear*(.033,-.024,.047,-.004,-.048)[i]
  def pt(x,y):
   b=(x*.3475+0j)*1j*up+(.48+y*.53)*stretch*up
   z=f.lift*wear*(.08+.28*x*x+.98*(.5+.5*y)**2+.11*sin(i*5.))
   return project(b.real,b.imag,z,cs,sn)
  k=.55228475
  a=[pt(0.,-1.),pt(-k,-1.),pt(-1.,-k),pt(-1.,0.),
     pt(-1.,k),pt(-k,1.),pt(0.,1.),pt(k,1.),pt(1.,k),pt(1.,0.),
     pt(1.,-k),pt(k,-1.)]
  depth=up.imag*sn+wear*f.lift*.023*cos(i*5.)
  darkness=wear*f.shade*(.034+.274*max(0.,-up.imag)**1.21+
                       .08*max(0.,-up.real)+.037*cos(2*i+1.4))
  clr=mix(kit.ACC,0xffbf2929,max(0.,darkness))
  path=[xy(a[0])]+[(*xy(a[j+1]),*xy(a[j+2]),*xy(a[(j+3)%12])) for j in (0,3,6,9)]+[()]
  lobes.append((depth,i,path,clr))
 return sorted(lobes),cs,sn
def paint(v,c,r,axes,f=None,wear=1.,border=0.):
 f=f or STYLE
 bank,lean,roll=axes
 lobes,cs,sn=profile(bank,lean,roll,f,wear)
 with v.at(*xy(c),r,bank):
  if border>0.:
   with v.at(0.,0.,1.+.106*border):
    for _,_,path,_ in lobes:v.curve(path,kit.GLOW)
  if wear>0.:
   # Short contact, tucked underneath the near edge, no white sticker rim.
   with v.at(.016*wear,.088*wear):
    for depth,j,path,_ in lobes:
     if depth<-.19:continue
     v.curve(path,0xff982d2b,0,f.shadow*wear)
  for depth,j,path,clr in lobes:
   v.curve(path,clr)
  rise=f.lift*wear*.46
  if wear>0.:v.oval(.006,.042*wear-rise*sn,.50,.43*cs,0xffb12927,.44*wear)
  v.oval(0.,-rise*sn,.448*(1.+.056*wear),.448*(cs+.105*wear*(1.-cs)),kit.GLOW)
def wear(v,q,f=None):
 f=f or STYLE
 a,b=station(q,f)
 paint(v,a,f.radius,b,f)
