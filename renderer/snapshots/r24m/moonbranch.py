"""A shooting star bends the first leaf. A little after they have
laughed, the other blade opens to the patch of moonlight behind them."""
from laurel import *
from acting_curves import Curve as K
from indicate import keys
from cmath import phase
from types import SimpleNamespace as Pose
import forthestar as stream
from dataclasses import replace
START=143.752
T0=stream.IMPACT
INK=0xff325493
EDGE=0xff7799e4
FACE=replace(AZURE,face=0xffbbdafa,light=C,blush_gap=9.,vein_inset=8.6)
SUNNY=replace(GOLD,blush_gap=9.,vein_inset=8.6)
def cubic(a,b,c,d,k):
 j=1.-k
 return j**3*a+3.*k*j*j*b+3.*k*k*j*c+k**3*d
def branch(t,k):
 u=t-START
 s=np.sin(u*3.21-1.73*k)
 if isinstance(k,np.ndarray):
  f=np.asarray([breath(t-.131*a,T0-.072,T0+.062,T0+.298)for a in k])
  g=np.asarray([breath(t-.183*a,144.724,144.988,145.278)for a in k])
 else:
  f=breath(t-.131*k,T0-.072,T0+.062,T0+.298)
  g=breath(t-.183*k,144.724,144.988,145.278)
 return cubic(-139.+617.j,208.+923.j,587.+1123.j,1038.+652.j,k)+ \
        k*(6.3*s+1j*(-12.*s+12.*f-23.*g))+1j*(11.331*f-6.*g)
def ribbon(p,u):
 # Close up, the bough tapers into a young shoot.
 xy0=np.linspace(.0,1.,96)
 z=branch(p,xy0)
 d=1.j*np.gradient(z)
 d/=abs(d)
 r=2.2+48.61*(1.-xy0)**1.51
 a,b=(-1.,1.)if u==0 else (-.92,-.47)
 return shape(*[xy(k)for k in np.r_[z+r*a*d,(z+r*b*d)[::-1]]],())
def spine(v,t):
 v.path(ribbon(t,0),INK)
 v.path(ribbon(t,1),EDGE,.0,.61)
def cluster(v,t,alpha=1.):
 u=t-START
 # The field of softer leaves falls away behind the two singers.
 for j,(f,r,angle,z,h,k,c) in enumerate((
   (.113,65.,-69.,154.,.656,-9.,JADE),
   (.143,73.,-107.,207.,.744,11.,BLUE),
   (.177,54.,-84.,113.,.458,-7.,HAZE),
   (.208,54.,137.,207.,.56,-6.,JADE),
   (.273,52.,103.,115.,.723,7.,BLUE),
   (.387,54.,142.,174.,.463,6.,HAZE),
   (.395,51.,-139.,102.,.534,8.,DEEP),
   (.487,53.,62.,143.,.734,.0,JADE),
   (.462,45.,-113.,94.,.624,6.,BLUE),
   (.545,31.,-120.,74.,.479,-8.,HAZE),
   (.638,39.,83.,127.,.44,4.,BLUE),
   (.699,58.,38.,154.,.62,-8.,JADE),
   (.829,41.,16.,146.,.432,26.,HAZE),
   (.896,41.,-65.,104.,.483,8.,BLUE),
   (.941,34.,7.,91.,.526,14.,JADE),
   (.997,16.,-66.,103.,.571,-4.,HAZE)
 )):
  a=branch(t,f)
  b=t-.291*f
  gust=breath(b,T0-.169,T0+.086,T0+.38)
  grin=breath(b,144.656,144.848,145.184)
  jolt=3.2*sin(u*4.16-3.63*f+1.73*j)+3.1*gust-5.1*grin
  q=angle+jolt
  start=a+r*turn(q-k)
  bud(v,a,start,z/460.,q,h,c,None,.41*gust,.19*sin(5.32*u-j),k*.56)

# Keep the support and the tangent angle separate. The star lands on
# the upper point just as it reaches the bottom of the incoming arc.
LEAN=K(139.8,-25.,141.73,-28.,142.886,-26.,143.715,-27.,144.234,-29.,
   144.373,-29.,144.572,-24.8,144.746,-25.7,144.944,-19.91,145.201,-33.75,145.31,-32.22,145.49,-32.)
OTHER=K(139.826,-32.,141.621,-35.,142.981,-30.35,143.712,-33.,144.139,-34.1,
  144.475,-32.,144.692,-35.,144.943,-31.,145.054,-36.,145.163,-38.,145.37,-33.)
def sprig(t,j):
 u=t-START
 hit=breath(t,T0-.007,T0+.107,T0+.304)
 g=breath(t,144.692,144.935,145.261)
 if j==0:
  z=branch(t,.266)
  p=z+complex(31.+6.*sin(4.7*u),-109.+4.*sin(3.*u)+9.*hit+2.*g)
  theta=LEAN(t)
  h=1.016+.052*sin(u*4.62)+.084*hit+.05*g
  k=1.054
  c=SUNNY
  smile0=.44*breath(t,144.18,144.501,144.817)
  laugh=S(t,144.444,144.938)
  mood=(.718-.913j,max(smile0,.98*laugh),.016+.141*smile0+.881*laugh,.0,.052*sin(u*4.67))
  l=.256+.296*sin(u*4.6)-.623*hit
  r=.124+.387*sin(u*4.89)+.433*hit
 else:
  z=branch(t,.598)
  p=z+complex(54.+6.*sin(3.67*u),-98.-7.*sin(3.42*u)+4.*hit)
  theta=OTHER(t)
  h=1.013+.089*sin(4.88*u-.48)-g*.018
  k=.821
  c=FACE
  laugh=S(t,144.326,144.782)
  smile0=.0
  mood=(-.866-.476j,max(smile0*.97,laugh),.042+smile0*.187+.532*laugh,-.23,.08*sin(4.31*u))
  l=.171+.252*sin(u*5.1-.49)
  r=.087+.462*sin(u*4.78-.53)
 return Pose(t=t,pivot=z,p=p,end=p+turn(theta)*460.*k,k=1.,th=theta,sz=k,yaw=h,col=c,mood=mood,arc=l,flex=r)
def paint(v,q):
 bud(v,q.pivot,q.p,q.sz,q.th,q.yaw,q.col,q.mood,q.arc,q.flex,22.7)
def lyrics(v,t):
 jolt=breath(t,144.876,145.065,145.347)
 for j,(x,y,size,ink,th)in enumerate(((1244.,343.,177.,C,-6.),(1453.,318.,177.,C,-6.),
       (1287.,621.,238.,C,-4.5),(1587.,594.,258.,P,-6.))):
  h=S(t,145.019+.052*j,145.273+.038*j)
  if h<1.:
   v.sing('dleaf',x+19.*h,y-28.*h+3.*jolt,size,ink,'m900',1.,j,j+1,
      r=th+4.51*h,how='bloom',amplitude=.676,lead=.072 if j==0 else .173,a=1.-h)
 e=breath(t,144.086,144.375,144.731)
 v.star(1626.,216.,29.*e,P,1.,-12.,1.2)
 if jolt>.0:
  for a,r in ((-64.,41.),(-42.,57.),(-18.,36.)):
   q=turn(a);z=1711.+453.j+q*(41.+11.*jolt)
   v.line(*xy(z),*xy(z+r*jolt*q),P,7.86*jolt)
def branchlayer(v,t,peel=False):
 cluster(v,t)
 p,q=sprig(t,0),sprig(t,1)
 paint(v,p)
 if peel:stalk(v,q.pivot,q.p+turn(q.th)*8.*q.sz,q.col.face,14.3*q.sz,7.9*q.sz,22.7)
 else:paint(v,q)
 spine(v,t)
def illumination(v,t):
 from prismdog import FINAL
 FINAL.sky.draw_sky(v,t-141.266)
 stream.rain(v,t)
def main(v,t):
 from prismdog import stage
 stage(v)
def control(q):
 ops=oval_ops(q.arc,q.flex)
 def conv(x,y):return q.p+turn(q.th)*q.sz*complex(x,y*q.yaw)
 return np.array([conv(x,y)for row in ops for x,y in zip(row[::2],row[1::2])])
def aperture(v,t,q,x,y,r):
 # Open the blue blade at its actual edges into the next circular
 # composition. No detached insert between the two cameras.
 g=S(t,145.181,145.419)
 if g>.99999:
  v.dot(x,y,r,U)
  return
 z=lerp(q.p+.436*(q.end-q.p),complex(x,y),g)
 ang=(-180.,-69.,.0,85.,180.)
 out=[z+r*turn(ang[0]+q.th)]
 for a,b in zip(ang,ang[1:]):
  theta=radians(b-a)
  scale=(4./3.)*(sin(.25*theta)/cos(.25*theta))
  p=turn(a+q.th)
  u=turn(b+q.th)
  out.extend((z+r*p*(1.+scale*1.j),z+r*u*(1.-scale*1.j),z+r*u))
 pts=lerp(control(q),np.array(out),g)
 v.path(shape(xy(pts[0]),*(stamp(*pts[n:n+3])for n in (1,4,7,10)),()),mix(q.col.face,U,g))
 a=1.-S(t,145.155,145.218)
 if a>.0:
  v.c.saveLayerAlpha(None,round(255*a))
  blade(v,q.p,q.sz,q.th,q.yaw,q.col,q.mood,q.arc,q.flex)
  v.end()

def slip(v):
 import stardrift as m
 t=v.t
 if t<=145.126:main(v,t);return
 if t>=145.56:
  v.all(D);m.field(v);m.narrow(v);return
 x,y,r=m.disc(t)
 k=S(t,145.132,145.398)
 if k<1.:
  illumination(v,t)
 if k>0.:
  v.c.saveLayerAlpha(None,round(255*k))
  v.all(D);m.field(v);v.end()
 h=S(t,145.182,145.412)
 q=sprig(t,1)
 if h<1.:
  if h>.0:v.c.saveLayerAlpha(None,round(255*(1.-h)))
  with v.at(-34.*h,74.*h):branchlayer(v,t,True)
  if h>.0:v.end()
 aperture(v,t,q,x,y,r)
 v.dot(x,y,r+21.,L,.43*S(t,145.34,145.499),2.)
 lyrics(v,t)
 w=S(t,145.312,145.458)
 if w>.0:m.lit(v,power=.955,flood=(w,-2090.))
 m.lyrics(v,S(t,145.287,145.399))
 m.gold(v)
