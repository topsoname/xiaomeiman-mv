"""The ferry's painted waterline. The paw hits the deck on the original
frame. The wave grows out of the hull/water intersections on either side.
"""
from paper import *
from indicate import xy
from vane_flight import push
from voyage_whale import pathxy
from pounce import OFF,LAND
HULL=((-129.,32.),(137.,32.),(126.,46.,114.,63.,94.,65.),
      (-105.,65.),(-117.,59.,-125.,42.,-129.,32.),())
BLUE=0xff406ccd
INK=0xff234baf
FLANK=0xff658fe0
SURF=0xffb7e9ff
WARM=0xffffdc91
class Water:
 def __init__(self,q):
  self.t=t=q.t
  self.boat=q.boat
  air=S(t,OFF-.016,OFF+.226)*(1.-S(t,LAND,LAND+.087))
  self.dip=push(t,LAND,LAND+.086,LAND+.34)
  self.touch=(1.-air)*2.56+.73*push(t,.47,.641,.81)
  self.draft=2.57+self.touch+2.58*self.dip
  self.slope=sin(radians(q.boat.angle))*.513
  self.level=lambda x:65.-np.clip(self.draft+x*self.slope+
   .707*np.sin(3.43*t-.057*x)+.291*np.cos(.106*x+3.71*t),1.63,10.35)
  self.edges={s:self.edge(s) for s in (-1,1)}
 def edge(self,s):
  # The two cubic arcs are not mirror images. On each, travel from
  # the dry bow down to the submerged keel and solve the contact.
  xx=[-129.,-125.,-117.,-105.] if s<0 else [137.,126.,114.,94.]
  yy=[32.,42.,59.,65.] if s<0 else [32.,46.,63.,65.]
  def value(f,a,b,c,d):
   h=1.-f
   return (a*h+3.*b*f)*h*h+(3.*c*h+d*f)*f*f
  a,b=.0,1.
  for _ in range(15):
   u=(a+b)*.5
   x=value(u,*xx)
   if value(u,*yy)<self.level(x):a=u
   else:b=u
  return x,self.level(x)
 def wake(self,v):
  t=self.t
  x0,y0=xy(self.boat.deck(-8.,64.))
  # Broken reflection under the bottom, in the horizontal frame of the sea.
  v.oval(x0,y0-.9,251.,17.3,INK,.527)
  for j in range(7):
   p=j/6.
   f=sin(5.16*t-.13*j+4.2*p)
   x=x0-103.+36.*j+6.28*f
   y=y0+5.28+4.54*sin(4.8*t+8.7*p)
   v.bar(x,y,23.+13.*cos(j*1.67),0.,FLANK,3.42,.78)
   if j%2:
    v.bar(x-14.*f,y+6.3,21.+18.*p,.0,C,1.83,.861-.21*f)
  # One pale line continues downstream of the near transom.
  for j in range(3):
   x,y=xy(self.boat.deck(-109.,61.31))
   x-=23.+j*19.36
   y+=2.54+4.48*j+1.6*cos(t*4.68-1.3*j)
   v.bar(x,y,54.-10.*j+9.*sin(t*3.71+j),.0,C if j<2 else SURF,2.64-.29*j,.864-.165*j)
 def cut(self,v):
  t=self.t
  lo=self.edges[-1][0]
  hi=self.edges[1][0]
  x=np.linspace(lo,hi,53)
  y=self.level(x)
  line=np.stack((x,y),axis=1)
  with v.at(*xy(self.boat.p),1.,self.boat.angle):
   with v.at():
    v.clipshape(shape(*HULL))
    v.path(pathxy(np.r_[line,[[hi+4.,71.],[lo-4.,71.]]],True),BLUE)
    v.path(pathxy(line+np.array([.0,1.39])),SURF,3.67,.87)
   v.path(pathxy(line),C,2.89,.958)
   v.path(pathxy(line[34:49]+[.0,1.13]),WARM,1.72,.76)
   v.path(pathxy(line[5:20]+[.0,3.2]),SURF,1.97,.773)
   for side in (-1,1):
    X,Y=self.edges[side]
    with v.at(X,Y,side,0.,1.):
     self.spill(v,side)
 def spill(self,v,s):
  t=self.t
  steady=1.67+.76*sin(4.8*t+s*.7)
  # A sheet at the contact, followed by droplets that become smaller
  # and more widely spaced as they leave the sheet.
  v.curve([(-7.,-.43),(5.3,-steady-2.1,11.,.4,19.,.86),
           (27.,1.6,32.,.81,36.,1.17),(21.,4.22,2.,3.39,-7.,1.34),()],C,a=.913)
  for start,load,hand in ((OFF,.653,1),(LAND,1.,-1)):
   age=t-start-(.057 if s!=hand else .0)
   if age<0. or age>.525:continue
   a=push(age,.0,.108,.296)*load
   if a>.001:
    z=23.*a
    with v.at(.0,.0,1.+.61*a,0.,1.):
     v.curve([(-10.,1.7),(-3.,-3.63-z*.13,3.,-z,14.,-z*.92),
      (10.,-z*.63,11.,-z*.41,14.,-z*.31),
      (17.,-z*.45,21.,-z*.53,25.,-z*.49),
      (18.,-4.,24.,.6,33.,1.1),
      (21.,3.81,1.6,4.32,-10.,1.7),()],SURF,a=S(a,.001,.17))
     v.curve([(-5.,.0),(2.,-5.-z*.35,3.,-z*.83,11.,-z*.876),
             (7.,-z*.48,10.,-2.,16.,.3),
             (20.,1.37,15.,2.72,11.,2.6),(-3.,1.7),()],C,a=S(a,.001,.14))
   for i,(delay,duration,reach,high,size) in enumerate(
      ((.048,.293,36.,48.,5.7),(.074,.299,67.,25.,4.3),(.097,.373,62.,54.,3.5),
       (.106,.309,87.,19.,2.84))):
    p=(age-delay)/duration
    if not 0.<p<1.:continue
    f=sin(pi*p)
    X=9.+p*reach*load
    Y=-4.*p*(1.-p)*high*load
    scale=f**.55*size*load
    with v.at(X,Y,scale,28.+137.*p):
     v.oval(.0,.0,.956,1.61 if i<3 else .943,C)
   z=res(age,.128,.473)
   if .0<z<1.:
    scale=sin(pi*z)
    v.bar(26.+z*58.,3.71+3.16*z,36.*scale,0.,C,2.66*scale**.46)
