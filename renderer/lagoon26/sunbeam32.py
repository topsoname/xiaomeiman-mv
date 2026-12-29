"""Quiet the line of reflected sky only as the first ring travels through it."""
from capillary32 import *
from capillary32 import start as begin
from capillary32 import tests as water
@dataclass(frozen=True)
class Order(Ink):
 retire:float=.0
 beam:float=.0
default=Order(**vars(water[2][1]))
tests=[(pilot,z)for z in [default,default.mod(retire=37.,beam=.22,cool=.353,dim=.599,front=.761,rim=.876,side=.061,arc=.769,opacity=.77),default.mod(retire=28.,beam=.44,cool=.352,dim=.711,front=.731,side=.025,arc=.764,opacity=.723),default.mod(retire=41.,beam=.29,dim=.652,cool=.321,front=.792,side=.0,rim=.707,arc=.655,solar=.576,opacity=.718,stroke=1.24,rip=.815)]]
class Recede:
 def __init__(self,v,b,a):self.v=v;self.b=b;self.a=a
 def __getattr__(self,k):return getattr(self.v,k)
 def poly(self,pts,col,sw=.0,a=1.,close=False):
  if col==C and sw==3.5 and a==.88 and len(pts)>35:
   lo=self.a*self.b.retire
   w=pts[-1,0]-pts[0,0]
   # A single moving edge. Trim in coordinates along the real moving line.
   start=min((len(pts)-1)*lo/w,.63*len(pts))
   i=int(start)
   if i+1<len(pts):
    q=pts[i]*(i+1-start)+pts[i+1]*(start-i)
    pts=np.vstack([q,pts[i+1:]])
   a*=1.-self.b.beam*self.a
  return self.v.poly(pts,col,sw,a,close)
def start(style):
 begin(style)
 water_before=jar.fluid
 @wraps(water_before)
 def liquid(v,m,t,impact=.0,night=False):
  code=wave.selected[0]
  if code and code[1].retire and night:
   strength=S(v.t*60.,7907.6,7918.46)*(1.-S(v.t*60.,7918.46,7933.21))
   if strength>.000001:v=Recede(v,code[1],strength)
  return water_before(v,m,t,impact,night)
 jar.fluid=liquid
def install():start(tests[1])
