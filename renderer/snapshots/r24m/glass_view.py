"""Answer the title wink with one approach to the open eye.
The last image in the glass and the first beyond the shutter share
position, scale, horizon and sun. The next side pan sits on the sill."""
from graphics import cloud,gull
from paper import *
from indicate import xy,keys
from acting_curves import Curve as K
from daylight import scene,point,SCOPE
from stagebody import local
import sunhands

# Pull-down, eye contact, rise into the finder, lock, release.
CLICK=16.084
ZOOM=K(13.462,1.035,13.878,1.135,14.264,1.167,14.625,1.171,
       14.954,1.269,15.292,1.51,15.537,1.802,15.752,2.105,
       15.914,2.355,16.084,2.637,16.213,2.818,16.362,2.89,16.52,2.903)
DIVE=K(13.521,631.,13.888,589.,14.241,580.,14.688,577.,
        15.073,525.,15.309,509.,15.779,512.,16.074,512.)
def place(q):
 p=point(q.box(SCOPE))
 k=ZOOM(q.t)
 return 960.+DIVE(q.t)*1j-k*p,k
def scale(q):
 centre=point(q.box(SCOPE))
 x=point(q.box(local(678.44,759.8,459.)))
 y=point(q.box(local(635.,803.24,459.)))
 return .5*(abs(x-centre)+abs(y-centre))
def skyline(v,t):
 # Both setups expose the same view of the harbour. Keep white
 # highlights sparse enough to survive the reduced mirror image.
 u=t-CLICK
 with v.at():
  v.disc(.0,.0,446.)
  v.box(-452.,-452.,904.,904.,L)
  v.dot(13.,27.,150.,R)
  cloud(v,-279.+69.*u,-144.,324.,C)
  # The distant group leaves the high space clear for one close flight.
  for j,(x,y,size) in enumerate(((216.,-163.,64.),(117.,-219.,39.),(137.,-154.,32.))):
   gull(v,x+68.*u,y+14.*sin(2.*u+j),size,u+j,N,5.*sin(u+j))
  v.box(-450.,89.,900.,401.,U)
  for j,(cx,cy,r) in enumerate(((-247.,151.,73.),(9.,112.,141.),(21.,143.,66.),
      (-26.,178.,93.),(22.,229.,54.),(11.,276.,101.),(21.,341.,56.),
      (141.,197.,71.),(255.,316.,51.),(-243.,336.,88.),(-126.,285.,54.),
      (349.,136.,82.),(172.,364.,36.),(-397.,220.,169.),(-49.,390.,97.))):
   drift=14.*sin((j*1.37+2.8*u))
   w=r*(.65+.33*sin(.861*j+4.37*u))
   v.sq(cx+drift,cy,w,7.71 if j<7 else 4.74,C,4.,.91 if j<7 else .55)
  for j,x,y,t0 in ((0,-26.,163.,-.04),(1,27.,279.,.396),(2,21.,131.,.88)):
   k=event(u,t0-.426,.852)
   v.star(x,y,(19. if j else 28.)*k,C,k,-7.,1.273)
def miniature(v,q):
 t=q.t
 f=S(t,15.293,15.839)
 if f<=.0:return
 with v.at(*xy(point(q.box(SCOPE))),scale(q)/446.):
  skyline(v,t)
  v.dot(.0,.0,446.55,0xff162443,1.-f)
@lru_cache(1)
def change():
 def radius(t):return ZOOM(t)*scale(scene(t))
 return radius(CLICK),(radius(CLICK+.00025)-radius(CLICK-.00025))*2000.
def radius(t):
 r,speed=change()
 return keys(t,((CLICK,r,speed),(CLICK+.397,324.,497.),
        (CLICK+.84,446.,.0),(17.72,446.,.0)))
def window(v):
 with v.at(960.,512.,radius(v.t)/446.):
  skyline(v,v.t)
def opening(v):
 # Start the rim at the last glint. The disc grows into the next
 # room, leaving the sun, birds and their reflections on one path.
 # The old iris and the new window overlap at the actual exposure.
 t=v.t
 start=16.0175
 finish=16.4975
 if t>=finish:
  from bayside import coast
  coast(v)
  return
 snap(v)
 if t<start:return
 d=(t-start)/(finish-start)
 r=ZOOM(t)*scale(scene(t)) if t<CLICK else radius(t)
 mix=sc(d)*.72+S(d,.0,.66)*.28
 edge=lerp(r,1159.,mix)
 with v.at():
  v.disc(960.,512.,edge)
  if t<CLICK:
   # Keep the reflection through the first three frames. Only the
   # thin ring and the last glint differ between the two drawings.
   v.c.saveLayerAlpha(None,round(255.*S(t,start,start+.049)))
   v.all(C)
   with v.at(960.,512.,r/446.):skyline(v,t)
   v.end()
  else:
   from bayside import coast
   coast(v)
 v.dot(960.,512.,edge+1.69,N,S(d,.0,.051),3.47)
def glass(v,q):
 # Four short creases in the light above the glass close, then disappear.
 # Do not extend these markings over the girl's skin or the focusing hand.
 t=q.t
 a=S(t,14.082,14.286)*(1.-S(t,15.443,15.772))
 if a>.0:
  k=1.-S(t,14.122,14.554)
  r=point(q.box(SCOPE))
  with v.at(*xy(r),.78+.047*k):
   v.arc(.0,.0,91.+6.2*k,163.+10.*k,40.,LIGHT,1.7,a*.83)
   v.arc(.0,.0,91.+6.2*k,-20.+11.*k,46.,LIGHT,1.7,a*.83)
def snap(v):
 t=v.t
 q=scene(t)
 h,k=place(q)
 v.all(U)
 # A single light ground gathers the two figures on the consecutive
 # strips together. There is no further oscillation of this circle.
 v.dot(960.,546.,520.+119.*(k-1.105),C)
 with v.at(*xy(h),k):
  sunhands.act(v,q)
  glass(v,q)
 marks(v,t)
def marks(v,t):
 a=S(t,13.81,14.162)*(1.-S(t,14.821,15.561))
 if a>.01:
  for side in (-1.,1.):
   for j in range(3):
    at=14.193+j*.084
    u=S(t,at,at+.232)
    f=S(t,at+.547,at+.751)
    if u-f<.012:continue
    p=complex(961.+side*618.,575.-j*87.)
    z=complex(side*(132.-j*4.),58.-j*58.)
    v.line(*xy(p+z*f),*xy(p+z*u),C,9.65,a)
LIGHT=0xfffff4e5

def track(q,s=None):
 # Compose the pan on the barrel, the headroom on the uncovered
 # eye. The slight vertical arc then comes only from the lift.
 import daywind,dayeyes
 a,k=q.camera
 destiny,l=place(q)
 t=q.t
 eye=daywind.trace(q,complex(*dayeyes.PUPIL[1][:2]))
 lens=point(q.box(SCOPE))
 u=S(t,12.656,14.29)
 z=lerp(k,1.17,ease(res(t,12.871,14.28)))
 z=lerp(z,l,S(t,13.877,14.395))
 seam=lerp((a+k*lens).real,960.,u)+z*(eye-lens).real
 y=lerp((a+k*eye).imag,365.6,S(t,12.904,14.053))
 y=lerp(y,(destiny+l*eye).imag,S(t,13.873,14.395))
 return complex(seam,y)-z*eye,z,u

def disc(v,t,orb):
 x,y,r=orb
 a=1.-S(t,13.041,13.856)
 v.arc(x,y,r+32.,103.+171.*(1.-a),171.*a,R,2.65)
 for angle,u in ((152.,8.),(189.,5.),(213.,8.)):
  v.dot(*pt(x,y,r+32.,angle),u*(1.-S((103.+171.*(1.-a)-angle),-15.,5.)),R)

def shorebreak(v,t,orb):
 from portrait_title import lettering
 import windward as shore
 from moonwake import blend
 x,y,r=orb
 start,end=12.592,13.895
 # The two inks exchange places across a single rising wave.
 # The viewfinder is the unprinted reverse of the sun.
 v.all(C)
 z=S(t,start+.042,start+1.114)
 with v.at(69.,437.-69.*z,1.-z*.211):
  v.c.translate(-69.,-437.)
  lettering(v,493.,451.,.921,t)
 shore.flock2(v,t,-108.*S(t,start+.096,end))
 k=S(t,start,end)
 d=sin(pi*k)*169.
 h=-1164.*k
 a=shape((-1.,993.+h+d),(417.,1082.+h+d*.389,702.,864.+h-.98*d,1062.,930.+h-d),
        (1517.,991.+h-.87*d,1599.,1066.+h-.68*d,1921.,902.+h-.58*d),
        (1922.,1085.),(-1.,1086.),())
 v.path(a,U)
 v.path(shore.tide(1.-S(t,start,start+.413),1),N)
 blend(v,1.-S(t,start,start+.211),shore.lace,t)
 v.dot(*orb,R)
 disc(v,t,orb)
 with v.at():
  v.clipshape(a)
  v.dot(x,y,r+46.,U)
  v.dot(*orb,C)

def crossing(v,s):
 t=v.t
 q=scene(t)
 p,k,u=track(q,s)
 orb=lerp(1416.,960.,u),lerp(407.,546.,u),lerp(434.,520.+119.*(ZOOM(t)-1.105),u)
 shorebreak(v,t,orb)
 with v.at(*xy(p),k):
  sunhands.act(v,q)
  glass(v,q)
 marks(v,t)
