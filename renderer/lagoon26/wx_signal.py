"""A sea horizon remains under the rooftops as the dial shrinks to a red lamp."""
from paper import *
from indicate import xy
import lantern, windward, weather
from relay import tint,pool,ray
from nightquay import wall
from graphics import cloud
from moonwake import blend
WARM=0xffffcc87
MILK=0xfffff5d9
ICE=0xff8ebbf2
PEACH=0xffffd8a6
PERSIMMON=0xfffc653c
SALMON=0xffed6845
STREET_SKY=(0xff96c3f4,0xffc6e0f5,0xfffff0d9,0xffffd498)
CLEAR_SKY=(0xffd7ecff,0xfffff7ea,0xffffefdb,0xffffdeb5)
def trail(v,x,y,w,c,a,flip=1.):
 # Wind has pulled a wisp out of the lee of each puff.
 if a<.002:return
 with v.at(x,y,flip*w/300.,.0,w/300.):
  v.curve([(-88.,.0),(-24.,-6.,-6.,1.,64.,-8.),(122.,-15.,167.,-.5,233.,1.),
     (108.,1.4,27.,9.,-88.,.0),()],c,.0,a)
  v.bar(74.,12.,66.,.0,c,2.68,a*.62)
  v.bar(136.,12.,20.,.0,c,2.22,a*.47)
def sky(v,t,d,turn,lit=1.):
 u=t-23.655
 if lit<.002:return
 colors=[tint(mix(i,j,turn),lit)for i,j in zip(STREET_SKY,CLEAR_SKY)]
 wall(v,-6.,-2.,1932.,1082.,colors,[0.,.36,.752,1.])
 if t<26.759:
  a=S(t,23.445,23.967)*(1.-S(t,26.176,26.728))
  if a>.002:
   h=909.+133.*(1.-S(t,23.31,24.062))+242.*S(t,26.073,26.912)
   x=62.-42.*S(t,23.452,24.125)-11.*u
   with v.at(x,h):
    v.curve([(-188.,-87.),(146.,-64.,287.,-115.,439.,-70.),
     (552.,-38.,687.,-64.,799.,-54.),(849.,-52.,892.,-35.,972.,-38.),
     (1087.,-41.,1089.,-24.,1139.,-24.),(1290.,-30.,1342.,4.,1495.,-27.),
     (1588.,-95.,1719.,-75.,1798.,-126.),(1941.,-201.,2214.,-149.,2390.,-151.),
     (2390.,6.),(-188.,6.),()],0xffbdd5ef,0.,a*.77)
    v.curve([(-172.,-118.),(159.,-147.,311.,-109.,419.,-64.),
       (489.,-30.,654.,-62.,755.,-29.),(804.,-11.,919.,-26.,1121.,1.),
       (-172.,1.),()],0xff90bcea,0.,a*.92)
    v.curve([(1300.,1.),(1444.,-11.,1544.,-32.,1606.,-39.),
     (1716.,-30.,1859.,-134.,2120.,-103.),(2120.,3.),()],J,0.,a)
    v.box(-168.,.0,2314.,201.,0xffa0c8ec,a=.91*a)
    v.line(-168.,1.,2130.,1.,MILK,3.11,.68*a)
    pool(v,1180.,32.,580.,71.,MILK,.74*a)
    for i in range(15):
     w0=13.+11.*sin(3.56*u-.847*i)
     y0=6.+(i*29.25)%56.
     x0=630.+(i*181.654)%893.+24.*sin(i*2.7+u*1.57)
     v.bar(x0,y0,2.*w0,.0,C,2.57+.4*i/10.,(.51+.33*sin(i+u*2.66))*a)
   trail(v,35.+13.*u,418.,265.,C,a*.71)
   trail(v,1875.-(t-24.)*23.,310.,221.,C,a*.83,-1.)
   trail(v,823.-16.*u,164.,175.,C,.58*a,-1.)
def air(v,t):
 if t<23.32:return initial_air(v,t)
 d=S(t,23.111,23.926);e=S(t,26.155,26.857)
 u=t-23.655
 v.all(mix(C,L,d*(1.-e)))
 p=S(t,26.17,27.1)
 age=t-26.602
 sky(v,t,d,p,S(t,23.32,23.893))
 ink=mix(C,L,S(t,26.187,26.931))
 cloud(v,lerp(1865.+475.*(1.-d)-27.*u,2006.-46.*age,p),182.-60.*p,405.-48.*p,ink)
 cloud(v,lerp(-56.-351.*(1.-d)+19.*u,130.-54.*age,p),232.-144.*p,327.+166.*p,ink)
 if t>23.3 and e<1.:
  rise=137.+213.*(1.-S(t,23.319,24.203))+286.*S(t,26.107,26.918)
  with v.at(0.,rise):windward.houses(v,.519+u*.057)
def dormant(v,y):
 # A shared reflection of the sky in the two unlit lenses. The broad band
 # passes under the visor, so the red signal is the only point of focus.
 v.dot(.0,y,98.,N);v.dot(.0,y,93.,D);v.dot(.0,y,85.,0xff334975)
 with v.at(.0,y):
  v.disc(0.,.0,84.7)
  wall(v,-86.,-86.,86.,86.,[0xff20335e,0xff3e5686,0xff253a65],[.0,.47,1.])
  v.curve([(-96.,17.),(-30.,23.,36.,8.,98.,-21.),(98.,-120.),(-96.,-120.),()],
          L,0.,.162)
  v.arc(0.,0.,80.,18.,129.,J,3.83,.59)
  v.arc(.0,.0,68.,204.,44.,C,4.11,.63)
  v.dot(*pt(.0,.0,68.,257.),2.62,C,.51)
  v.arc(.0,.0,69.,39.,28.,J,2.04,.65)
 lantern.visor(v,y-12.)
def brilliance(v,t):
 # Three beats, including the onsetting glint in a stronger final onset.
 # The soft pulse is contained inside the outline; do not wash out type.
 if t<23.876 or t>=26.608:return
 z,r,a=lantern.sign(t)
 ll=S(t,23.876,24.116)*(1.-S(t,26.191,26.591))
 if ll<.001:return
 p=pulse(t); fade=S(t,26.17,26.619)
 g=.17+.83*p
 with v.at(*xy(z),lantern.Z,a):
  s=r/lantern.Z
  pool(v,.0,.0,s*1.842,s*1.842,0xffff6e34,.315*ll*g)
  with v.at():
   v.disc(.0,.0,s)
   wall(v,-s,-s,s,s,[tint(R,.67*ll),tint(0xffd23c37,.42*ll),tint(R,.63*ll)],[.0,.784,1.])
   pool(v,-s*.12,-s*.21,1.27*s,1.36*s,0xffffaf4a,.119*ll+.749*ll*p)
   # Curved coat on the glass, with a single catchlight.
   with v.at(0.,0.,s/85.):
    v.curve([(-86.,8.),(-16.,16.,42.,-9.,92.,-39.),(93.,-99.),(-86.,-99.),()],C,0.,ll*(.097+.144*p))
    v.arc(.0,.0,83.,8.,156.,P,3.55,ll*(.283+.424*p))
    v.arc(.0,.0,65.,201.,46.,C,6.37,ll*.935)
    v.dot(*pt(.0,.0,65.,262.),3.67,C,ll*.94)
    v.arc(.0,.0,71.,34.,37.,C,2.27,ll*(.468+.231*p))
    if p>.035:
     gx,gy=pt(.0,.0,65.,221.)
     ray(v,gx,gy,9.57*p,ll*g,12.5,1.27)
def lamp(v,t):
 if t<23.876 or t>=26.608:return initial_lamp(v,t)
 z,r,a=lantern.sign(t)
 lantern.fixture(v,t,z,a)
 ll=(1.-S(t,26.186,26.608))*S(t,23.876,24.121)
 with v.at(*xy(z),lantern.Z,a):
  v.dot(.0,.0,r/lantern.Z,mix(R,N,.132*ll*(1.-pulse(t,1))))
  lantern.corona(v,t)
 brilliance(v,t)
def install():
 if getattr(lantern,'_harbourglass',False):return
 global initial_lamp,initial_air
 initial_lamp=lantern.lamp;initial_air=lantern.shorelight
 lantern._harbourglass=True
 lantern.dark=dormant
 lantern.shorelight=air
 lantern.lamp=lamp
