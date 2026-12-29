"""The flower rests on the finger, then takes a little of the gesture with it.
Local time 0..2.4 s. The hand and the flower share the same eased contact.
"""
from paper import *
from handstar import fingers,project,spin,curves,norm,perp,cubic,taper,INK,TONE,W as BIND
from acting_curves import Curve as K

A=np.array([345.,381.])
E=np.array([224.,251.])
W=np.array([145.,153.])
SHOULDER=K(-.23,-4.9,.073,-6.8,.502,-2.32,.84,-.31,
           1.045,-.73,1.375,2.2,1.655,1.47,2.213,-1.24,2.67,-1.61)
ELBOW=K(-.108,-4.2,.16,-7.58,.541,-4.64,.906,-1.48,
        1.095,-2.79,1.437,2.23,1.972,-2.4,2.655,-3.15)
TILT=K(-.15,47.,.256,39.,.586,36.,.878,38.54,1.12,35.93,
        1.431,44.8,1.691,46.,2.33,39.,2.68,41.)
ROLL=K(-.1,53.,.117,54.,.752,62.,1.1,61.,1.67,53.8,2.52,59.22)
INDEX=K(-.14,.47,.26,.03,.881,1.,1.187,.70,1.439,.95,2.17,.21,2.72,.38)
OTHERS=K(-.12,.72,.324,.145,.766,.54,1.17,.469,1.517,.92,2.382,.382,2.6,.42)
LITTLE=K(-.17,.31,.395,.86,1.076,.27,1.35,.33,1.63,-.24,2.44,.36)
FLEX=K(.21,.35,.66,.17,.868,0.,.99,1.,1.092,.82,1.297,-.39,1.621,.47,2.45,.14)

def grip(u):
 e=INDEX(u);m=OTHERS(u);n=OTHERS(u-.052);r=OTHERS(u-.082)
 c=LITTLE(u);a=FLEX(u)
 return fingers(np.array([TILT(u),ROLL(u),-7.+2*sin(3.8*u-.4),.969,
   -5.-6*e,-9.*e,15.-13*e+7*a,6.-18*e+9*a,
   0.,23.-12.*m+3*a,67.-39.*m,65.-46.*m,
   3.,27.-10.*n+3*c,82.-43.*n+6*c,86.-53.*n+9*c,
   9.,27.-9.*r+3*c,92.-34.*r+11*c,102.-46.*r+16*c,
   -39.,21.+8*c,-18.+7.*e,4.,-6.+5*e,-9.]))

class Touch:
 def __init__(self,u):
  self.a=SHOULDER(u)
  self.b=ELBOW(u)
  self.c=TILT(u)-43.
  self.elbow=A+spin(E-A,self.a)
  self.wrist=self.elbow+spin(W-E,self.b)
  g=grip(u)
  self.F=project(g.F)-BIND+self.wrist
  self.T=project(g.T)-BIND+self.wrist
  self.digits=[curves(f,i) for i,f in enumerate(self.F)]
  self.thumb=curves(self.T,-1)
 def tip(self):
  _,b=self.digits[0]
  k,l,m,n=np.vstack((b[0],np.array(b[1]).reshape(3,2)))
  return (k+3*l+3*m+n)*.125
 def shoulder(self,p):
  return A+spin(p-A,self.a)
 def arm(self,r):
  return self.elbow+spin(r,.5*(self.a+self.b))
 def hand(self,r):
  return self.wrist+spin(r,self.c)

def outline(p):
 # Wrist narrows towards the two bones before fanning out around the
 # thumb. The arc connecting the knuckles remains behind their fingers.
 high=np.array(p.digits[0][1][-1][-2:])
 low=np.array(p.digits[3][0][1][-2:])
 knuckle=np.array(p.digits[3][0][0])
 tangent=norm(knuckle-low)
 h=p.digits[3][0][1]
 knuckle+=2.5*tangent
 def web(i,f):
  a,b=p.F[i,:2]
  return a+f*(b-a)
 root=web(1,.31)
 z=norm(p.F[0,0]-p.F[0,1])
 x=p.hand((13.55,-10.62))
 y=p.hand((-13.45,11.82))
 e=p.arm((20.71,-16.43))
 f=p.arm((-20.21,16.03))
 unit=spin((34.6,39.3),.5*(p.a+p.b))
 return shape(tuple(p.shoulder((349.,338.))),
    cubic(p.shoulder((276.,274.)),e+.6*unit,e),
    cubic(e-.6*unit,p.hand((26.,4.)),x),
    cubic(p.hand((4.,-22.)),high+z*22.,high),
    cubic(high-z*4.,root+(-3.,-6.),root),
    cubic(root+(0.,5.),web(2,.305)-(1.,6.),web(2,.305)),
    cubic(web(2,.305)+(2.,7.),web(3,.26)+(0.,-6.),web(3,.26)),
    tuple(low),
    cubic(2*low-h[2:4],knuckle-tangent*7.,knuckle),
    cubic(knuckle+8*tangent,p.hand((-28.,2.)),y),
    cubic(y+spin((12.,11.),p.b),f-.62*unit,f),
    cubic(f+.58*unit,p.shoulder((276.,335.)),p.shoulder((312.,385.))),())
def linework(v,p):
 path=outline(p)
 for a,b in [*p.digits,p.thumb]:
  path=sk.Op(path,shape(*(a+b[1:]+[()])),sk.PathOp.kUnion_PathOp)
 v.path(path,TONE)
 for i in (2,1,0):
  a,b=p.digits[i]
  # Tapers stop before reaching the base of the finger.
  taper(v,np.array(a[0])+spin((.45,3.),p.c),a[1][2:4],a[1][-2:],1.13)
  v.curve([a[1][-2:],a[2],a[3]],INK,2.27)
 a,b=p.thumb
 v.curve(a+b[1:]+[()],TONE)
 v.curve([a[2][-2:]]+a[3:]+b[1:4],INK,2.54)
 taper(v,np.array(a[1][2:4])+spin((3.,-2.3),p.c),a[1][2:4],a[2][-2:],1.22)
 taper(v,np.array(b[5][-2:])-(.4,.5),b[4][:2],b[3][-2:],1.27)
 v.path(path,INK,2.57)
 # A short crescent on the near thumb only.
 c,d=p.T[2:]
 h=norm(d-c);n=perp(h)
 taper(v,c+9.5*h-3.9*n,c+4*h+.2*n,c+5*h+3*n,.78)
 return path

@lru_cache(None)
def oldarm():
 return shape((-100.,-100.),(245.,-100.),(306.,258.),(305.,285.),
  (303.,315.,287.,351.,275.,373.),(261.,374.),(-110.,411.),())
@lru_cache(None)
def inside():
 return shape((-100.,-100.),(290.,-100.),(295.,269.),
              (300.,278.,301.7,291.,297.,309.),
              (290.,337.,272.,362.,264.,385.),(210.,398.),(-100.,398.),())
def trace(v,p):
 # Draw the lip behind the arm. The front half clips the moving arm.
 v.curve([(264.9,394.8),(264.,368.,269.,319.,273.,285.),
          (280.,281.,297.,271.,303.5,275.5),
          (309.,280.,308.8,287.,306.,297.),
          (303.,345.,278.,365.,267.9,396.),()],TONE)
 v.curve([(266.6,406.8),(263.2,396.2,264.2,384.,265.1,371.),(265.5,356.,269.,319.,272.35,285.1),
          (280.,281.,297.,271.,303.54,275.35),
          (308.,279.,314.,287.,319.,293.)],INK,2.83)
 v.curve([(263.3,390.8),(262.,380.,268.,315.,272.,291.),
          (280.,286.,297.,274.,300.1,280.5),
          (303.7,291.,298.9,313.,295.8,322.5),
          (288.2,346.,264.93,383.,266.74,402.2),()],INK)
 with v.at():
  v.clipshape(inside())
  linework(v,p)
# Her other arm swings back. Keep the point where it passes through
# the opposite sleeve still, with less drag at the elbow than the wrist.
FOLLOW=K(-.226,-2.,.09,1.74,.313,9.43,.793,4.4,1.043,6.3,1.493,12.27,
          1.954,8.61,2.248,9.18,2.68,6.29)
TRAIL=K(-.13,-2.74,.188,2.12,.446,10.53,.823,6.23,1.195,12.1,
         1.641,16.69,2.153,11.87,2.703,9.63)
@lru_cache(None)
def nearhole():
 return shape((552.,611.),(572.,589.),(599.,573.),(628.,561.),
   (647.,572.),(670.,591.),(947.,624.),(900.,847.),(775.,812.),
   (676.,732.),(619.,701.),(568.,628.1),(565.,614.2),())
def trail(v,u):
 # Bottom frame edge is above the wrist throughout.
 a=FOLLOW(u); b=TRAIL(u)
 pivot=np.array([582.,591.])
 elbow=pivot+spin((69.,72.),a)
 wrist=elbow+spin((105.,96.),b)
 z=norm(elbow-pivot)
 d=norm(wrist-elbow)
 e=perp(norm(z+d))
 t=elbow+e*23.52
 f=elbow-e*24.9
 u=wrist+perp(d)*14.6
 l=wrist-perp(d)*14.8
 v.curve([(538.,624.),(545.,608.,569.,584.,589.,571.),
          (606.,560.,624.,555.,642.,560.5),
          (644.,561.,645.56,556.83,645.92,556.96),
          (653.8,561.92,646.9,574.,631.44,587.),
          (607.6,607.,571.3,628.7,538.,624.),()],0xff162647)
 v.curve([(606.,584.),(610.,570.3,614.,565.,641.1,562.57),
          (641.2,571.,629.,585.,614.5,595.4),
          (611.,591.,609.,588.,606.,584.),()],TONE)
 v.curve([(546.3,629.),(564.,627.2,576.3,622.,590.,617.2),
          (589.4,611.),(560.,622.),(558.4,624.54),(555.,626.5,542.,627.8,546.3,629.),()],INK)
 arm=[(564.,602.),(563.,592.,590.,573.,598.6,578.),
          cubic((608.,591.),t-36*z,t),
          cubic(t+27.*d,u-25.*d,u),tuple(l),
          cubic(l-28.*d,f+31.*d,f),
          cubic(f-27.*z,(573.,614.),(564.,602.)),()]
 v.curve(arm,TONE)
 v.curve(arm,INK,2.85)
def cel(v,p,tr):
 x,y,h,angle=tr
 with v.at(x,y,h/1536.,angle):
  v.c.translate(-.059*1024,-.028*1536)
  with v.at():
   v.clipshape(oldarm(),True)
   v.clipshape(nearhole(),True)
   v.art('sail',0,0,1536,0,0,quality='best')
  from bunting import front
  front(v,v.t-169.39)
  trace(v,p)
  trail(v,v.t-169.39)

from indicate import keys
def pose(u):
 w=sat(u/2.4)
 room=S(u,1.065,2.418)
 return (855-90*S(w,0,.82)-21.*S(u,1.42,2.44),333-191*out(w/.78)-27*w,
         1880+277*w+83*S(u,.02,1.39)-43.*room,2-6*sc(w)+.84*room)
def place(tr,local):
 x,y,h,angle=tr
 v=spin(local-(1024*.059,1536*.028),angle)*(h/1536.)
 return x+v[0],y+v[1]
def outer(u):
 # The initial derivatives are exactly those of the departing plume.
 # Match the following anticlockwise loop at 2.4 s on all four channels.
 r=keys(u,((0.,46.,28./1.83),(.867,56.88,5.),(1.142,57.62,0.),
           (1.72,53.78,-6.82),(2.4,46.457387287,-14.19604)))
 spin=keys(u,((0.,71.,-3*28.47/1.83),(.641,46.2,-19.18),(.883,42.77,-10.),
              (1.046,42.06,0.),(1.24,31.9,-79.),(1.823,-13.24,-49.),(2.4,-41.,-112./2.4)))
 return r,spin
LAND=.888
CAST=1.117
SINK=K(LAND,0.,1.002,1.,1.173,0.)
def locked(u):
 tr=pose(u)
 p=Touch(u)
 t=place(tr,p.tip())
 r,angle=outer(u)
 k=SINK(u)
 dx=1.106*1.01*r*(1.-.104*k)+.36
 x,y=pt(*t,-dx,angle-18.)
 return tr,t,(x,y,r,angle),p
@lru_cache(2)
def knot(u):
 # Match the tangent on takeoff too. With this the flower can leave the
 # finger smoothly even if a joint's timing is revised later.
 f=lambda q:np.array(locked(q)[2][:2])
 x,y=f(u)
 dx,dy=(f(u+1e-5)-f(u-1e-5))*5e4
 return (u,x,dx),(u,y,dy)
@lru_cache(64)
def reach(u):
 if LAND<=u<=CAST:
  return locked(u)
 tr=pose(u)
 p=Touch(u)
 t=place(tr,p.tip())
 r,angle=outer(u)
 if u<LAND:
  a,b=knot(LAND)
  x=keys(u,((0.,791.,-144/1.83),(.519,749.26,-53.),(.787,744.6,-19.),a))
  y=keys(u,((0.,149.,57./1.83),(.227,152.78,0.),b))
 else:
  a,b=knot(CAST)
  x=keys(u,(a,(1.366,655.,-217.),(1.817,609.,0.),(2.4,636.04476626,41.62805415)))
  y=keys(u,(b,(1.263,111.,-161.),(1.496,90.65,0.),(2.287,130.18,0.),
          (2.4,129.99630811,-2.95811431)))
 return tr,t,(x,y,r,angle),p
def petal(v,u,tip,p):
 from pollen import orbit
 orbit(v,u)
 drawflower(v,u,p)
def drawflower(v,u,p):
 x,y,r,spin=p
 for radius,ink in ((r*1.106,C),(r,R)):
  with v.at(x,y,radius,spin):
   for j in range(5):
    k=SINK(u) if j==1 else 0.
    v.oval(0,-.48*(1.-k*.104),.695*(1.+k*.073),1.06*(1.-k*.104),ink)
    v.c.rotate(72.)
 v.dot(x,y,.224*r,C)
