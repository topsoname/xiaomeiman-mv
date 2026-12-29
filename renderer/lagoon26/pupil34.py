"""The soundless answer at the crossing. A convex pane follows the
actual pendulum and its collapsing hinge. Everything remains inside
the two shaded pieces of glass. Draw the retaining rims only once."""
from paper import *
from nightquay import wall
from relay import pool
import lantern
import meniscus34 as g
import conch27_bellows as folds
def track(t):
 arch=1.-.621*S(t,26.133,26.791)
 k=S(t,23.402,24.177)*(1.-.514*S(t,26.133,26.791))
 y,scale,*_=folds.parts(k)[1]
 z,_,a=lantern.sign(t)
 actual=(z-lantern.TOP)/lantern.Z+y*arch*complex(-sin(radians(a)),cos(radians(a)))
 return -actual.real,557.-actual.imag,scale*arch,a
def changed(v,t,p):
 offx,offy,scale,ang=track(t)
 world=g.Set(t,p).world()
 pts=np.array(world.points)
 pts[:,0]+=offx;pts[:,1]+=offy
 xy,mag=g.solve(pts,p.R*scale)
 with v.at(.0,.0,1.,-ang):
  g.paint(v,world.strokes,xy/scale,mag/scale,mapcolor)

def upper(v,y,op):
 t=v.t
 w=pulse(t,1,.016)
 with v.at(.0,y):
  v.disc(.0,.0,84.7)
  # A single pale cloud by the harbour on the upper pane.
  with v.at(.0,.0,1.,-lantern.hinge(t)[1]):
   drift=11.+7.*(t-25.3)+2.77*sin((t-24.4)*3.67)
   with v.at(drift,.3,.865,-7.):
     v.curve([(-55.,.0),(-58.,-6.,-50.,-10.,-42.,-8.),
       (-39.,-18.,-31.,-21.,-22.,-16.),(-10.,-36.,16.,-27.,16.,-11.),
       (35.,-17.,45.,-11.,44.,-.0),(13.,-1.84,-19.,-.21,-55.,.0),()],L,.0,.096*op)
     v.bar(-29.,6.,23.,.0,L,2.2,.16*op)
   v.curve([(-129.,37.),(-22.,16.,26.,22.,103.,13.),
      (137.,89.),(-128.,106.),()],0xff11274b,0.,.352*op)
   v.curve([(-129.,37.),(-22.,16.,26.,22.,103.,13.)],0xff78a1d2,1.86,.237*op)
  pool(v,-14.,-72.,86.,31.,0xffff8762,(.026+.321*w)*op)
  v.arc(.0,.0,80.,222.,79.,0xffffb57e,2.89,.251*op*w)
def tune(t):
 return g.Street(R=341.,cat=309.,ledge=125.,dx=6.,h=1.051)
def mapcolor(k,c,a):
 if k=='kitten':
  c={N:0xff0b1c41,mix(N,U,.31):0xff19315a,R:0xffe96b4f}.get(c,c)
 return c,a
def frame(v,t):
 param=tune(t)
 wall(v,-87.,-87.,87.,87.,[0xff17294d,0xff47669a,0xff7098c6,0xff38597c,0xff172b55],[.0,.332,.605,.722,1.])
 changed(v,t,param)
 v.curve([(-96.,17.),(-30.,23.,36.,8.,98.,-21.),(98.,-120.),(-96.,-120.),()],L,0.,.105)
 pool(v,-16.,-51.,106.,77.,0xffffab7f,.018+.094*pulse(t,1,.032))

def coating(v,y,op,low):
 v.dot(.0,y,98.,N);v.dot(.0,y,93.,D);v.dot(.0,y,85.,0xff334975)
 with v.at(.0,y):
  v.disc(.0,.0,84.7)
  if not low or op<1.:
   wall(v,-86.,-86.,86.,86.,[0xff20335e,0xff3e5686,0xff253a65],[.0,.47,1.])
   v.curve([(-96.,17.),(-30.,23.,36.,8.,98.,-21.),(98.,-120.),(-96.,-120.),()],
          L,0.,.162)
  if low:
   if op<1.:
    m=sk.Paint(Alphaf=op);v.c.saveLayer(None,m)
    frame(v,v.t)
    v.c.restore()
   else:frame(v,v.t)
  else:upper(v,.0,op)
  v.arc(0.,0.,80.,18.,129.,J,3.83,.59)
  v.arc(.0,.0,68.,204.,44.,C,4.11,.63)
  v.dot(*pt(.0,.0,68.,257.),2.62,C,.51)
  v.arc(.0,.0,69.,39.,28.,J,2.04,.65)
 lantern.visor(v,y-12.)
def install():
 f=lantern.dark
 case=lantern.case
 if getattr(f,'_tides34',False):return
 used=0
 def housing(v,k):
  nonlocal used
  used=0
  return case(v,k)
 def dark(v,y):
  nonlocal used
  op=S(v.t,23.86,24.121)*(1.-S(v.t,26.368,26.626))
  if op<=.00001:return f(v,y)
  coating(v,y,op,used==0)
  used+=1
 dark._tides34=True
 lantern.case=housing
 lantern.dark=dark
