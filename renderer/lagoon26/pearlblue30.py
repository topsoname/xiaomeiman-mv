"""Open onto the water behind the actual aperture and carry its
edge through to the first red focus ring around the lighthouse."""
from paper import *
import dewstart30 as ink, dewlight30 as preset
import sunprint as sun, shutterpost as layout, firstroll as lens
from relay import pool,ray,tint
from indicate import keys
import softstop26 as cues
from dataclasses import dataclass
default=ink.advance
@dataclass(frozen=True)
class Light:
 first:float=3.844
 last:float=4.076
 fix:float=3.856
 aperture:float=.342
 mid:float=.389
 split:float=.0
 bloom:float=.114
 rim:float=.91
 through:float=4.018
 high:float=0.0
def shade(t):
 return lens.stage(t)[0]*(193./300.)*181.
def movement(t,u,c):
 # The minimum of the shutter cycle is at the same sound cue.
 if t<=3.639:return default(t,u,c)
 if t>=4.098:return sun.bloom(t)/shade(t)
 k=sun.bloom(4.098)/shade(4.098)
 d=((sun.bloom(4.098+.0001)/shade(4.098+.0001))-(sun.bloom(4.098-.0001)/shade(4.098-.0001)))/.0002
 return keys(t,((3.639,.056,.0),(light.fix,light.aperture,.201),
   (light.through,light.mid,.77),(4.098,k,d)))
def window(t):
 a,y,r=lens.stage(t)
 m=layout.Projector(t)
 c=ink.stock
 u=t-lens.ZERO
 spin=96.+41.*S(u,.0,2.325)+74.*S(u,.515,1.218)
 k,roll,z=ink.cycle(t,u,spin,c)
 f=shade(t)/ink.iris.seat
 o=m.p(0.,-138.,-16.)
 to_view=sk.Matrix.RotateDeg(r)
 to_view.preConcat(sk.Matrix.MakeAll(m.x.real,-m.z.real,o.real,m.x.imag,-m.z.imag,o.imag,.0,.0,1.))
 to_view.preRotate(roll)
 to_view.preScale(f,f*c.side)
 p=sk.Path();p.addCircle(0,0,ink.iris.seat)
 if z is not None:
  if z.rho<ink.iris.seat:p=sk.Path(z.window)
  else:p=sk.Op(p,z.window,sk.PathOp.kIntersect_PathOp)
 p.transform(to_view)
 p.offset(960.,y)
 return p,shade(t)*k
def harbour(v,port,choice=3):
 t=v.t
 if not light.first<t<4.19 or sun.bloom(t)>=shade(t):return sun.first_view(v,port,choice)
 z,cy,rot=lens.stage(t)
 layout.opening(v)
 gate,r=window(t)
 m=S(t,light.first,light.last)
 k=S(t,3.933,4.148)
 lip=S(t,4.086,4.461)*(1.-S(t,4.649,4.961))
 far=S(t,3.985,4.489)
 if lip>.0:
  v.dot(960.,cy,r+9.,0xff243762,.473*lip,26.)
  v.dot(960.,cy,r+3.,0xff365a92,.166*lip,43.)
 with v.at():
  v.clipshape(gate)
  if m<1.:v.c.saveLayerAlpha(None,round(255*m))
  import windward
  x,y,_=windward.loc(t)
  sight=lerp(.873,1.,far)
  # Settle on the foreground walk before the bottom lip of the glass
  # reaches the paving. A guard band avoids revealing the cottages
  # below that lip on high-sample exposures.
  water=lerp(cy-63.,470.,S(t,3.981,4.591))
  with v.at(960.,water,sight):
   with v.at(-lerp(x-23.,960.,far),-470.):
    port(v)
    v.box(-96.,1113.,2112.,470.,N)
  if k>.0 and t<4.414:
   hot=cues.e(t,4.038,4.194,4.414)
   pool(v,973.,cy-29.,287.,286.,0xffffeda7,.407*hot)
   ray(v,957.,cy-18.,10.1*hot,hot*.934,-9.)
  if m<1.:
   v.end()
   if light.bloom>0.:
    v.all(0xffb7efff,light.bloom*event(t,light.first,light.last-light.first))
  if light.split>.001:
   flow=S(t,3.903,4.121)
   e=cues.e(t,light.first,4.017,4.138)
   h=e*light.split
   if h>.0001:
    pool(v,960.-3*flow,cy-18*flow,32.,30.,0xffffecac,h*.577)
    ray(v,960.-3*flow,cy-18*flow,8.073+5.137*e,h,-11.+2.*flow,1.23)
 # Let the photographed red line take over as it clears the
 # perimeter. There must never be a second circle outside the stop.
 g=S(t,4.102,4.181)
 q=lerp(light.rim,1.,g)*k
 v.path(gate,R,12.1*q,q)
 v.dot(960.,cy,r-6.9,0xffffedcf,lip*g,2.47)
 v.arc(960.,cy,r+2.,206.,66.,0xfff7bb80,2.65,lip*g)
 v.arc(960.,cy,r+7.,14.,39.,C,3.42,lip*g)
def sample(l):
 global light
 if l is None:
  ink.advance=default
  lens.open_sea=sun.first_view
  return
 light=l
 ink.advance=movement
 lens.open_sea=harbour
def install():
 preset.install()
 sample(Light())
