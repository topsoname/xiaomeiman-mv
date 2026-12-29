"""Three saltwater prints on the roll. Keep direction and eyelines fixed
under magnification all the way from the projector to the closing pages."""
from props import *
from voyage_whale import Whale

def scintilla(v,points,c=C):
 for x,y,r in points:
  v.star(x,y,r,c,1.,.0,1.27)
def current(v,level):
 v.box(-8.,level,736.,727.-level,U)
 v.box(-8.,level,736.,4.,J)
 # Waves arranged in receding bands. Save some silence near the rocks.
 for j in range(46):
  r=(.031+((j*29+2)%47)/47.)**1.53
  x=(245*j+101)%820-40
  y=level+11.+r*(703.-level)
  c=(C,J,L,N,C,J,C)[j%7]
  v.bar(x,y,(14.+j*31%77)*(.86+.39*r),.0,c,2.4+4.*r,.57 if c==N else .86)
def shore(v):
 v.poly([(-6,558),(36,534),(124,532),(154,550),(229,560),(269,573),(319,579),(-6,579)],N)
 v.box(9.,583.,221.,4.,J)
 v.box(139.,593.,171.,3.,C)
 # Light room. The pale facet on the tower keeps the shadow on its left.
 with v.at(128.,546.,1.38):
  v.poly([(-35.,-9.),(-23.,-151.),(24.,-151.),(34.,-9.)],C)
  v.poly([(-35.,-9.),(-23.,-151.),(-7.,-151.),(-11.,-9.)],N)
  v.poly([(-27.,-94.),(28.,-94.),(31.,-62.),(-30.,-62.)],R)
  v.box(5.,-36.,12.,25.,N)
  v.dot(11.,-36.,6.,N)
  for i in (-114.,-79.):v.sq(4.,i,9.,13.,N,1.)
  v.sq(0.,-170.,47.,45.,N)
  v.sq(4.,-170.,27.,27.,P)
  v.star(4.,-170.,11.,C)
  v.line(.0,-233.,.0,-211.,N,3.8);v.dot(.0,-234.,5.,R)
  v.poly([(-32.,-193.),(.0,-224.),(32.,-193.)],R)
  v.bar(.0,-193.,62.,.0,N,4.)
  v.sq(.0,-150.,82.,6.,N,1.)
  v.sq(.0,-165.,76.,2.6,N)
  for x in (-37.,37.):v.line(x,-166.,x,-151.,N,2.6)
 v.box(202.,519.,57.,40.,C)
 v.box(190.,554.,78.,14.,N)
 v.poly([(192.,520.),(230.,493.),(269.,520.)],R)
 v.sq(231.,539.,14.,16.,N,2.)
def lighthouse(v):
 v.all(L)
 cloud(v,37.,305.,462.,C)
 for x,y,r,age in ((204.,116.,87.,.28),(79.,75.,51.,.458),(273.,58.,32.,.192)):
  gull(v,x,y,r,age,N,-7.)
 with v.at(484.,208.,.668):
  v.dot(0.,0.,200.,R)
  for j in range(12):
   angle=j*30.+7.
   v.line(*pt(0.,0.,230.,angle),*pt(0.,0.,(285.,266.)[j%2],angle),R,13.)
  for d in [-1,1]:
   x=78.*d
   if d<0:
    v.oval(x,-14.,23.,42.,N)
    v.dot(x-3.,-20.,5.,C)
   else:v.curve([(49.,-6.),(69.,-38.,85.,-41.,108.,-10.)],N,10.)
   for i in range(3):
    p=d*108.+(i-1)*16.
    v.line(p+5.,19.,p-6.,34.,C,5.)
  v.curve([(-34.,24.),(-22.,69.,26.,69.,34.,24.)],N,10.)
 current(v,408.)
 shore(v)
 boat(v,486.,561.,1.023,C,N,R)
 v.bar(490.,571.,187.,0.,C,3.)
 v.bar(460.,581.,103.,0.,J,5.)
 for x,y,a in ((555.,611.,94.),(450.,623.,151.),(507.,648.,125.),(379.,683.,145.)):
  v.bar(x,y,a,0.,C,5.2,.81)
 scintilla(v,[(309.,469.,13.),(621.,503.,8.),(578.,609.,18.),(154.,646.,11.)])
def tram(v):
 # She took the picture from the far side of the inlet. The train's
 # flower belongs to the carriage, not to a passenger in the fourth print.
 from trolley import WIRE
 v.all(L)
 v.dot(383.,268.,238.,C)
 cloud(v,7.,136.,228.,C)
 cloud(v,745.,74.,246.,C)
 for x,y,z,t in ((378.,153.,108.,.325),(278.,116.,61.,.45),(478.,102.,43.,.231)):
  gull(v,x,y,z,t,N,-6.)
 ty=460.
 scale=1.067
 p=ty+35.*scale
 y=ty+WIRE*scale
 v.line(-6.,y,726.,y,N,3.)
 h=342.
 v.box(-7.,h,744.,741.-h,U)
 v.curve([(-10.,h+3.),(3.,h-19.,58.,h-41.,113.,h+3.),()],J)
 v.curve([(571.,h+3.),(672.,h-29.,699.,h-55.,747.,h-27.),(740.,h+3.),()],J)
 for x,w,y,k in [(367.,163.,464.,J),(311.,89.,481.,C),(410.,42.,481.,J),(1.,25.,424.,C),(701.,41.,435.,J),(727.,37.,412.,L)]:
  v.bar(x,y,w,.0,k,3.)
 for x,y,w,col in [(254,557,89,J),(371,561,66,C),(452,562,51,J),(463,604,58,L),(213,587,67,C),
   (6,610,84,J),(327,604,181,J),(398,621,38,C),(515,644,80,C),(685,653,74,J),
   (276,673,142,C),(191,697,57,J),(418,697,128,L),(622,706,134,J)]:
  v.bar(x,y,w,.0,col,3.9)
 v.box(-1.,p,726.,20.,N)
 v.box(-1.,p+34.,726.,8.,N)
 for x in [97.,612.]:
  v.box(x-21.,p+42.,42.,237.,N)
  v.box(x-40.,p+42.,80.,17.,N)
  for d in [-1,1]:v.line(x,p+102.,x+d*85.,p+41.,N,11.)
  v.box(x-35.,p+157.,70.,96.,N)
  v.line(x-6.,p+117.,x-6.,p+144.,J,3.)
  v.bar(x,p+171.,68.,.0,C,5.)
 train(v,360.,ty,scale)
 scintilla(v,[(289.,633.,15.),(453.,664.,9.),(508.,580.,12.)])
class Little(Whale):
 def eye(self):
  v=self.v
  x,y=self.skin(-251.,.19)
  with v.at(x,y,1.,-15.):
   v.oval(0.,.0,16.5,19.,N)
   v.dot(-1.8,-3.1,3.,C)
   for j in range(3):v.line(9.+j*6.,12.,12.+j*6.,6.,R,2.65)
  x,y=self.skin(-68.,-.614)
  v.star(x,y,10.,N,1.,-15.)
def swimmer(v):
 v.all(U)
 v.dot(363.,375.,277.,J)
 cloud(v,5.,175.,333.,C)
 cloud(v,729.,663.,348.,L)
 wh=Little(v,336.,350.,.512,1.43,-22.,6.,-13.,1750.,strength=.661)
 wh.stroke=3.
 wh.draw()
 for x,y,r in ((597.,367.,14.),(691.,285.,9.),(658.,168.,18.),(177.,265.,16.),(214.,208.,8.)):
  v.dot(x,y,r,C,.92,3.6)
 scintilla(v,[(373.,190.,17.),(532.,483.,12.),(236.,556.,9.)])
 v.curve([(-12.,656.),(208.,562.,371.,782.,741.,601.),(735.,758.),(-14.,757.),()],C)
def waterprint(v,j):
 with v.at(-360.,-360.):
  v.clip(0.,0.,720.,720.)
  {1:lighthouse,3:tram,4:swimmer}[j](v)
