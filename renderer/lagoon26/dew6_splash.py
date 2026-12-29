"""A cross section with one cavity, a rim and a central rebound.
The five small drops are portions of the moving rim until release.
"""
from paper import *
from math import atan2
from indicate import turn,xy
import tearglass as wet
from tearglass import LAND
from wellwater import crown,spray,CORE,RAIL,ink,halo
from dew6_glass import glass,glimmer,pose
from dew6_plane import strip

def scale(Q):
 return 1.+.775*(Q.magnification-1.)

def hollow(v,cam,u,Q):
 s=scale(Q)
 r=RAIL(u)*s*.927*(1.-.655*S(u,.097,.176))
 a=S(u,.0,.049)*(1.-S(u,.143,.201))
 if not a:return
 # The cavity opens and closes below the film. A reflection of the
 # far lip slides over the curved wall of the depression.
 depth=abs(min(.0,CORE(u)))
 ink(v,cam.jet(.0,.0,r*1.095),J,.0,.651*a,True)
 wall=cam.jet(.0,.0,r)
 ink(v,wall,U,.0,a,True)
 with v.at():
  v.clipshape(polygon([xy(z)for z in wall]))
  v.oval(.0,.0,2.*r,.263*r,0xff2a559c,a)
  v.oval(.0,.097*depth,1.82*r,.239*r,0xff78b4ec,a)
  v.oval(.0,.149*depth,1.65*r,.199*r,L,a)
  glimmer(v,-.16*r,3.+.195*depth,.71*r,4.5,WH,a*.88)
  # A red reflection flattens as the depression closes and then
  # rises from the centre on the blue spout.
  ref=S(u,.045,.097)*(1.-S(u,.139,.176))
  if ref:
   w=43.-31.*S(u,.112,.159)
   y=.062*depth-8.5*event(u,.051,.081)
   glimmer(v,.0,y,w,12.9,R,.94*ref)
   glimmer(v,.0,y-.3,.39*w,4.1,C,.86*ref)

def sheet(v,cam,u,Q,back):
 if u<=.00001 or u>=.201:return
 s=scale(Q)
 a=S(u,.0,.018)*(1.-S(u,.102,.197))
 if a<.001:return
 theta=np.linspace(pi,tau,201)if back else np.linspace(.0,pi,201)
 r,h=crown(u,theta)
 r*=s
 h*=s**.78
 cs=np.cos(theta)
 sn=np.sin(theta)
 root=RAIL(u)*s*.73
 top=cam.point(cs*r,sn*r,h)
 mid=cam.point(cs*(root*.43+r*.57),sn*(root*.43+r*.57),h*.307)
 base=cam.point(cs*root,sn*root)
 ink(v,np.r_[top,base[::-1]],0xff70a9e6 if back else U,.0,a,True)
 ink(v,np.r_[mid,base[::-1]],0xffd9eef9 if back else J,.0,.959*a,True)
 ink(v,top,U if back else 0xff65a3eb,3.65,a)
 # The first bright seam meets the sound of the drop at t=.034.
 w=event(u,.002,.064)
 if w and not back:
  strip(v,top,6.+2.31*w,WH,w*.97)
 for start in (9,78,146):
  p=top[start:start+41]
  strip(v,p+.35j,np.sin(np.linspace(0.,pi,len(p)))*5.31,WH,a)

def descent(v,cam,t,Q):
 u=t-LAND
 if u>.118:return
 s=scale(Q)
 # The exposed dome flattens and vanishes into the lip instead of
 # continuing as a dark second bead at the base of the returning water.
 k=S(u,.014,.093)
 a=1.-S(u,.055,.099)
 if a<.002:return
 y=pose(t,Q)[0]
 with v.at():
  v.clip(-177.,-310.,354.,310.+RAIL(u)*s*.062)
  if a<1.:v.c.saveLayerAlpha(None,round(255.*a))
  with v.at(.0,y,1.+.067*k,0.,1.-.653*k):
   v.c.translate(.0,-y)
   glass(v,t,Q)
  if a<1.:v.end()

def jet(v,cam,t,Q):
 u=t-LAND
 if u<.14 or u>.378:return
 h=max(.0,CORE(u))
 level=S(h,.0,23.)*(1.-S(u,.278,.377))
 if level<=.007:return
 fade=S(level,.007,.528)
 y=cam.point(.0,.0,h).imag
 w=(1.+.35*(Q.magnification-1.))*sqrt(level)
 a=S(u,.16,.21)*(1.-S(u,.278,.352))
 glimmer(v,.0,5.2,85.*w,17.*w,J,.61*a)
 with v.at(.0,.0,w,0.,1.):
  v.curve([(-72.,1.),(-17.,-3.,-24.,y*.964,.0,y),
          (24.,y*.964,17.,-3.,72.,1.),(52.,11.,-45.,13.,-72.,1.)],U,0.,fade)
  v.curve([(-37.,-2.),(-6.,-8.,-13.,y*.943,.83,y),
           (6.,y*.82,-4.,y*.527,22.,-4.),(8.,3.,-34.,4.,-37.,-2.)],J,0.,fade)
  v.curve([(-36.,-.0),(-13.,-13.,-11.,y*.63,-6.2,y*.695),
           (-9.,y*.522,-9.,-9.,-29.,.0)],WH,0.,a*fade)
 # Give the spot lifting from the puddle exactly the centre of the old
 # five-petal pin. That flower is drawn on the next layer by pinfall.
 h=CORE(u)+9.*S(t,202.078,202.152)
 pin=cam.point(.0,.0,h)
 rad=11.1*level
 v.dot(.0,y,rad,U,fade)
 v.oval(-3.*level,y-2.,4.6*level,8.6*level,WH,fade)
 lift=S(u,.152,.165)*(1.-S(u,.191,.212))
 if lift>.001:v.dot(*xy(pin),7.3*lift,R)

def beads(v,cam,u,Q,front):
 s=scale(Q)
 hmag=s**.78
 g=2950.*s**.77
 for j,b in enumerate(spray()):
  if (b.direction<=180.)!=front:continue
  if u<b.issue-.019:continue
  rise=b.upward*hmag
  fall=(rise+sqrt(rise*rise+2.*g*b.altitude*hmag))/g
  flight=u-b.issue
  age=flight-fall
  if age>.124:continue
  d=turn(b.direction)
  speed=b.speed*s**.86
  c0=b.base*s
  land=d*(c0+speed*fall)
  if age>-.012:
   # Little returns stay on the water, clear of the incoming eyes and
   # fingers. They only catch light on one side of the ring.
   a=S(age,-.008,.016)*(1.-S(age,.036,.111))*(1.-S(u,.393,.488))
   if a:
    r=(6.1+440.*age)/(1.+2.2*age)
    a*=S(abs(land)-r-halo(u+LAND)[0],.5,51.)
    path=cam.jet(*xy(land),r,.0,-.18,pi*1.24,35)
    strip(v,path,3.74*np.sin(np.linspace(.0,pi,len(path))),0xff619ee3,a*.91)
  if age>=.013:continue
  if flight<.0:
   r,h=crown(u,radians(b.direction))
   pos=d*(r*s)
   h*=hmag
  else:
   pos=d*(c0+speed*flight)
   h=b.altitude*hmag+rise*flight-.5*g*flight*flight
  p=cam.point(*xy(pos),max(.0,h))
  p1=cam.point(*xy(pos+d*speed*.004),h+(rise-g*flight)*.004)
  diff=p1-p
  yaw=degrees(atan2(-diff.real,diff.imag))
  rad=b.radius*sqrt(s)*(1.024+.063*cos(j))*S(flight,-.019,.008)*(1.-S(age,-.019,.013))
  wet.bead(v,p,rad,1.+.142*event(flight,-.011,.107),yaw,
         .093*(1.-S(flight,.0,.111)),.614,.39)
