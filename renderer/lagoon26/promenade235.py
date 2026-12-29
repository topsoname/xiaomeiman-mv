"""Cottages built in two stacked viewing frustums.
Local X along the facade, +Y runs away from the audience, +Z skyward.
Distances are in world units, before scaling by the Blender scene unit.
"""
from dataclasses import dataclass,field
from math import cos,sin,pi,radians
from functools import lru_cache
import random
from dataclasses import replace
F=2976.
def h0(early):return 722. if early else 772.
def crane(early):return 46. if early else 0.
def cam(u):
 return (u-.605)*120.
def view(p,u,day):
 x,y,z=p
 return 960.+F*(x-cam(u))/y,h0(day)-F*(z-crane(day))/y
@dataclass(frozen=True)
class Site:
 key:str
 x:float
 y:float
 w:float
 d:float
 r:float
 style:str
 yaw:float
 spot:float
 band:int
 color:str
@dataclass
class Mesh:
 site:Site
 day:bool
 faces:list=field(default_factory=list)
 def __post_init__(self):
  a=self.site
  self.amp=120./a.spot
  self.base=((a.x-960.)*self.amp,F*self.amp,(772.-a.y)*self.amp)
  b=radians(a.yaw)
  self.co,self.si=cos(b),sin(b)
 def world(self,x,y,z):
  dx=self.co*x-self.si*y
  dy=self.si*x+self.co*y
  return tuple(h+b*self.amp for h,b in zip(self.base,(dx,dy,z)))
 def facet(self,kind,*pts):
  self.faces.append((kind,tuple(self.world(*p) for p in pts)))
 def box(self,kind,x1,y1,z1,x2,y2,z2,deck=False):
  p=self.facet
  for x,s in [(x1,-1),(x2,1)]:
   p(kind+'_e',(x,y1,z1),(x,y2,z1),(x,y2,z2),(x,y1,z2))
  p(kind,(x1,y1,z1),(x2,y1,z1),(x2,y1,z2),(x1,y1,z2))
  if deck:p(kind+'_t',(x1,y1,z2),(x2,y1,z2),(x2,y2,z2),(x1,y2,z2))
 def lights(self,base_z,n,h,w,beam=0.,arc=False):
  unit=self.site.w/(n+.5)
  for i in range(n):
   x=(i-(n-1)*.5)*unit
   z=base_z
   axis=x*.0-.28
   if arc:
    c=z+h-w/2
    a=[(x-.5*w,axis,z),(x+.5*w,axis,z)]
    a.extend([(x+.5*w*cos(j*pi/10),axis,c+.5*w*sin(j*pi/10))for j in range(11)])
    self.facet('arch',*a)
   else:self.facet('pane',(x-w*.5,axis,z),(x+w*.5,axis,z),(x+w*.5,axis,z+h),(x-w*.5,axis,z+h))
   if beam:
    self.facet('gleam',(x-w*.5,axis-.25,z+h-4.),(x+w*.5,axis-.25,z+h-4.),(x+w*.5,axis-.25,z+h),(x-w*.5,axis-.25,z+h))
 def balcony(self,z,depth=9.):
  l=self.site.w*.446
  self.box('lip',-l,-depth,z-4.,l,0.,z,True)
  self.box('iron',-l,-depth,z+9.,l,-depth+1.,z+10.8)
  for i in range(7):
   x=-l+(2.*l)*i/6.
   self.box('bar',x-1.,-depth,z,x+1.,-depth+1.,z+9.)
 def roof(self):
  a=self.site
  p=self.facet
  w=a.w/2;d=a.d;r=a.r
  f=a.style
  fall=1.9 if a.band<2 else 3.5
  apron=w+fall
  lead=-fall
  far=d+fall
  if f in ('tower','alto'):
   c=(.0,d*.475,r)
   l=(-apron,lead,0.);b=(apron,lead,0.);s=(apron,far,0.);q=(-apron,far,0.)
   p('roof_e',q,l,c);p('roof_e',b,s,c)
   p('roof',l,b,c)
   if f=='tower':
    self.box('iron',-1.,d*.475-1.,r-.4,1.,d*.475+1.,r+13.)
    self.box('sol',-2.6,d*.475-2.6,r+11.7,2.6,d*.475+2.6,r+17.1)
  elif f in ('hip','flat'):
   e=max(.0,.59*w);h=.5*d
   b=(-e,h,r);c=(e,h,r)
   p('roof_e',(-apron,lead,0.),(-apron,far,0.),b)
   p('roof_e',(apron,lead,0.),(apron,far,0.),c)
   p('roof',(-apron,lead,0.),(apron,lead,0.),c,b)
  else:
   p('wall',(-w-.4,-.04,-2.),(w+.4,-.04,-2.),(.0,-.04,r))
   if f=='gable' and a.band==2:
    p('pane',(-4.,-.41,.16*r),(4.,-.41,.16*r),(4.,-.41,.46*r),(-4.,-.41,.46*r))
   for s in (-1,1):
    lo=(s*apron,lead,-2.);hi=(0.,lead,r+1.8)
    if (a.x<960.)==(s>0):
     p('slope',lo,(s*apron,far,-2.),(.0,far,r+1.8),hi)
    p('ridge',lo,hi,(.0,lead-.43,r-2.6),(s*apron,lead-.43,-5.5))
 def build(self):
  a=self.site;w,d,r=a.w*.5,a.d,a.r
  T=a.style in ('tower','alto')
  if a.style=='cypress':
   for j in range(11):
    def pos(i,h):return (.91*w*cos(i*pi/5.5)*h,d*.5+w*sin(i*pi/5.5)*h,0.)
    a0,b0,_=pos(j,.68);a1,b1,_=pos(j+1,.68)
    u0=(a0,b0,-.484*r);u1=(a1,b1,-.484*r)
    p,q,_=pos(j,.99);p1,q1,_=pos(j+1,.99)
    self.facet('pine',(.0,d*.5,.0),u0,u1)
    self.facet('pine',u0,u1,(p1,q1,-r),(p,q,-r))
    self.facet('pine',(p,q,-r),(p1,q1,-r),(p1,q1,-358.),(p,q,-358.))
   return self
  self.box('wall',-w,0.,-399.,w,d,0.)
  if a.band:
   view_sign=1 if a.x<960 else -1
   x=(w+.11)*view_sign
   if a.band>=2 or T:
    for y in (.31*d,.63*d):
     for i in range(4):
      z=-26.-34.*i
      h,w0=(18.,7.)if not T else(23.,9.)
      self.facet('shade',(x,y-w0,z),(x,y+w0,z),(x,y+w0,z+h),(x,y-w0,z+h))
   if T:
    self.lights(-39.,1,31.,.41*a.w,arc=True)
    if a.style=='alto':
     self.box('bar',-1.,-.42,-25.,1.,0.,-7.)
     self.facet('sol',*((x,-.53,z)for x,z in [(-7.,-29.),(-5.,-25.),(-4.3,-21.),(-3.1,-19.),(-1.,-17.8),(1.,-17.8),(3.1,-19.),(4.3,-21.),(5.,-25.),(7.,-29.)]))
     self.facet('sol',(-2.1,-.6,-30.),(-2.,-.6,-32.),(.0,-.6,-33.),(2.,-.6,-32.),(2.1,-.6,-30.))
    self.box('lip',-w-2.,-3.,-50.,w+2.,d+2.,-45.,True)
    self.lights(-85.,2,22.,.165*a.w)
   else:
    n=max(2,int(round(a.w/33.)))
    for j in range(5):
     base=-27.-j*34.
     self.lights(base,n,19. if a.style=='loft' else 16.,min(11.5,a.w/n*.338),a.style=='gable' and j==0,a.style=='loft')
    if a.style=='loft':
     self.balcony(-30.)
     self.balcony(-98.)
   if a.band==2 and a.style in ('hip','tower','loft'):
    self.box('ridge',-w-2.,-3.6,-3.,w+2.,d+2.,0.)
  if a.style in ('gable','stack'):
   x=(-1 if a.x<960 else 1)*w*.48
   self.box('brick',x-4.,d*.623,r*.38,x+4.,d*.623+8.,r+6.,True)
   self.box('lip',x-5.,d*.623-1.,r+6.,x+5.,d*.623+9.,r+9.,True)
  self.roof()
  return self
def sites(case):
 # Variation of the weighted silhouettes. Interleave the gaps on the
 # middle ground so the skyline does not become a single repeated frieze.
 s=[]
 def add(*a):s.append(Site(*a))
 def front(key,x,y,w,d,r,f,angle,sp,col):
  add(key,x,y,w,d,r,f,angle,sp,2,col)
 def mid(key,x,y,w,d,r,f,angle,sp,col):
  add(key,x,y,w,d,r,f,angle,sp,1,col)
 front('west bend',-138,776,109,82,33,'hip',-9.,120.,'dark')
 front('hotel',14,748,107,109,36,'gable',-6.,124.,'tile')
 front('linen',135,795,76,51,29,'plain',-9.,114.,'dark')
 front('terrace',257,818,127,71,21,'loft',-8.,122.,'tile')
 front('quay',375,872,81,78,25,'stack',-14.,115.,'slate')
 front('west turn',505,908,103,70,29,'gable',-4.,117.,'slate')
 mid('harbour',-38,762,75,96,27,'hip',-9.,87.,'slate')
 mid('kiosk',87,728,71,60,18,'hip',-8.,85.,'slate')
 mid('porch',228,769,109,64,27,'plain',1.,79.,'slate')
 mid('post',341,792,67,70,27,'plain',-6.,77.,'slate')
 mid('shutters',444,843,93,56,24,'flat',4.,82.,'slate')
 mid('salt',559,869,66,45,13,'hip',8.,78.,'slate')
 mid('gong',185.,704.,53.,46.,42.,'tower',-6.,92.,'tile')
 front('east watch',1521,904,85,58,38,'gable',-3.,119.,'slate')
 front('canal',1642,853,95,70,24,'plain',8.,114.,'dark')
 front('east inn',1767,802,76,48,36,'stack',8.,121.,'tile')
 front('hostel',1872,791,93,86,21,'hip',8.,113.,'dark')
 front('salt market',2007,818,91,84,37,'gable',7.,121.,'tile')
 front('lantern',2140,750,98,104,24,'loft',12.,116.,'slate')
 front('beyond',2294,823,117,123,32,'plain',14.,124.,'dark')
 mid('east walk',1412,913,76,49,16,'hip',5.,87.,'slate')
 mid('stairs',1544,873,78,84,22,'plain',-3.,81.,'slate')
 mid('turn',1656,827,96,73,32,'hip',12.,84.,'slate')
 mid('library',1820,750,83,62,35,'plain',5.,91.,'slate')
 mid('trail',1940,785,113,77,24,'hip',0.,76.,'slate')
 mid('baths',2062,721,85,61,23,'plain',10.,83.,'slate')
 for i,(x,y,w,r,q) in enumerate([(315,739,19,108,88),(336,761,12,73,87),(528,815,18,88,83),
       (1451,871,14,71,82),(1715,742,23,103,87),(1694,772,13,95,89),(2027,726,24,88,91)]):
  mid('tree%02d'%i,x,y,w,32.,r,'cypress',0.,q,'blue')
 rng=random.Random(402)
 for band in range(2):
  x=-170.
  j=0
  while x<2246.:
   w=rng.uniform(34.,71.) if band==0 else rng.uniform(44.,91.)
   y=(879. if band==0 else 930.)+18.*sin(.0115*x+band)+rng.uniform(-16.,16.)-69.*(abs(x-958.)/948.)**2
   a=-1 if x<960. else 1
   j+=1
   add('far%d-%02d'%(band,j),x,y,w,w*.83,rng.uniform(.14,.39)*w,
       rng.choice(('hip','plain','gable','flat')),a*rng.uniform(-2.,15.),36.+band*24.+rng.uniform(0.,9.),0,'sky' if not band else 'milk')
   x+=w*rng.uniform(1.08,1.39)
 if case!='F':
  s=compose(s,case)
 return sorted(s,key=lambda v:v.spot)
def compose(s,case):
 # bell tower at the corner, two groupings of tiled roofs and the street
 # that slopes away beyond the last row. Clear the eye-line of the lamp.
 tower={'G':(258.,720.,50.,39.,42.),'H':(166.,679.,56.,44.,52.),
        'R':(331.,746.,55.,44.,48.),'S':(328.,751.,55.,44.,49.),'T':(330.,744.,55.,44.,46.),'O':(334.,744.,55.,44.,48.),'P':(318.,748.,58.,47.,52.),'Q':(337.,749.,54.,47.,44.),'K':(332.,744.,55.,44.,48.),'L':(331.,682.,55.,44.,53.),
        'M':(320.,738.,57.,43.,48.),'N':(172.,724.,52.,49.,46.),
        'I':(338.,733.,50.,45.,44.),'J':(164.,734.,52.,40.,47.)}.get(case,(254.,723.,52.,48.,43.))
 out=[]
 for a in s:
  if a.key=='gong':
   x,y,w,d,r=tower
   a=replace(a,x=x,y=y,w=w,d=d,r=r)
  if a.style=='cypress':
   if a.x in (315,336):a=replace(a,x=a.x+48.,y=a.y+15.)
   if a.x==528:a=replace(a,x=478.)
   a=replace(a,w=a.w*1.32)
  if a.style=='stack':a=replace(a,color='slate')
  if a.key=='terrace':
   a=replace(a,color='dark' if case in ('G','I') else 'tile',y=826.,w=116.)
  if a.key=='linen':
   a=replace(a,color='tile' if case in ('G','I') else 'dark',w=74.,y=807.,d=54.)
  if a.key=='hotel':a=replace(a,x=7.,y=762.,style='plain' if case!='H' else 'gable',color='dark' if case=='I' else 'tile')
  if a.key=='library':a=replace(a,y=727.,x=1863.,style='hip')
  if a.key=='canal':a=replace(a,y=872.,w=105.,style='loft' if case in ('G','J') else 'plain',color='slate')
  if a.key=='east inn':a=replace(a,x=1772.,w=76.,style='plain',y=823.)
  if a.key=='hostel':a=replace(a,x=1886.,y=804.,w=112.,style='gable')
  if a.band==0:
   if 800.<a.x<1020.:a=replace(a,y=a.y+(60. if case in ('G','H') else 31.))
   if a.style=='gable':a=replace(a,style='plain')
  if case in 'KLMNOPQRSTUVWXYZ':
   if a.key=='linen':a=replace(a,y=804.,color='tile' if case!='N' else 'dark')
   if a.key=='terrace':a=replace(a,color='dark' if case!='N' else 'tile',x=241.,y=839.,w=108.)
   if a.key=='hotel':a=replace(a,color='dark' if case!='N' else 'tile',x=-6.,y=742.,w=110.,r=30.)
   if a.key=='quay':a=replace(a,x=397.,y=881.,r=23.,style='plain')
   if a.key=='post':a=replace(a,x=341.,y=831.,r=20.)
   if a.key=='tower':a=replace(a,d=41.)
   if a.key=='gong' and case in 'KLMOPQRSTUVWXYZ':a=replace(a,style='alto')
   if a.key=='tree00':a=replace(a,x=411.,y=772.,w=23.)
   if a.key=='tree01':a=replace(a,x=435.,y=790.,w=13.)
   if a.key=='tree02':a=replace(a,x=187.,y=735.,w=24.)
   if a.key=='tree03':a=replace(a,x=1477.,y=883.,w=19.)
   if a.key=='library':a=replace(a,x=1870.,y=751.,w=95.)
   if a.key=='turn':a=replace(a,x=1637.,y=835.,w=86.)
   if a.key=='canal':a=replace(a,x=1624.,style='plain' if case in 'LN' else 'loft',y=867.,color='slate')
   if a.key=='east inn':a=replace(a,x=1772.,y=811.,r=39.)
   if a.key=='hostel':a=replace(a,color='dark',x=1894.,y=794.,style='hip')
   if a.key=='lantern':a=replace(a,x=2140.,y=799.,style='stack')
  if case in 'OPQRSTUVWXYZ':
   if a.key=='kiosk':a=replace(a,y=751.,r=19.)
   if a.key=='terrace':a=replace(a,x=228.,y=844.,w=103.)
   if a.key=='quay':a=replace(a,x=408.,y=870.,w=94.,r=25.)
   if a.key=='west turn':a=replace(a,x=550.,y=938.,r=22.,style='plain')
   if a.key=='tree00':a=replace(a,x=418.,y=768.)
   if a.key=='tree01':a=replace(a,x=436.,y=795.,w=15.)
   if a.key=='tree03':a=replace(a,x=1550.,y=873.,w=14.)
   if a.key=='tree04':a=replace(a,x=1691.,w=26.,y=745.)
   if a.key=='tree05':a=replace(a,x=1670.,y=772.)
   if a.key=='tree06':a=replace(a,x=2028.,y=741.)
   if a.key=='east inn':a=replace(a,x=1785.,y=828.,r=33.)
   if a.key=='hostel':a=replace(a,x=1891.,d=70.)
   if a.key=='east watch':a=replace(a,x=1489.,style='plain',w=76.,r=28.,y=931.)
   if a.key=='canal':a=replace(a,x=1609.,style='loft',w=99.,y=881.)
   if a.band==0:
    low=max(0.,1.-abs(a.x-900.)/540.)**1.7
    a=replace(a,y=a.y+43.*low)
  if case in 'RSTUVWXYZ':
   if a.key=='post':a=replace(a,x=336.,y=851.,w=56.)
   if a.key=='east inn':a=replace(a,color='tile',x=1795.,r=32.,w=84.)
   if a.key=='hostel':a=replace(a,x=1910.,y=806.,r=23.,w=96.,style='hip')
   if a.key=='baths':a=replace(a,y=742.,x=2097.,r=30.,style='hip')
   if a.key=='tree04':a=replace(a,y=779.,x=1708.,w=27.,r=88.)
   if a.key=='tree05':a=replace(a,y=801.,x=1684.,w=19.,r=75.)
   if a.key=='library':a=replace(a,y=764.,x=1873.,w=98.,r=24.)
   if a.key=='canal':a=replace(a,y=893.,w=103.,style='hip' if case!='S' else 'loft')
   if a.key=='tree02':a=replace(a,x=149.,y=733.,w=18.,r=86.)
   if a.key=='linen':a=replace(a,x=116.,w=66.,y=802.)
   if a.key=='hotel':a=replace(a,x=-13.,y=765.,w=102.)
   if a.key=='terrace':a=replace(a,w=102.,y=832.)
   if a.band==0 and 702.<a.x<1250.:
    a=replace(a,y=a.y-10.+16.*sin(a.x*.025))
  out.append(a)
 return out
@lru_cache(maxsize=16)
def scene(case,early):
 return tuple(Mesh(a,early).build()for a in sites(case))
