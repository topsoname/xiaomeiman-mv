"""A glancing reflection bridges the held negative and the next mirror.
Print 07 stays pinned to its own perspective, keeping the incoming cat, 
the corner marks and the shadow on the same piece of paper."""
from paper import *
from rp_tint import gradient,field
import rp_album as desk, rp_lustre as hand
from dataclasses import dataclass
from indicate import keys
old=desk.image
back=hand.back
@dataclass(frozen=True)
class Angle:
 peak:float
 start:float
 end:float
 span:float
 fog:float
 facet:float
 strength:float
 flare:float
T=Angle(5774.8,5769.,5799.3,275.,.066,.18,.795,.77)
# The varnish moves with the contact sheet and the actress' fingers.
def catch(v,t,a):
 back(v,t,a)
 n=t*60.
 if n<=5756. or n>=5783.:return
 k=T
 q=S(n,5756.,k.peak)
 u=S(n,k.peak,5783.)
 shine=q*(1.-u)*k.strength
 x=1316.-68.*q-53.*u
 y=542.+26.*q+35.*u
 with v.at():
  p=shape((1217.,502.),(1337.,518.),(1276.,677.),(1258.,668.),
         (1246.,665.,1225.,672.,1208.,673.),(1202.,676.),(1156.,673.),())
  v.clipshape(p)
  field(v,x,y,94.,104.,L,shine*.652)
  with v.at(x,y,1.,20.):
   gradient(v,(-107.,0.),(86.,0.),[op(WH,shine*c)for c in (0.,.041,.07,.416,.51,.107,.24,.25,.0)],
       [0.,.21,.34,.413,.587,.62,.71,.759,1.])
  field(v,x,y,64.,69.,P,.472*shine)
  v.star(x,y,44.*shine,WH,k.flare*q*(1.-u),9.-31.*q-12.*u,1.23)
 field(v,x,y,46.,48.,WH,.212*shine)
# Coordinate in a basis rotated 17 degrees from the print's horizontal.
# The centre of the held photo projects to +296, the next glint begins
# at -314. The track slows where the reflection changes direction.
def wipe(v,t,k):
 n=t*60.
 f=(n-k.start)/(k.end-k.start)
 if f<=0:return
 # At the rim the subpixel coverage of each wash counts. Ease back
 # onto the existing two passes before the frame travels on.
 lip=S(n,5794.71,5799.02)
 dt=n-1.072
 d=keys(dt,((5767.,984.,.0),(5777.3,512.,-59.),(5781.1,295.,-54.),(5786.,.0,-59.),(5792.,-342.,-55.),(5799.36,-878.,.0)))
 w=k.span
 a=k.fog*S(f,.163,.671)
 v.all(C,lerp(a,.627,lip))
 with v.at(0.,-43.,1.,17.):
  gradient(v,(d-1.16*w,.0),(d+.893*w,.0),
    [op(C,0.),op(C,.116),op(C,.542),op(C,.952),0xfffff9ee,0xffeff5f3,0xffdbeaf6,L,L],
    [.0,.152,.314,.448,.507,.597,.704,.882,1.])
  if k.facet:
   gradient(v,(d-.146*w,.0),(d+.44*w,.0),
    [op(WH,k.facet*c)for c in (.0,.23,.82,.12,.0,.0,.58,.341,.0)],
    [.0,.122,.25,.321,.446,.651,.705,.823,1.])
 v.all(L,lerp(S(f,.833,1.),S(t,96.557,96.706),lip))
def image(v,t):
 if not 5768.1<t*60<5799.19:return old(v,t)
 l,r,down,up=desk.width(t)
 z=S(t,95.291,95.966)
 with v.at():
  v.clip(l,-416.-up,r-l,746.+down+up,1.)
  # Hold one continuous warm shape. As the picture comes into view,
  # the rim of the sun is the edge of the emulsion on all four sides.
  d=2.*(481.+42.*res(t,94.785,96.72))/.94
  x0=lerp(-101.06383,.5*(l+r),z)
  y0=lerp(36.1702,-43.+.5*(down-up),z)
  w=lerp(d,r-l,z);h=lerp(d,746.+down+up,z)
  # Land the lower edge first. A rectangular clip must not slice the
  # last two rounded corners off as the sheet comes up from below.
  left=max(l,x0-w*.5);right=min(r,x0+w*.5)
  top=max(-416.-up,y0-h*.5);bottom=min(330.+down,y0+h*.5)
  x0=.5*(left+right);y0=.5*(bottom+top)
  w=right-left;h=bottom-top
  radius=lerp(.5*d,.86,S(t,95.291,95.982))
  v.sq(x0,y0,w,h,P,radius)
  with v.at():
   v.clip(x0-w*.5,y0-h*.5,w,h,radius)
   gradient(v,(x0+41.,y0-.5*h),(x0-75.,y0+.49*h),
     [op(C,.25),op(P,.0),op(0xfffe873d,.252)],[.0,.497,1.])
  x,y,h,a=desk.slot.portrait(t)
  v.art('print',x,y,h,.5,1,a)
  wipe(v,t,T)
 if t>96.326:desk.blank(v,t,S(t,96.369,96.694))
def install():
 desk.image=image
 hand.back=catch
