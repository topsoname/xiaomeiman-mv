"""The cotton whale sighs. Three filaments rise in the same breath,
open in the wind, then merge back into the turning crown. Restore
projections in proof/seaspray325_desk/join325.py if the camera changes.
All positions are projected at 1920 units. Source pose is independent
of both the number of motion samples and the final cinema resolution.
"""
from math import pi,cos,sin,exp
from functools import lru_cache,wraps
import bluecalf26 as calf
import numpy as np
from kitecalf import puppy
import littlebreath as dew
from paper import sk,C,WH,mix,S,op,pm

G=2770.
START=41.810
@lru_cache(128)
def crown(at):
 w=puppy(None,at)
 x,y,_=w.crown(-247.)
 return complex(x-w.xy[0],y+4.)
def move(t,at,w,x,y):
 d=t-at
 p=crown(round(at,6))
 h=229.*(S(t,42.165,42.962)-S(at,42.165,42.962))
 return p+complex(w.xy[0]+x*(1.-exp(-2.396*d))/2.396,d*(y+.5*G*d)-h)

LINES=(
  (-479.,-830.,.034,.234,10.7,.945,.915,.774),
  (137.,-960.,.003,.288,14.8,1.128,1.20,.654),
  (503.,-804.,.066,.218,11.4,.817,1.21,.768),
  (-174.,-918.,.017,.017,5.4,.4,.43,.54),
  (544.,-636.,.106,.013,5.7,.3,.3,.3))
# Time of first touch, spine coordinate, along- and into-surface velocities,
# position on the highlight, two local offsets, bearing. Derived by join325.
KISSES=(
 (
  (42.5271632028,-406.228874,-643.391467,802.436665,63.811119,2.163812,12.364515,-29.847733),
  (42.5484805649,-378.728668,-559.914416,768.204394,75.380597,1.063964,7.175836,-22.823606),
  (42.5670377731,-338.848893,-433.007494,698.710679,90.859994,0.499473,4.507402,-15.623227),
  (42.5711971614,-295.729498,-311.307078,652.769116,106.741252,0.152505,2.265749,-10.337033),
 ),
 (
  (42.5338236477,-181.553229,-115.499677,919.640868,147.127868,-0.001480,18.115200,-1.322117),
  (42.5816647149,-228.274773,-188.059203,866.721969,130.952423,0.187220,10.302424,-3.982946),
  (42.6351839542,-269.288449,-241.983174,787.789360,116.654234,0.221877,6.346701,-6.353881),
  (42.6543403982,-257.229594,-197.684298,752.726239,121.105420,0.069865,3.185981,-5.112571),
 ),
 (
  (42.5046286541,-65.165044,286.067065,740.373540,189.274781,-1.816175,13.541784,17.948030),
  (42.5180076228,-146.910402,44.268445,685.722471,159.576200,-0.484853,7.885962,4.818240),
  (42.5440953865,-207.178437,-110.664521,634.106148,138.155939,-0.017770,4.820190,-3.384477),
  (42.5603007262,-216.458996,-111.960488,602.028081,134.990961,-0.010982,2.384580,-3.498680),
 ),
 (
  (42.5413191593,-301.172553,-388.373242,940.133481,104.602039,0.477210,6.493600,-11.693895),
 ),
 (
  (42.4239227420,-65.722005,263.172974,571.442510,188.352614,-0.856509,6.552707,16.462696),
 ),
)
def parcels(k):
 vx,vy,offset,e,r,fat,form,curve=k
 tau=START+offset
 for j,(u,rho) in enumerate(((0.,1.),(.365+offset*.83,.569),(.824-.525*offset,.351),(1.,.176))):
  if e<.080 and j:break
  x=vx*(1.-.744*u)+(-1.,-29.,-34.,38.)[j]
  y=vy*(1.-.275*u)
  yield (tau+e*u,x,y,r*rho)
def flight(t,w,stream,node):
 at,vx,vy,r=node
 a=t-at
 p=move(t,at,w,vx,vy)
 d=complex(vx*exp(-2.396*a),vy+G*a)
 span=(1.+(.224+.288*exp(-((a-.142)/.125)**2))*S(abs(d.imag),336.,835.)) if stream else (1.+.213*S(abs(d),301.,915.))
 return p,r,d,span

# Constrain deposited water to the turning silhouette. Preserve the exact
# tangent and leading ellipse up to contact. The footprint then slides,
# broadens and goes under the ink in proportion to its normal velocity.
def deposit(t,w,hit,r,elong,vec,q):
    when,at,speed,vn,mark,off,h,theta=hit
    life=t-when
    unit=life*vn/(2.*h)
    if unit>=2.62:return []
    u=unit
    a=at+.012*speed*(1.-exp(-life/.012))
    x,y,_=w.crown(a)
    ang=theta*pi/180.
    ax=complex(cos(ang),sin(ang))
    pos=complex(x,y)
    pin=exp(-u)
    aspect=(1.+u)*pin
    taper=(1.-S(u,1.22,2.62))
    width=1.+.835*S(u,0.,1.874)
    offset=off*pin+1j*(h*(u-1.)*pin*taper)
    def point(c):
        z=(vec*complex(elong*r*c.real,r*c.imag))/ax
        return pos+ax*(offset+complex(width*z.real,taper*aspect*z.imag))
    # The compressed skirt follows the projected crown. A rigid tangent
    # here can peek back above the line as the whale banks away.
    pts=np.asarray([point(a)for a in q])
    surface=(pts-pos)/ax
    base=pos+ax*surface.real
    yy=np.interp(base.real,w.upper[:,0],w.upper[:,1])
    bend=S(u,.075,1.54)
    return list(pts+1j*bend*(yy-base.imag+1.05*S(u,.81,2.28)))
CIRCLE=tuple(complex(cos(i*pi/28),sin(i*pi/28))for i in range(56))
def drop(t,w,k,node,hit):
    # Evaluate the velocity and aspect at contact. They become two
    # fixed axes for the squeeze instead of rotating during the impact.
    when=hit[0]
    _,radius,v,span=flight(when,w,k[3]>.08,node)
    return deposit(t,w,hit,radius,span,v/max(1.e-6,abs(v)),CIRCLE)
def coord(z):return z.real,z.imag
def skin(path,low,high):
 pts=[coord(p)for p in low+high[::-1]]
 if len(pts)>2:
  path.addPoly(pts,True)

def turn(u,v):
 d=abs(u);e=abs(v)
 if min(d,e)<.01:return (u+v)/max(.01,abs(u+v))
 c=u/d+v/e
 return c/max(.01,abs(c))
def fair(first,last,rt,k,control,amount):
 d=last-first
 a=(control-first)*(2./3.)
 b=(last-control)*(2./3.)
 if k>0:
  near=first-rt[k-1][0]
  t=turn(near,d)
  arc=amount*S(min(abs(near),abs(d)),1.,22.)
  a+=arc*((.282*abs(d)+.196*abs(a))*t-a)
 if k+2<len(rt):
  near=rt[k+2][0]-last
  t=turn(d,near)
  arc=amount*S(min(abs(near),abs(d)),1.,22.)
  b+=arc*((.282*abs(d)+.196*abs(b))*t-b)
 return first+a,last-b
def neck(path,first,last,r,rd,thick,bend,press,rt,k):
 # Shape the neck between two parcels and part it at the thinnest point.
 if press<.002:return
 q=last-first;length=abs(q)
 if length<.23:return
 bend=min(.768,bend)*S(length,2.,33.)
 c=first+complex(q.real*(.5+.473*bend),q.imag*(.5-.496*bend))
 amount,edge,flow=1.,.818,1.
 a1,a2=fair(first,last,rt,k,c,amount)
 for j in (0,1):
  b=1.-S(press,.0,.61)
  start=0. if j==0 else .5+.5*b
  end=.5-.5*b if j==0 else 1.
  # Sample points on the two arches. Squeeze while preserving the traveling crest.
  low=[];high=[]
  n=22
  for i in range(1+n):
   u=start+(end-start)*i/n;u1=1.-u
   p=(u1**3)*first+3.*u*u1*(u1*a1+u*a2)+(u**3)*last
   v=u1*u1*(a1-first)+2.*u*u1*(a2-a1)+u*u*(last-a2)
   d=1j*v/max(1.e-5,abs(v))
   a=.30+.38*(1.-u)+.19*sin(4.*u+1.)
   y=.814*press*thick*a
   y+=((.995*r-y)/(1.+13.*u*u)+(.986*rd-y)/(1.+37.*u1*u1))*(.97+.03*press)
   front=(1.-S(u,.0,.42))
   back=S(u,.68,1.)
   y+=edge*((r-y)*front+(rd-y)*back)
   y+=flow*(1.-front-back)*.23*press
   taper=S(press,.59,.75)
   y*=taper+(1.-taper)*S((end-u if j==0 else u-start)*2.,0.,.55)
   low.append(p-d*y);high.append(p+d*y)
  skin(path,low,high)
def bead(path,p,r,tangent,span):
 if r<.10:return
 vector=tangent/max(.0001,abs(tangent))
 # clockwise winding
 pts=[p+vector*complex(r*span*z.real,r*z.imag)for z in CIRCLE]
 path.addPoly([coord(z) for z in pts],True)
def branch(t,w,k,mask,events):
 vx,vy,offset,e,r,fat,form,curve=k
 tau=START+offset
 if t<=tau:return
 age=t-tau
 if age>1.012:return
 rt=[]
 nodes=list(parcels(k))
 for j,node in enumerate(nodes):
  at,vx,vy,r0=node
  a=t-at
  if a<0:
   x,y,_=w.crown(-247.)
   rt.append((complex(x,y+5.5),a,5.1*fat,-1j,1.))
   break
  point,radius,vel,stretch=flight(t,w,e>.08,node)
  r1=max((4.4*fat if j else 0.)*(1.-S(a,0.,.071)),r0*S(a,-.006,.044))
  if not j:r1*=1.+.21*S(a,.02,.088)*(1.-S(a,.16,.33))
  rt.append((point,a,r1,vel,stretch))
 for i,(p,a,rr,vel,height) in enumerate(rt):
  if a<0:continue
  if t>=events[i][0]:
   coords=drop(t,w,k,nodes[i],events[i])
   if coords:mask.addPoly([coord(z) for z in coords],True)
   continue
  if i+1<len(rt):
   q,_,rd,*_=rt[i+1]
   life=form*(.294,.233,.131)[i]
   flow=1.-S(a,life-.111,life+.055)
   neck(mask,p,q,rr,rd,14.81*fat*(1.-.208*i),curve*(1.-.36*i),flow,rt,i)
  bead(mask,p,rr,vel,height)

def bloom(v,m,r,alpha,color):
 if alpha<.002 or m.isEmpty():return
 layer=sk.Paint(AntiAlias=True,Color=color)
 layer.setAlphaf(alpha)
 layer.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,r))
 v.c.drawPath(m,layer)
def paint(v,m,lead,age,r):
 if m.isEmpty():return
 # Fine daylight on the upper lip of each droplet. Softer reflected water
 # on the far, downwind face, matching the shade on the whale's belly.
 a=S(age,.043,.194)*(1.-S(age,.272,.535))
 gain=1.11
 bloom(v,m,9.,gain*.33*a,0xffeaf5ff)
 bloom(v,m,23.,gain*.196*a,0xffbadaff)
 v.path(m,0xffb7dcff)
 with v.at():
  v.clipshape(m)
  with v.at(-1.94,-2.79):v.path(m,0xffd6e8f7)
  with v.at(-4.23,-5.91):v.path(m,C)
  with v.at(-8.8,-11.74):v.path(m,WH,0,.435)
  if r>1.:
   v.dot(lead.real-r*.412,lead.imag-r*.423,r*.211,WH,.91)
# A moment of light in the tall bead before it falls back.
def stream(v,t,w):
 if not START<t<42.771:return
 m=sk.Path()
 for line,hits in zip(LINES,KISSES):branch(t,w,line,m,hits)
 if m.isEmpty():return
 x,y,offset,e,r,*_=LINES[1]
 age=t-START-offset
 p=move(t,START+offset,w,x-1.,y)
 paint(v,m,p,age,r)
 g=S(age,.244,.368)*(1.-S(age,.400,.557))
 if g>0:
  with v.at(p.real-.71*r,p.imag-.59*r):
   glint=sk.Path();glint.addCircle(.0,.0,17.5*g)
   bloom(v,glint,11.45,.68*g,0xffffefc5)
   v.star(0,0,18.*g,C,.94,-10.+53.*S(age,.212,.613),1.123)
   v.dot(.0,.0,g*3.6,WH)

_FIRST=KISSES[2][0][0]
_END=42.984
def _warm(v,contour,z,t):
    # Same arc-length sampling and inward normal as bluecalf26.gleam.
    # Let the four pressures travel along one ribbon of refracted light.
    h=contour[:372:2]
    n=np.arange(0.,372.,2.)
    tang=np.gradient(h)
    inward=1j*tang/np.maximum(abs(tang),1.e-6)
    travel=calf.e(t,41.459,42.113,42.857)
    r=z*17.6*np.sin(pi*np.clip((n-29.)/256.,.0,1.))**.92
    band=np.exp(-.5*((n-138.-35.*sin(2.7*t)+22.*travel)/63.)**2)
    lap=np.zeros_like(n);fold=np.zeros_like(n)
    for row,node,weight,dist,spread,attack,release in (
        (1,0,.93,49.,30.,.101,_END),
        (0,0,.56,38.,28.,.107,42.867),
        (2,0,.74,20.,26.,.097,42.914),
        (1,2,.41,33.,17.,.112,42.966)):
        start,_,_,_,mark,*_=KISSES[row][node]
        if not start<t<release:continue
        age=t-start
        duration=release-start
        u=1.-(1.-age/duration)**1.53
        w=14.+spread*u
        x=n-mark-dist*u
        lap+=weight*calf.e(age,0.,attack,duration)*np.exp(-.5*(x/w)**2)
        fold+=weight*calf.e(age,0.,.073,.796*duration)*np.exp(-.5*((n-mark+.03*dist*u)/(.83*w))**2)
    a=calf.e(t,_FIRST,42.645,_END)
    shift=S(t,_FIRST,42.931)
    pos=KISSES[1][0][4]+76.*shift
    line=1.616+.685*lap-.341*fold
    width=.548*band+.498*lap+.273*a*np.exp(-.5*((n-pos)/23.)**2)
    def strip(upper,lower):
        j=slice(15,143)
        q=np.r_[h[j]+upper[j]*inward[j],(h[j]+lower[j]*inward[j])[::-1]]
        return calf.pathxy(np.stack((q.real,q.imag),1),True)
    # Color travels only through the turning part of the original strip.
    light=np.interp(pos,n,h)
    dx=np.interp(pos,n,tang)*(24.+4.*shift)
    shades=[op(mix(0xffffdb9d,0xffffb839,u*a),.41+.34*travel+.347*u*a)
            for u in (0.,.24,.84,1.,.79,.20,.0)]
    tint=sk.Paint(pm(WH))
    tint.setShader(sk.GradientShader.MakeLinear([calf.xy(light-dx),calf.xy(light+dx)],shades))
    v.path(strip(r*.278,r*(line+.095)),WH,.0,(.79+.17*travel)*(1.-a)+.995*a)
    v.c.drawPath(strip(r*line,r*(line+width)),tint)
    x=h[68]+1.28*r[68]*inward[68]
    calf.pool(v,*calf.xy(x),103.*z,44.*z,WH,.48*travel)


def install():
    before=calf.gleam
    if getattr(before,"_day325",False):return
    @wraps(before)
    def glow(v,d,a,k,z,t):
        if _FIRST<t<_END and a==1.:
            return _warm(v,d,z,t)
        return before(v,d,a,k,z,t)
    glow._day325=True
    calf.gleam=glow
    dew.stream=stream
