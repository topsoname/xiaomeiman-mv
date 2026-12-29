"""Sunlight in the porthole. The gap in the headlands is always under
the sun, and the reflected light tilts into the entrance of the mirror.
All positions are in the round 778-unit opening, before the outer pan."""
from paper import *
from indicate import xy
from relay import tint,pool,ray
import glee
START=110.229
CLOSE=114.102
END=116.349
def wash(v,dst,colors):
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeLinear(dst,[tint(c,a) for t,c,a in colors],[t for t,c,a in colors]))
 v.c.drawPaint(p)
def banks(v,h,k,u):
 # A pair of small receding silhouettes under the cloud.
 with v.at(.0,h):
  v.curve([(-411.,-49.),(-355.,-49.,-323.,-18.,-253.,-22.),
   (-188.,-26.,-125.,-71.,-63.,-54.),
   (-23.,-47.,69.,-4.,136.,.0),(-411.,.0),()],J,a=.615*k)
  v.curve([(-422.,-36.),(-376.,-34.,-357.,-39.,-329.,-29.),
   (-295.,-17.,-263.,-28.,-238.,-18.),(-211.,-8.,-146.,-10.,-109.,.0),
   (-422.,.0),()],U,a=.441*k)
  v.curve([(227.,.0),(307.,-11.,327.,-39.,404.,-43.),
   (408.,.0),()],J,a=.695*k)
  v.curve([(283.,.0),(344.,-7.,377.,-31.,413.,-31.),(413.,.0),()],U,a=.361*k)
def ribbon(v,x,y,w,h,c,k):
 if k<.001:return
 with v.at(x,y,w,.0,h):
  v.curve([(-1.,.0),(-.713,-.17,-.693,-.83,-.408,-.784),
    (.0,-.709,.028,-1.08,.398,-.494),(.572,-.373,.593,-.134,1.,.0),
    (.59,.414,.471,.118,.201,.369),(-.107,.686,-.319,.174,-.652,.394),
    (-.882,.36,-.891,.082,-1.,.0),()],c,a=k)
def sea(v,u,o,k):
 h=o.horizon
 z=o.sun(u).real
 # The flower opens on a small patch of water. The low banks
 # already belong to this scene by the time its centre is the sun.
 v.box(-445.,h,896.,524.,U)
 if k<.001:return
 with v.at():
  v.clipshape(shape((-432.,h),(432.,h),(432.,h+437.),(-432.,h+437.),()))
  wash(v,[(.0,h),(.0,h+326.)],[(.0,L,.537*k),(.032,J,.591*k),(.309,U,.0),(.703,0xff294a9d,.166*k),(1.,D,.47*k)])
  # Long, cool ribbons between the broken warm reflections.
  for j,(x,y,w) in enumerate((
    (-366.,25.,51.),(-246.,34.,28.),(-133.,12.,53.),
    (36.,29.,48.),(273.,28.,38.),(229.,55.,24.),
    (348.,79.,67.),(-271.,92.,54.),(-367.,131.,43.),
    (-347.,163.,75.),(-286.,214.,51.),(303.,132.,51.),(332.,197.,43.),
    (194.,258.,59.),(82.,311.,44.))):
   a=2.1*u-1.618*j
   r=w*(.91+.188*sin(a))
   x+=13.*cos(.724*a)
   ribbon(v,x,h+y+1.42*sin(a),r,3.9+.017*y,L,(.231+.122*sin(a+.55))*k)
  v.line(-401.,h,401.,h,C,2.51,.874*k)
  # Strong, distant highlights are shorter and closer together.
  # Keep the whisker plane clear to the right of the advancing face.
  wink=event(u,.534,.773)
  reply=event(u,1.253,.581)
  passby=event(u,2.264,.435)
  with v.at(z,h):
   pool(v,2.,9.,98.,109.,P,(.173+.119*wink+.143*reply)*k)
   for j,(x,y,w) in enumerate((
     (-7.,5.,27.),(13.,10.,12.),(-4.,16.,13.),(3.,21.,17.),
     (-6.,27.,8.),(21.,34.,16.),(8.,42.,14.),
     (45.,46.,7.),(17.,57.,11.),(53.,63.,25.),
     (26.,83.,11.),(75.,95.,18.),(39.,111.,17.),
     (93.,116.,6.),(47.,146.,18.),(124.,159.,29.),(73.,191.,24.))):
    a=3.01*u-2.38*j
    rise=event(u,.484+.03*j,.442)+event(u,1.268+.021*j,.42)
    length=w*(.833+.277*sin(a)+.31*rise)
    xx=x+(5.43+.053*y)*sin(a*.714)
    # Foreshorten the sun path on the face side, without letting
    # a tip join a white band as the smile lifts the whiskers.
    edge=-13.+25.*S(y,9.,57.)
    x0=xx-length
    xx+=max(.0,edge-x0)*S(u,.328,.527)
    yy=y+sin(a*1.052)*(.515+.0077*y)
    shine=.63+.251*sin(a+.44)+.119*rise
    light=lerp(.872,.358,S(y,24.,103.))*shine*k*S(u,-.496,-.104)
    v.line(xx-length,yy,xx+length,yy,mix(C,P,.164+.148*rise),2.73+.022*y,light)
   ray(v,10.,22.,9.4*wink,k,-4.1)
   ray(v,37.,57.,12.3*reply,k,-4.1)
   ray(v,68.,95.,14.7*passby,k,-4.1)
def deck(v,u,o,k):
 v.all(L)
 wash(v,[(.0,-399.),(.0,o.horizon)],[(.0,J,.416*k),(.486,L,.0),(.86,X,.288*k),(1.,C,.616*k)])
 z=o.sun(u)
 pool(v,*xy(z),184.,167.,P,.259*k)
 glee.cloud(v,-156.+12.*u,-202.,253.,C)
 banks(v,o.horizon,k,u)
 sea(v,u,o,k)
def outer(v,u,o=glee.MAIN,light=True):
 if not START<=v.t<CLOSE:return _outer(v,u,o,light)
 k=S(v.t,110.229,110.548)
 deck(v,u,o,k)
 if light:glee.sol(v,u,o)
 glee.cat(v,u,o)
def words(v,u):
 if not 113.176<=v.t<114.307:return _words(v,u)
 # The porthole expands to the right. Its caption keeps the same
 # breathing space until its last thin stroke has dissolved.
 with v.at(96.*S(v.t,113.207,113.795),-4.3*S(v.t,113.311,113.765)):
  _words(v,u)
_outer=glee.sky
_words=glee.bright
def install():
 if getattr(glee,'_isle6_sea',False):return
 glee._isle6_sea=True
 glee.sky=outer
 glee.bright=words
