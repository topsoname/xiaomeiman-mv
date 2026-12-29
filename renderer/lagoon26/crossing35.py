"""At sea, two hulls have one little red pennant.
The projection of the night ferry is measured at the lamp on the mast.
Transfer the paper pennant into that frame before a small following wave
passes through. Keep the real world-space horizon and all moving lamps.
"""
from paper import *
from dataclasses import dataclass,replace
import homewater as bay
import foreshore as sh
import voyage,lampboat
from relay import wavelet,pool
from indicate import turn,xy
from moonwake import blend
import cmath
@dataclass(frozen=True)
class Wake:
 center:float=9785.4
 length:float=29.6
 peak:float=45.
 size:float=1.
 lead:float=1.
 shine:float=.84
 tail:float=.92
 flag:float=.941
 pull:float=18.6
 foam:float=.956
 crown:float=1.
 settle:float=8.
 turn:float=0.
 def with_(self,**kw):return replace(self,**kw)
choice=Wake()
start=9767.34
stop=9809.81
def position(q):
 f=785.-50.*q.enter
 return complex(f,q.horizon+10.-3.*sin(2.95*q.enter))
def lamp(q):
 # Same camera used to project the returning ferry's wheelhouse.
 u=q.enter+.702
 roll=2.48*cos(4.72*u+.163)-.814*sin(1.782*u)
 b=lampboat.Board(192.291+u,21.-17.4*S(u,.0,3.4),7.21+.775*cos(3.1*u))
 m=complex(*b.pt(24.,-123.,0.))*turn(roll)+1.26j
 return position(q)-.343*m.conjugate()
def hinge(q,d):
 n=q.t*60.
 x=position(q)
 sea=q.horizon
 a=S(n,start,start+d.pull)
 o=q.st.h
 z=complex(o.boat[0]-o.x,o.boat[1]-o.horizon)+o.boat[2]*turn(o.boat[3])*(16.-576.j)
 st=lamp(q)
 # The crossing rides one surface. Solve scale and translation together,
 # preventing the hull from going down to catch the mast as it recedes.
 deck=o.sea(np.array([.0]))[0,1]-o.horizon
 ratio=(x.imag-st.imag)/(deck-z.imag)
 k=lerp(q.st.scale,ratio,a)
 tide=complex(q.st.px,sea)
 meet=st-ratio*z
 target=meet+(1.-d.flag)*complex(x.real-meet.real,0.)
 center=(1.-a)*tide+a*target
 return center,k,center+k*z,st
def draw_skiff(v,q,o,k):
 h=q.st.h
 with v.at(*xy(o),k):
  v.c.translate(-h.x,-h.horizon)
  sh.brine.vessel(v,h)
  sh.canvasail.paint(v,sh.canvasail.Sheet(h.u,h.boat))
def path(q,d):
 n=q.t*60.
 b=2.*(n-d.center)/d.length
 c=max(-1.,min(1.,b))
 p=.5+.5*c
 # Ease the first film of water forward, sending a slower shoulder
 # under the mast. Keep the crest in the tiny boat's coordinate frame.
 m=lamp(q)
 t=c*(1.+d.turn*(c*c-1.))
 x=m.real-112.*t+48.*(1.-S(t,-.996,-.381))*d.lead
 z=sin(pi*p)
 high=.5*(1.+cos(pi*min(1.,abs(c)*1.41)))
 e=S(z,.0,.7)
 lift=(.325*z+.53*high+.145*e)
 # Rise slightly in advance of the edge, leaving the rush of the water
 # to subside while the stern and its lantern windows come into sight.
 lift=lift**.83 if lift>.0 else .0
 # Bring the lip from the passenger's waterline to the ferry's.
 under=position(q).imag+20.1*(1.-S(n,start,start+d.pull))
 return x,under,b,p,z,e,lift
def ridge(v,q,d,x,y,b,p,z,e,lift):
 if z<.001:return
 # The small bar in the old drawing is replaced by a rising marine fold
 # with a cream-lit lip, then the much thinner return of the stroke below.
 bright=S(z,.0,.44)
 wide=d.size*(.51+.49*e)
 h=d.peak*lift/48.
 with v.at(x,y,wide,.0,h):
  v.curve([(-72.,1.1),(-39.,-.8,-28.,-2.53,-19.,-22.2),
           (-13.1,-35.3,-22.2,-45.2,-27.2,-45.7),
           (1.,-55.9,12.4,-30.6,23.,-19.7),
           (36.,-5.1,51.,-.788,81.,.6),(44.,7.61,-31.,8.31,-72.,1.1),()],
           0xff9ac7f2,0.,bright)
  v.curve([(-67.,1.3),(-19.,.0,-7.1,-9.2,-5.1,-26.),
           (-4.6,-37.3,-13.7,-44.1,-26.7,-45.8),
           (-3.1,-55.5,7.3,-37.8,15.1,-28.2),
           (31.,-10.8,34.,-8.3,55.2,-4.22),
           (10.9,-8.1,13.8,-27.1,3.9,-30.08),
           (7.9,-24.2,7.2,-16.7,12.,-10.9),
           (14.,-7.4,25.,-3.2,45.8,-2.97),
           (17.,.628,-21.7,6.6,-67.,1.3),()],C,.0,bright*d.foam)
  v.curve([(-18.,-43.4),(-6.21,-44.16,.36,-40.,5.,-32.6),(-5.,-41.1,-14.1,-39.2,-18.,-43.4),()],
     WH,.0,bright*d.foam)
  v.curve([(-10.,6.8),(19.,7.8,39.,5.,55.,3.4),
           (46.,6.,26.,9.,-10.,6.8),()],C,.0,bright*d.foam)
  v.curve([(-43.,.0),(-23.,-3.6,-14.5,-11.6,-10.4,-24.3),
          (-10.,-14.,-16.7,-2.,-43.,.0),()],0xff709bdd,.0,bright*.913)
 # Off-white droplets ride arcs and drop back through the lip one by one.
 for j,(left,a,delay,span,r) in enumerate([(-24.,43.,-.1,.71,2.96),(-29.,38.,.094,.66,2.17),(6.,37.,.257,.62,2.61)]):
  t=res(p,delay,delay+span)
  if not .0<t<1.:continue
  k=sin(pi*t)
  px=x+wide*(left+22.*t)
  py=y-h*(a*(1.-t)+24.4*k+14.)
  v.dot(px,py,r*k**.61,C,d.foam*bright)
 if d.shine>.0:
  # The glint follows the wave; do not give it its own second bounce.
  a=S(z,.17,.967)*d.shine
  u=complex(x-5.42*wide,y-48.4*h)
  pool(v,*xy(u),28.4,25.1,P,.42*a)
  v.star(*xy(u),d.crown*(5.31+7.71*e),P,a,29.1-46.*p)
  v.star(*xy(u),d.crown*(3.33+4.81*e),WH,a,29.1-46.*p)
def tail(v,q,d,x,y,b,p,z,e,lift):
 n=q.t*60.
 weight=S(n,max(start,d.center-.5*d.length-4.),d.center-3.6)*(1.-S(n,d.center+3.2,min(stop,d.center+.5*d.length+d.settle)))
 if weight<.001:return
 u=d.tail*weight
 travel=32.*S(n,d.center-4.,d.center+13.)
 # The reflected crest splits at its brightest point and the last
 # foam comes to rest near the approaching side of the harbour.
 for j in range(4):
  f=j/4.
  k=sin(pi*sat(.115+f*.81))
  x0=x+travel+8.*sin(2.81*j+p*6.1)+16.*f
  xb=y+7.+6.*j+1.19*sin(j*4.+n*.14)
  wavelet(v,x0,xb,(11.+k*17.)*lerp(1.,.53,S(b,.3,1.)),1.6+1.38*k,
         P if j in (0,2)else C,u*(.31+.386*k)*(.93-.127*j))
def take(q,v,d):
 n=q.t*60.
 x,y,b,p,z,e,lift=path(q,d)
 shape=polygon([(x-4.,-128.),(x-4.,y-41.),(x-2.,y-22.),(x-6.,y+2.),
         (x-11.,y+11.),(x-11.,1418.),(-192.,1418.),(-192.,-128.)])
 shape.close()
 if b<.63:
  o,k,at,mark=hinge(q,d)
  with v.at():
   if b>-.83:v.clipshape(shape)
   draw_skiff(v,q,o,k)
 if b>-.96:
  with v.at():
   if b<.77:v.clipshape(shape,True)
   blend(v,S(b,-.96,-.732),voyage.ferry_moon,q.enter,q.horizon)
 tail(v,q,d,x,y,b,p,z,e,lift)
 ridge(v,q,d,x,y,b,p,z,e,lift)
def install():
 if getattr(bay,'_crossing35',False):return
 bay._crossing35=True
 original=bay.Passage.crest
 def paint(q,v):
  n=q.t*60.
  if not start<n<stop or choice is None:return original(q,v)
  take(q,v,choice)
 bay.Passage.crest=paint
