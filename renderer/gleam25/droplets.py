"""Three thoughts. A last falling star turns a spot of sunlight into the three
glazed syllables. The first letter appears in the space the old ink leaves."""
from paper import *
import cut,shutter,e_days as days,bottlesong as glass,seaglass as j
VERSION=2
ENTRY=106.111
EXIT=108.097
DOWN=106.292
ANCHOR=(1331.,587.)
def wet(v):
 # The inner iris contains the reflection of a smaller jar (not a second jar).
 t=v.t
 a=S(t,106.142,106.59)
 b=S(t,106.188,106.52)
 u=S(t,106.267,106.784)
 line=S(t,106.123,106.474)
 shell=457.+1097.*line
 x=1331.+(1472.-1331.)*u
 y=lerp(587.-67.*a,544.+44.*cos(4.*(t-DOWN)-2.6),S(t,106.468,106.884))
 v.all(L)
 v.dot(1331.,587.,shell,C)
 if .005<line<.997:
  v.dot(1331.,587.,shell-36.*line,L,3.12*line*(1.-line),7.)
  v.dot(1331.,587.,shell+12.*line,C,.8*(1.-line),4.2)
 # The final pair of words tilt slightly and sink into the navy drop.
 k=S(t,106.116,106.258)
 if k<1.:
  with v.at(448.,588.+20.*sin(pi*k),1.-.70*k,-4.*k,1.-.648*k):
   v.c.translate(-448.,-588.)
   if k>.0:v.c.saveLayerAlpha(None,round(255.*(1.-sc(k))))
   j.handle(v)
   if k>.0:v.end()
 if VERSION==1:
  # A simple iris. The last drop itself is the pinprick of white.
  k=S(t,106.155,106.434)
  radius=465.*(1.-k)
  if radius>.18:
   with v.at(x,y,1.+.237*k):
    if k>.001:v.disc(0.,0.,radius)
    v.c.translate(-1331.,-587.)
    j.collect(v,1328.,549.,glass.scale(t),t)
    j.notes(v)
  v.dot(x,y,radius*(1.+.237*k)+4.1*event(t,106.133,.3),U,.85*event(t,106.123,.325),3.8)
  v.star(x,y,48.*event(t,106.346,.266),U,1.,t*44.)
 else:
  # Slip the jar's image under a circular glint and leave one drop of water
  # waiting in the position of the last syllable.
  r=lerp(479.,75.,a)
  coast=S(t,106.403,106.637)
  r-=52.1*coast
  use=S(t,106.225,106.468)*(1.-S(t,106.817,106.947))
  mag=1.-.69*S(t,106.171,106.522)
  if use>.001:
   v.dot(x,y,r,J,use*.736)
   v.dot(x,y,r+5.4,U,.838*use,3.4)
  if coast<.999:
   with v.at():
    v.disc(x,y,r-.26)
    with v.at(x,y,mag,9.*sin(pi*a)):
     v.c.translate(-1331.,-587.)
     j.collect(v,1328.,549.,glass.scale(t),t)
     j.notes(v)
  if use>.001:
   v.dot(x,y,r,U,coast*use)
   v.arc(x,y,.857*r,205.,29.,C,max(3.1,r*.058),use)
   v.dot(x-.31*r,y-.745*r,max(1.4,.054*r),C,use)
   v.star(x,y,min(29.,r*.51)*event(t,106.444,.45),C,.942,43.*u)
def bubble(v,i):
 t=v.t;u=t-DOWN;at=Q['collect'][1][6+i];f=t-at
 sx=448.+512.*i
 by=544.+44.*cos(4.*u-1.3*i)
 if i==0:
  lift=S(t,106.207,106.374)
  k=lift+.039*event(t,106.314,.231)
  if t>=106.534:k=1.
 elif i==2 and VERSION==2:
  k=.106*(1.-S(t,106.898,107.013))+fly(f,-.18,.40,1.22)
  if f<-.18:return
 else:k=fly(f,-.18,.40,1.22)
 if k<.001:return
 co=(N,R,U)[i]
 with v.at(sx,by,k,-14.+i*13.+4.*cos(5.*u-1.5*i)):
  v.dot(.0,.0,216.,co)
  v.arc(.0,.0,191.,209.,23.,C,14.)
  v.dot(-93.,-165.,9.,C)
  v.char('小美满'[i],0,0,223,C,'m900')
  v.arc(0.,0.,233.,-45.,136.,co,3.,.8)
 if i!=1:
  fringe=S(k,.119,.854)
  v.star(sx-142.,by+213.,45.*k*fringe,co,1.,f*34.)
  v.flower(sx+179.,by-193.,63.*k*fringe,co,C,f*44.)
 else:v.flower(sx,by+288.,59.*k,R,C,50.*u)
def bridge(v,u,d,p):
 t=v.t
 if t<ENTRY:return days.rainjar(v,u,d,p)
 if t>EXIT:return days.three(v,u,d,p)
 if t<107.:wet(v)
 else:v.all(C)
 amount=S(t,106.328,106.712)
 if amount>.0:
  if amount<1.:v.c.saveLayerAlpha(None,round(amount*255))
  days.glints(v,960,522,1802,979,17,R,6,1.58)
  if amount<1.:v.end()
 for i in range(3):bubble(v,i)
def install():
 if getattr(glass,'_after',False):return
 glass._after=True
 fns=[k for k in cut.shots if k.name in ('rainjar','three')]
 assert len(fns)==2
 for k in fns:k.fn=bridge
 prev=shutter.samples
 def exposure(t):
  if ENTRY<t<106.652:return (7 if 106.15<t<106.418 else 3,.28)
  if 106.899<t<107.021:return (5,.248)
  return prev(t)
 shutter.samples=exposure
