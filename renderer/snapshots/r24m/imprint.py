"""An insert from directly above the prints, before the chorus.
Coordinates follow the centre card. Its little movement comes from her cat.
"""
from paper import *
from acting_curves import Curve as K
from prints import pawseal
from dataclasses import dataclass

MARK=-44.
ROOT=96.72
ARC=K(.03,-.203,.296,-.142,.436,.011,.587,.054,.69,.082,.822,-.055,.935,.031,
      1.014,.007,1.09,-.152,1.197,-.232,1.39,-.11)
CURL=K(.02,.51,.221,.84,.387,.78,.548,.06,.692,-.27,.763,-.17,.828,0.,1.009,0.,
       1.091,.416,1.182,.91,1.374,.61)
def contact(u):
 # At the strum, plant the paw. Stay for a few frames so the last
 # finger clears the four printed toes on the next strong piano note.
 return u-.0675*S(u,.887,1.064)
@dataclass
class Foot:
 u:float
 def __post_init__(self):
  u=contact(self.u)
  take=S(u,.075,.702)
  back=S(u,1.009,1.376)
  self.bear=f=S(u,.783,.873)*(1-S(u,.951,1.063))
  shift=event(u,.258,.466)
  self.x=408*(1-take)+76*shift+396*back-48*event(u,1.035,.317)
  self.y=MARK+1012*(1-take)-29*event(u,.468,.334)+1104*back
  self.angle=-12-11*(1-take)-13*back-4*shift+3.64*event(u,.565,.204)
  z=1+.08*(1-take)+.093*back+.033*event(u,.604,.205)
  self.sx=z*(1.+.073*f)
  self.sy=z*(1.-.041*f)
  self.curl=CURL(u)
  self.bend=ARC(u)
  self.elevation=1.-S(u,.69,.828)+S(u,.955,1.145)
 def contours(self):
  f=self.bear
  l=self.curl
  # The rounded leads follow the four individual toe beans in the
  # imprint. Keep the far two short and the two middle ones proud.
  t0=(-105.+5.*l,-111.+28.*l-4.*f)
  t1=(-8.+3.*l,-161.+37.*l-6.*f)
  t2=(94.-4.*l,-133.+34.*l-4.*f)
  # One line in from each side of the carpus. Tangents agree on both
  # sides of the turning point so the limb curves without a hinge.
  x=3.+9.*self.bend
  h=121.+4.*f
  m=self.bend*.31
  dx=self.bend*568.
  profile=[(dx-203.,1036.),
    (.45*dx-153.,682.,x-h+204.*m,412.,x-h,208.),
    (x-h-59.*m,149.,-128.,134.,-147.,95.),
    (-174.,38.,-181.+1.4*l,-13.+24*l,-170.+1.7*l,-56.+24.*l),
    (-161.+3.*l,-98.+28*l,-132.+4*l,-123.+26*l,*t0),
    (-95.+6*l,-158.+32.*l,-54.+5*l,-199.+39.*l,*t1),
    (33.+l,-206.+42.*l,83.-6.*l,-181.+36.*l,*t2),
    (132.-8.*l,-143.+32.*l,156.-6.*l,-115.+31.*l,169.-2*l,-73.+23.*l),
    (181.,-32.+24*l,174.,37.,151.,83.),
    (130.5,124.,x+h-59.*m,149.,x+h,208.),
    (x+h+204.*m,412.,183.+.45*dx,682.,dx+245.,1036.),()]
  return profile,(t0,t1,t2)
 def seam(self,v,root,k):
  x,y=root
  length=(36.,49.,39.)[k]+6.*self.bear-8*self.curl
  d=(-5.,-1.,5.)[k]
  v.curve([(x-5.,y-2.),(x+.4*d+4.,y+.34*length,x+d-5.,y+.78*length,x+d-.9,y+length),
          (x+d+.65,y+length+1.,x+d+1.,y+length-.5),
          (x+d+6.,y+.675*length,x+4.,y+.24*length,x+4.,y-1.),()],N)
 def draw(self,v,shadow=True):
  if self.y>905:return
  ink,seams=self.contours()
  if shadow:
   air=self.elevation
   with v.at(self.x+5.+19.*air,self.y+7.+22.*air,self.sx,self.angle,self.sy):
    v.curve(ink,N,0,.14-.047*air)
  with v.at(self.x,self.y,self.sx,self.angle,self.sy):
   v.curve(ink,C)
   v.curve(ink,N,11.65)
   for i,p in enumerate(seams):self.seam(v,p,i)
   v.curve([(-152.,82.),(-143.,94.,-130.,112.,-120.,118.),
            (-129.,117.,-148.,102.,-152.,89.),()],N)
   v.curve([(154.,76.),(151.,88.,139.,109.,126.,114.),
            (134.,103.,142.,85.,149.,77.),()],N)
def stamp(v,u):
 if u>.841:pawseal(v,0,MARK,180.*S(u,.841,.977),-12,R)
def echo(v,u):
 # Three short pen strokes answer the fingers. Clear the focus bracket.
 for k,(tilt,length) in enumerate(((-63.,52.),(-39.,78.),(-16.,50.))):
  age=u-1.137-.021*k
  if age<=0. or age>.275:continue
  h=S(age,0.,.098)
  d=S(age,.149,.275)
  with v.at(114,-146,1.,tilt):
   x1=54.+d*length
   x2=54.+length*h
   if x2>x1:v.line(x1,0,x2,0,N,11*(h-d))
 for j,(x,y,r,dt) in enumerate(((-226.,-201.,28.,1.109),(-208.,-256.,12.,1.16),
     (213.,124.,30.,1.21),(246.,83.,14.,1.247),(-211.,68.,16.,1.282))):
  g=event(u,dt,.311)*(1.-S(u,1.397,1.483))
  if g<.001:continue
  v.star(x,y+15.-34.*(u-dt),r*g,C,1.,-14.+(u-dt)*89.,1.27)
def angle(u):
 return 5.-11.*ease(u/1.634)
def layout(v,u,slip,show=True):
 from prints import sheet3d,corners
 from silver import perspective
 v.all(N)
 with v.at(959,536,.94,angle(u)):
  for i in (-1,1):
   x=i*689.;y=42.
   params=x,y,.91,i*11.,i*(-15.),0.
   sheet3d(v,1 if i<0 else 3,*params)
   ps,_,_=perspective(*params,v.t)
   v.poly(ps,N,0,.128+.036*event(u,.543,.71),True)
  with v.at(*slip):
   weight=sat((1.-slip[2])/.006)
   v.sq(11-3*weight,15-4*weight,830,914,D,3,.22)
   v.sq(0,0,830,914,C,3)
   v.sq(0,0,830,914,N,3,.93,3)
   v.sq(0,-43,746,746,L)
   corners(v,0,-43,602,602,N,66,6)
   v.latin('07',-328,396,37,N,'mono',.12)
   v.line(-242,395,255,395,N,3)
   v.flower(326,395,32,R,C,32*u)
   if show:stamp(v,u)
   echo(v,u)
   Foot(u).draw(v)
