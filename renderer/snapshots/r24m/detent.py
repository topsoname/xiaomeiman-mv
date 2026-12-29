"""The kitten has two stops to feel, one for focus, one for the shutter.
All positions in this file live on or behind the camera deck. Times are
counted from the musical pickup to the first word at 184.353.
"""
from releaser import *
from indicate import xy,turn
from curiosity import close
import notice
import kitlook as kit
MARK=184.353
FIRST=.662
SECOND=1.217
def decay(u,w=73.,d=.713):
 if u<=0.:return 0.
 a=w*sqrt(1.-d*d)
 return exp(-w*d*u)*(cos(a*u)+w*d/a*sin(a*u))
class Travel:
 def __init__(self,t):
  self.t=t
  # A soft fingertip touches before the return spring moves. Its light
  # compression takes up the first stop, then a firmer second push.
  ready=event(t,-.112,.328)
  hold=event(t,.257,.287)
  self.gap=26.*(1.-S(t,.208,.588))+6.51*ready+6.91*hold
  self.gap+=24.*S(t,1.342,1.633)
  self.gap+=8.*event(t+2.687,2.232,.392)-160.*(1.-S(t+2.687,2.001,2.466))
  at=S(t,.589,FIRST)
  full=S(t,1.108,SECOND)
  self.down=.34*at+.66*full
  self.down+=.014*event(t,FIRST,.11)-.013*event(t,.828,.149)
  if t>1.329:self.down=decay(t-1.329)
  self.press=.208*at+.32*event(t,.564,.176)+.512*full+.28*event(t,1.125,.17)
  self.press*=1.-S(t,1.325,1.488)
  self.x=-223.+3.8*ready-2.12*hold+2.76*S(t,1.36,1.621)-6.*event(t+2.687,2.046,.426)
  self.y=-225.+13.*self.down-self.gap
  self.z=RELEASE-1.8*ready
  self.ready=ready
  self.hold=hold
  self.sit=at
  self.full=full
def gesture(f,r,style=0):
 t=r.t
 q=notice.Take(2.687+t)
 # Start with the exact head, ears, eyes and brooch of the previous pose.
 peep=event(t,.302,.342)
 lead=event(t,.499,.43)
 lift=event(t,.78,.382)
 late=event(t,1.023,.39)
 emotion=S(t,.755,1.06)
 q.head+=complex(-5.6*peep-5.45*lead+8.4*lift-2.*r.full,
     -3.6*r.ready+6.74*lead-4.77*lift-.93*late-8.32*emotion-7.34*S(t,1.31,1.62))
 q.tilt+=2.8*peep-3.2*lead+8.12*lift+5.41*emotion-2.1*late
 q.bristle=5.23*S(t,.82,1.086)+2.88*S(t,1.358,1.483)-2.4*event(t,.398,.31)
 q.yaw+=f.setup.bearing*.559+2.62*lift+10.78*emotion
 q.pitch+=f.setup.tilt*.297+1.86*lead-4.12*lift-15.23*emotion
 shift=S(t,.685,.779)
 q.eye+=complex(.942*shift,-.735*shift)
 q.jaw=.274*lift+.47*S(t,1.271,1.471)
 q.blush+=.314*emotion
 q.neck=.52*q.tilt+6.24
 def openness(s):
  take=close(t,1.06+.035*s,.085,.134,.13)
  return (.93-.079*peep+.07*lift)*(1.-take*([1.,1. if s<0 else .116,.377][style]))
 q.lids=tuple(lerp(prev,openness(sign),S(t,-.263,-.077)) for prev,sign in zip(q.lids,(-1,1)))
 q.s*=f.weight(q.head.real,q.head.imag,-143.)
 q.head=f.vec(q.head.real,q.head.imag,-143.)
 q.tie=q.head+complex(44.,37.5)*q.s*turn(q.neck)
 return q
def elbow(f,r):
 # Upper and lower contours disappear behind the back. The toe and carpus
 # share the pivot of the cap, while the upper arm stays with the shoulder.
 p=f.vec(r.x,r.y,r.z)
 m=f.weight(r.x,r.y,r.z)
 sag=.71*r.down+.29*r.sit
 front=1.+.084*r.press
 up=1.-.122*r.press
 def toe(x,y):
  return p+complex(x*front,y*up)*m
 def elbow(x,y,z=-136.):return f.vec(x,y,z)
 h=3.6*r.ready+6.*r.hold
 a=toe(-43.,-33.)
 b=toe(-43.,-56.)
 c=toe(-26.,-76.)
 d=toe(-2.,-76.)
 e=toe(26.,-78.-h)
 g=toe(46.-4.*sag,-65.-h-8.*sag)
 high=toe(68.-5.*sag,-44.-h-10.*sag)
 lo=toe(40.,-16.-1.8*sag)
 j=elbow(-98.,-274.+7.*sag+7.7*S(r.t,.791,1.154))
 k=elbow(-54.,-268.+6.*sag,-163.)
 tip=elbow(-99.,-166.,-158.)
 tail=elbow(-133.,-174.+5.*sag)
 pre=toe(61.,31.-28.*sag)
 pts=[xy(a),(*xy(b),*xy(c),*xy(d)),(*xy(e),*xy(g),*xy(high)),
       (*xy(high+complex(15.,15.-8.*sag)*m),*xy(j),*xy(k)),
       (*xy(elbow(-36.,-236.)),*xy(elbow(-69.,-151.)),*xy(tip)),
       (*xy(tail),*xy(pre),*xy(lo)),
       (*xy(toe(34.,-2.)),*xy(toe(20.,0.)),*xy(toe(0.,0.))),
       (*xy(toe(-28.,0.)),*xy(toe(-43.,-9.)),*xy(a)),()]
 return shape(*pts),p,m,toe
def foreleg(v,f,r):
 a,p,m,toe=elbow(f,r)
 v.path(a,kit.FUR)
 v.path(a,N,5.5*m)
 for i in (-1.,1.):
  v.curve([xy(toe(i*14.,-2.7)),(*xy(toe(i*14.+1.,-8.)),*xy(toe(i*14.5+1.,-15.+2.*r.press)))],N,2.9*m)
def press(v,f,t,style=0):
 r=Travel(t)
 q=gesture(f,r,style)
 with f.setup.window(v):
  from shorepaw import mount,contact
  shoulder=mount(q,f,r)
  shoulder.draw(v)
  clarity=1.-.89*S(t,-.243,-.098)*(1.-S(t,.187,.514))
  prop(v,f,r.down,-88.671-33.*t+111.*S(t,1.066,1.478),clarity)
  contact(v,shoulder)
  with v.at():
   v.clipshape(f.mask,True)
   notice.head(v,q)
