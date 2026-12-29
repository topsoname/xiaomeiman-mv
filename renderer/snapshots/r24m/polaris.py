"""Look steadily into one patch of sky until the stars resemble a dog."""
from littlewish import actor,sit,ORIGIN,SCALE,screen,Reach,gesture,gaze,unit
from nightpaw import Pad,Seat
from nightcoat import DUSK
from paper import *
from canis import glimmer,haze
from indicate import xy,turn
from nestline import un
from breezy import breath
from functools import cached_property,reduce
from dataclasses import replace,dataclass
BEGIN=141.266
SNOW=0xffdce9ff
BEAD=0xffffd777
SLATE=0xff6380c8
OCEAN=replace(DUSK,back=0xff3558ab,face=0xffddecfa,inner=0xff94bafd,blush=0xfffa7860,collar=R)
CLOUD=replace(OCEAN,back=0xff254584,face=0xff8cadf6,inner=0xff759ee8,collar=BEAD,blush=P)
ROSE=replace(OCEAN,back=0xff335499,face=0xfffff1d9,inner=0xfffa8968)
SILVER=replace(OCEAN,back=0xff203a75,face=0xffb3cafd,inner=0xffb6cdff,collar=R,blush=0xfffa8773)
GOLD=replace(OCEAN,back=0xff344e89,face=0xffffd885,inner=0xffffd966,collar=R,blush=R)
NIGHT=replace(OCEAN,back=0xff25396b,face=0xff5779c5,inner=0xff41609e,blush=P,collar=P,
             lip=0xff142451,tongue=P,eye=D)
PALETTE=(OCEAN,CLOUD,ROSE,SILVER,GOLD,NIGHT)
@dataclass(frozen=True)
class Setup:
 which:int=0
 age:float=2.236
 reach:float=2.24
 size:float=1.
 x:float=-3.
 y:float=.0
 pen:float=1.
 body:float=1.
 stars:float=1.
 look:float=0.
 def __post_init__(self):
  g=gaze(self.age)
  s=Seat(self.age,g,PALETTE[self.which])
  p=Pad(s,gesture(self.reach))
  object.__setattr__(self,'dog',s)
  object.__setattr__(self,'foot',p)
 @property
 def origin(self):return complex(self.x,self.y)+(1.-self.size)*(505.+538.j)
 def view(self,z):return self.origin+screen(z)*self.size
 @cached_property
 def edge(self):
  s=self.dog
  p=self.foot
  parts=(*s.outline,p.outline,s.face.outline())
  m=s.face
  dir=(m.nip-m.plane(1257.,282.))/64.
  def n(x,y):return xy(m.nose+complex(.86*x,.9*y)*dir)
  def trip(*a):return sum([n(x,y)for x,y in zip(a[::2],a[1::2])],())
  ridge=shape(n(-34.,-5.),trip(-32.,-24.,31.,-27.,34.,-8.),
    trip(37.,3.,15.,26.,5.,26.),trip(-3.,26.,-35.,7.,-34.,-5.),())
  all_edges=reduce(un,(*parts,ridge))
  measure=sk.PathMeasure(all_edges,True,1.72)
  outer=sk.Path()
  while measure.getLength()<2363. and measure.nextContour():pass
  measure.getSegment(.0,measure.getLength(),outer,True)
  outer.close()
  return outer
 def silhouette(self,v,col,width=1.,opacity=1.):
  with v.at(*xy(self.view(0.j)),self.size*SCALE):
   v.path(self.edge,col,width,opacity)
 def paint(self,v):
  with v.at(*xy(self.origin),self.size):
   sit(v,self.dog,self.foot)
  self.silhouette(v,0xffd9ebff,5.7*self.pen,.91)
 @cached_property
 def guide(self):
  s,p=self.dog,self.foot
  f=s.face
  q={
   'ear':f.back(1170.,63.),'crown':f.skull(1102.,173.),
   'tip':f.near(987.,150.),'brow':f.skull(1224.,149.),
   'muzzle':f.skull(1336.,233.),'nose':f.nose,
   'jaw':f.skull(1302.,414.),'eye':f.eye,'mouth':f.nip,'ridge':f.skull(1349.,327.),
   'ruff':f.skull(973.,384.),'neck':f.skull(1065.,456.),
   'breast':s.body(1290.,643.),'badge':s.star+turn(5.*sin(5.4*self.age)+1.6*s.g.roll)*38.j,
   'toe':p.pad(-15.,-112.),'wrist':p.pad(53.,-11.),
   'arm':p.e+54.j*unit(p.b-p.a),'mid':p.e-59.j*unit(p.b-p.a),'base':s.leg(1162.,935.),
   'heel':s.hip(914.,927.),'hip':s.hip(955.,713.),'brisket':s.body(1184.,763.),
   'elbow':s.leg(1129.,664.),'side':s.body(826.,717.),
   'back':s.body(994.,584.),'bend':s.leg(1199.,937.),'knee':s.hip(1049.,818.),
   'curl':s.flag(875.,552.),'trail':s.flag(981.,513.),'plume':s.flag(881.,443.),
   'tail':s.flag(758.,554.),'rump':s.flag(828.,694.)}
  return {name:self.view(z)for name,z in q.items()}
def samples(v,m,show=1):
 pts=m.guide
 if show:
  m.paint(v)
 else:
  m.silhouette(v,SNOW,3.,.69)
 for path in ['curl trail plume tail rump heel base elbow','rump back neck ruff tip crown ear brow muzzle jaw badge','hip elbow badge arm wrist toe']:
  nodes=[pts[n]for n in path.split()]
  for a,b in zip(nodes,nodes[1:]):
   v.line(*xy(a),*xy(b),C,2.46,.8)
 for k,z in pts.items():
  if k not in ('side','breast','eye','knee','nose'):
   if k in ['tip','ear','muzzle','curl','toe','hip','base','heel','badge']:
    haze(v,z,37.,P,.44)
    glimmer(v,z,18.,C)
   else:v.dot(*xy(z),5.3,BEAD)
