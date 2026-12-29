"""Reading the time in a single catchlight.
The white key on each iris and the lid opening retain their own timing.
Between the emergence and the first blink, let the small fill catch the clock."""
from paper import *
from dataclasses import dataclass
from pathlib import Path
from functools import lru_cache
import hashlib
import harbour,rp_photos as printcat
from kitlook import GLOW,INK
from sunlace import fade
here=Path(__file__).resolve().parent
@lru_cache(None)
def plate():
 p=here/'blender'/'LemonPearl01-reflection.npz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='88fc6ed5d0ecd93aa0b042a80a7457cba893073465233d5179e9a2ef7ef95af2'
 with np.load(p,allow_pickle=False)as f:
  return f['c'].astype(float),f['key'].astype(float)
def exposure(f,s):
 x=max(0.,min((f-5070.)*4.,240.))
 k=int(x);z=x-k
 c,p=plate()
 j=int(s>0)
 points=c[k,j,:,:2]+z*(c[min(240,k+1),j,:,:2]-c[k,j,:,:2])
 l=p[k]+z*(p[min(240,k+1)]-p[k])
 return points,l
@dataclass(frozen=True)
class Light:
 travel:float
 chroma:float
 star:float
 spool:float
 mist:float
 turn:float
 dip:float
 leave:float
styles=[
Light(.0,.0,.0,.0,.0,.0,.0,0.),
Light(.97,.96,7.79,1.06,.28,.0,1.,1.),
Light(.72,.92,8.1,1.08,.36,.114,1.,1.),
Light(.391,.9,9.48,1.28,.455,.16,1.,1.),
Light(.23,.861,7.7,1.22,.292,.0,1.,1.),
Light(.147,.818,6.94,1.33,.349,.048,1.,1.),
Light(.344,.94,8.63,1.,.19,.112,.0,1.),
Light(.0,.869,9.32,1.069,.236,.12,.0,1.),
Light(.0,.67,6.6,1.096,.089,.0,.0,.0)]
def ovalpath(x,y,w,h):
 p=sk.Path();p.addOval(sk.Rect.MakeLTRB(x-w*.5,y-h*.5,x+w*.5,y+h*.5))
 return p
def smooth(f):return S(f,5071.87,5083.82)*(1.-S(f,5108.7,5129.72))
def accent(v,f,s,k,a,look,c):
 w=smooth(f)
 pts,lit=exposure(f,s)
 p=pts[0];sun=S(lit,.0,43.7)
 # The star is small on the actual cornea. Enlarge it relative to the
 # circular card for the same reason that the regular glint is a brush tip.
 effect=S(f,5080.8,5091.88)*(1.-S(f,5093.89,5104.))*w
 core=w*(.42+.58*S(f,5081.,5088.))
 u=look.real*3.95
 y=look.imag*1.6-2.84
 shift=np.array([-5.1,2.88])
 pos=shift+(p-shift)*k.travel*w
 pos[1]+=.712*k.dip*w
 size=k.chroma*w
 brightness=S(f,5084.,5093.34)*(1.-S(f,5103.,5116.23))
 with v.at(u*s,y,float(s),0.,1.):
  v.clipshape(ovalpath(.0,.0,18.66,24.85))
  if k.turn:
   # The lower blue rim holds still relative to the convex lens.
   r=k.turn*w
   v.curve([(-10.3,1.34),(-5.289,3.86,4.116,4.356,10.2,1.57),
     (10.,13.),(-10.778,13.),()],0xff729ae7,a=r)
   v.curve([(-7.73,2.72),(-3.46,4.27,2.9,4.48,5.7,3.34),
       (2.,4.17,-3.,4.063,-7.73,2.72),()],0xfff4d693,a=1.33*r)
  if k.mist:
   v.oval(*pos,6.33+1.3*sun,6.33+.53*sun,0xffec8844,w*k.mist*.45)
  # The original secondary catchlight retains its entire footprint when
  # the hand leaves. There is never a second copy of the reflected point.
  color=mix(c,0xffffb553,min(1.,size*(.51+.49*sun)))
  g=1.-w*(.54+.26*effect)*k.leave
  v.oval(*pos,3.22*(1.-.204*effect),3.68*(1.-.204*effect),color,g)
  if w<=.0:return
  if sun<.999:
   pstar=pos+(pts[1:65]-p)*k.star
   v.path(polygon(pstar),mix(0xffface6d,0xfffff6df,brightness*.436),a=(1-sun)*.97*core)
  if sun>.001:
   disk=pos+(pts[65:]-p)*k.spool
   v.path(polygon(disk),0xffffbd5b,a=sun*core)
  v.dot(*pos,.554+.528*brightness,C,core*.963)
class Enamel:
 def __init__(self,v,s,a,p,k):
  self.v=v;self.s=s;self.a=a;self.p=p;self.k=k
 def __getattr__(self,n):return getattr(self.v,n)
 def oval(self,x,y,w,h,c,*args,**kw):
  if abs(w-3.22)<.0001 and abs(h-3.68)<.0001 and c==GLOW:
   return accent(self.v,self.v.t*60.,self.s,self.k,self.a,self.p,c)
  return self.v.oval(x,y,w,h,c,*args,**kw)
def apply(index):
 source=harbour.iris
 def iris(v,s,a,p,h):
  if 5071.87<v.t*60.<5129.72 and a==1.:
   return source(Enamel(v,s,a,p,styles[index]),s,a,p,h)
  return source(v,s,a,p,h)
 harbour.iris=iris
def install():apply(3)
