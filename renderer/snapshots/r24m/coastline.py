"""Window seat. One view of the bay through all three panes.
Positive camera travel goes toward screen right. Distance is measured
from the window in metres; the horizon is independent of train speed.
"""
from graphics import *
from carriage import car,GRIPS
from wings import passage
from typing import NamedTuple
HORIZON=513.
FOCAL=1660.
EYE=14.5
MID=960.
def slide(m,z):return FOCAL*m/z
def level(z):return HORIZON+slide(EYE,z)
class View(NamedTuple):
 u:float
 m:float
 z:float
 drift:float
 bounce:float
 cant:float
 left:float
 right:float
 @property
 def disc(self):
  # The viewer has just looked up from the loop at the bend of the track.
  t=self.u
  return 1293+44*(1.-S(t,-.23,2.77)),329+18*S(t,.02,2.99),155.
 @property
 def pier(self):
  return 574-slide(self.m,226.),level(226.)
 @property
 def ferry(self):
  return 882+slide(18.66*self.u-self.m,139),level(139)+4.45*sin(4.2*self.u)
def ride(t):
 x,V,a,b,r,s=car(t)
 u=t+.05
 z=1.087-.087*ease(u/3.6)
 bounce=1.24*sin(13*t)+1.15*sin(19.1*t)+1.46*sin(6.11*t)
 cant=-.45*(1-S(u,.0,.76))+.067*sin(5.4*u)
 return View(t,x,z,4*sin(3.73*t)-23*(1-S(t,.0,1.5)),bounce,cant,a,b)
def clouds_along_bay(v,q):
 # Two banks, with a long tongue of cloud cutting the disc. The top
 # of the sun clears in time for the gull to glide across it.
 t=q.u
 shift=slide(q.m,1360)
 with v.at(-shift,0):
  cloud(v,100+18*t,342,292,C)
  cloud(v,733-21*t,287,232,C)
  cloud(v,929-24*t,304,81,C)
  x=1372+94*t
  cloud(v,x,402,359,C)
  v.box(x-194,440,521,10,C,5)
  v.box(x-254,441,42,7,C,4)
  cloud(v,2040-15*t,293,407,C)
def island(v,q):
 with v.at(-slide(q.m,3358.),0):
  v.curve([(-200,516),(-200,394),(-19,434,87,444,166,470),
     (289,425,312,415,338,424),(505,489),(616,508),(866,496),
     (922,464,957,464,972,469),(1095,516),(1095,548),(-200,548),()],J)
 with v.at(-slide(q.m,1970.),0):
  v.curve([(1429,531),(1465,510,1532,463,1641,456),
     (1775,404,1911,402,1967,434),(2210,385),(2200,545),(1429,545),()],J)
@lru_cache(None)
def wavefield():
 rng=rseed(2091)
 out=[]
 for i in range(168):
  f=rng.uniform(.03,1.)**1.68
  z=FOCAL*EYE/(f*508.)
  out.append((rng.uniform(0,2640),f,z,rng.uniform(.25,1),rng.uniform(.5,3.8),rng.uniform(0,tau),rng.randrange(9)))
 return out
def water(v,q):
 t=q.u;x0=q.disc[0]
 v.box(-120,HORIZON,2160,651,U)
 v.box(-120,HORIZON,2160,2,C,a=.72)
 # Individual swells follow physical distance. Light is a travelling wave.
 for x0w,f,z,w,s,phase,ton in wavefield():
  y=HORIZON+f*508.+(1.5+2*f)*cos(1.24*t+phase)
  x=(x0w-slide(q.m-t*s,z))%2640.-346
  if x<-125 or x>2045:continue
  k=.63+.37*sin(2.5*t+phase)
  w=(13+141*f)*w*k
  v.bar(x,y,w,0,D if ton<2 else C,1.42+3.9*f,.55+.36*k)
 # Reflected sunlight stays below the sun while surface features pass it.
 for j in range(32):
  d=(j+.3)/32
  p=(j*1327%37)/36.-.5
  y=HORIZON+9+d**1.47*358.+3.*sin(j*.37+t*1.2)
  x=x0+(145.+207.*d)*p+17.*cos(1.4*t+j*5.3)
  w=(29+155*d)*(.49+.41*cos(3.8*t+j*14.))
  v.bar(x,y,w,0,C,2.35+5.48*d,.83)
 # Place the sparkle on the rising edge of each word.
 for x,y,at,r in [(-63,573,.48,15),(16,608,.952,22),(66,550,1.164,12),
         (-36,698,1.76,19),(81,646,2.166,32),(-64,776,2.545,15),(-4,589,2.985,12)]:
  f=event(t,at-.46,.92)
  v.star(x0+x+9*sin(t*3.1+at),y,r*f,C,.97,0,.8)
def ferry(v,q):
 x,y=q.ferry
 t=q.u
 # Lay down a diminishing wake before placing the hull.
 for j in range(4):
  with v.at(x-69-j*25,y-j*3,1):
   length=151.-21*j+9*cos(t*1.8+j)
   v.curve([(8+j*27,-4),(-18,7,-72,3,-length,-1),(-82,1,-47,-4,2+j*27,-13),()],C,a=.67-.137*j)
 v.oval(x-9,y+7,172,5,N,.42)
 with v.at(x,y,1.08,-1.8*sin(3.65*t)):
  # Passenger ferry facing out past the headland.
  v.curve([(-96,-30),(55,-30),(98,-36),(86,-15,77,-7,63,0),
           (-66,0),(-78,-4,-89,-18,-96,-30),()],C)
  v.poly([(-91,-21),(90,-25),(85,-19),(-86,-15)],R)
  v.box(-72,-55,132,27,C,4)
  v.box(-45,-76,91,24,C,4)
  v.box(-51,-80,104,5,N,2)
  v.box(-55,-96,20,30,R,3)
  v.box(-55,-98,20,6,N,2)
  for j in range(8):v.sq(-61+15.6*j,-44,9.7,10.4,N,2)
  for j in range(4):v.sq(-15+14*j,-66,9.3,8.6,N,1)
  v.line(25,-80,25,-121,N,3.2)
  f=3.8*sin(9.6*t)
  v.curve([(25,-121),(15,-124,3,-112,-18,-118+f),
     (-12,-110+f),(-18,-103+f),(-4,-98+f,8,-110,25,-107),()],R)
def rock(v,q):
 x,y=q.pier;t=q.u
 v.oval(x+108,y+24,314,7,D,.4)
 v.oval(x+6,y+33,83,4,C,.91)
 coast(v,x,y,1.09,D,C,R)
 # A tiny breakwater. All the railings share the plane of the lantern.
 for j in range(5):v.line(x-33+16.3*j,y-174,x-33+16.3*j,y-186,N,2.7)
 v.line(x-33,y-186,x+33,y-186,N,2.3)
 v.sq(x-2.1,y-188,27,27,C,1)
 k=event(t,.136,.74)+event(t,2.248,.74)
 if k>0:v.star(x+1,y-189,24*k,C)
 for j in range(5):
  xx=x+38+j*29+9*sin(j+4.6*t)
  v.bar(xx,y+53+7*sin(j*5+t),34-3*j,0,C if j%2 else N,2.4,.5)
def moorings(v,q):
 # The same varnished timber as the posts under the three gulls. The light
 # on the water peaks midway between two of them. Support spacing is fixed
 # in the world, as is the arc length of each span of rope.
 step=543.
 x0=71.1-slide(q.m,32.66)
 top=771.
 ink=mix(N,U,.072)
 ink2=mix(ink,L,.232)
 a=top+18.*.855
 b=a+49.61
 first=floor((-152.-x0)/step)
 last=ceil((2088.-x0)/step)
 for j in range(first,last):
  x=x0+j*step
  v.curve([(x,a),(x+181.,b,x+362.,b,x+step,a)],ink,6.3)
  v.curve([(x,a-2.),(x+181.,b-2.,x+362.,b-2.,x+step,a-2.)],J,1.75,.445)
 for j in range(first,last):
  x=x0+j*step
  if x< -113 or x>2030:continue
  with v.at(x,top,.855):
   v.box(-26.,0.,52.,240.,ink)
   v.oval(0.,0.,52.,12.,ink)
   v.oval(0.,0.,44.,6.,ink2)
   v.line(-19.,28.,-19.,118.,J,2.,.625)
   v.line(10.,52.,10.,146.,L,1.8,.48)
   v.bar(0.,15.,53.,-4.,C,6.)
   v.bar(0.,24.,53.,-4.,R,5.5)
def expose(v,t,a,b,fn,q):
 if t<=a:return
 if t>=b:return fn(v,q)
 v.c.saveLayerAlpha(None,round(255.*S(t,a,b)))
 fn(v,q)
 v.end()
def pane(v,q,options=0,fold=0.):
 v.all(L)
 v.dot(*q.disc,R)
 clouds_along_bay(v,q)
 island(v,q)
 water(v,q)
 rock(v,q)
 t=q.u
 expose(v,t,-.121,.049,ferry,q)
 passage(v,t,911,337,1.04,N,163)
 if not options&1:
  with v.at(0,444.*fold):moorings(v,q)
def window_shape(q):
 windows=sk.Path()
 for j in [-1,0,1]:
  x=MID+j*1670
  windows.addRoundRect(xywh(x,472,1560,742),85,85)
 return windows
def varnish(v,q,fold=0.):
 # The glass reflection belongs to the pane, not the moving outside.
 for shift,y,w in ((184,555,65),(1475,537,37),(1546,555,99)):
  x=shift+q.drift*.25
  v.poly([(x+182,43),(x+w+182,43),(x+w-97,880),(x-97,880)],C,0,.133*(1.-S(fold,.28,.716)))
def grips(v,q):
 for i,(x,theta) in enumerate(((342.,q.left),(1578.,q.right))):
  with v.at(x,19,1,degrees(theta)):
   y=GRIPS[i][0]*584.
   v.box(-8,-17,16,y-30,N)
   v.sq(0,y-45,25,41,N,6)
   v.dot(0,y,46,N,1,13)
   v.dot(0,y-47,4,L)
def berth(v,q,options=0,fold=0):
 v.all(N)
 with v.at(960+q.drift,472+q.bounce,q.z):
  v.c.translate(-960,-472)
  with v.at():
   v.clipshape(window_shape(q))
   # A small late roll belongs to the world outside the carriage.
   with v.at(960,472,1./q.z,q.cant):
    v.c.translate(-960,-472)
    pane(v,q,options,fold)
   if not options&2:varnish(v,q,fold)
  for j in [-1,0,1]:
   x=MID+j*1670
   v.sq(x,472,1595,777,C,102,1,3)
  expose(v,q.u,.043,.23,grips,q)
 v.sing('view',960,966+490*fold,101,[C,C,C,C,C,F,F],'m700',1.304,how='rise',lead=.167,amplitude=.437)
def scenery(v,u,d,p):
 berth(v,ride(u))
def sun(q):
 x,y,r=q.disc
 a=radians(q.cant)
 dx=x-960;dy=y-472
 return 960+q.drift+dx*cos(a)-dy*sin(a),472+q.bounce+dx*sin(a)+dy*cos(a),r
def inside(v,q,x,y,r):
 X,Y,R0=sun(q)
 z=r/R0
 with v.at(x-X*z,y-Y*z,z):berth(v,q)
def reflection(v,glass,u):
 x,y,roll,z=glass
 amount=S(u,-.541,-.368)
 field=v.c.getTotalMatrix()
 with v.at(x,y,1.,roll):
  v.clip(-24.*z,-17.*z,48.*z,34.*z,4.*z)
  with v.at():
   v.c.setMatrix(field)
   if amount<1.:v.c.saveLayerAlpha(None,round(255.*amount))
   inside(v,ride(u),x,y,z*8.2)
   if amount<1.:v.end()
  # A moving slash of light briefly catches on the edge of the glass.
  at=lerp(-23.,23.,S(u,-.535,-.355))
  v.poly([(at-7.,-14.),(at,-14.),(at+7.,14.),(at+1.,14.)],C,0,.71*amount)
def drift(p,a,b):
 # Integrate an eased velocity over a forward move. Move at even speed
 # between the two shoulders. Position, speed and acceleration join.
 d=1.-.5*(a+b)
 if p<=.0:return .0
 if p>=1.:return 1.
 if p<a:
  u=p/a
  return a*u**3*(1.-.5*u)/d
 if p>1.-b:
  u=(1.-p)/b
  return 1.-b*u**3*(1.-.5*u)/d
 return (p-.5*a)/d
def catchup(p):
 # Once our eye has caught the train it takes very little movement for
 # the window to stay in view. Progress is in seconds on the outside track.
 t=p*.852
 dt=min(t,.111)
 d=dt-dt**3*(1.-.5*dt/.111)/(.111**2)
 return .938*d+.062*t
def open_pane(q,s,where):
 X,Y,r0=sun(q)
 x0,y0,a,z=where
 r=z*8.2/r0
 # Balance relative scale at the start and physical rail speed at the end.
 k=drift(s/.614,.426,.511)
 f=lerp(lerp(r,1.,k),r**(1.-drift(s/.614,.47,.53)),.274)
 x=lerp(x0,X,drift((s-.016)/.598,.45,.51))
 y=lerp(y0,Y,drift((s-.082)/.532,.443,.519))
 l=lerp(x0-24.*z,-11.,drift((s-.043)/.957,.293,.264))
 b=x+24.*z+drift((s-.012)/.895,.276,.501)*(1936.-X-24.*z)
 top=y-17.*z-drift((s-.016)/.847,.243,.496)*(Y+14.-17.*z)
 low=y+17.*z+drift((s-.021)/.975,.185,.542)*(1099.-Y-17.*z)
 corner=lerp(4.*z,242.,S(s,.0,.56))*(1.-.76*S(s,.57,1.))
 # Soften the switch from a small circle to a wide carriage window.
 corner*=1.+.278*event(s,.411,.589)
 for limit in ((b-l)*.5,(low-top)*.5):
  band=.37*limit
  corner=min(corner,limit)-.25*band*max(0.,1.-abs(corner-limit)/band)**2
 corner*=1.-.61*S(s,.874,1.)
 return x,y,f,a*(1.-S(s,0.,.305)),l,top,b,low,corner
def arrive_at_sea(v,u,s,start,span):
 from rail import express,glass,pose,route,WHEEL
 q=ride(u)
 fade=S(s,.14,.454)
 age=span-.345+catchup(s)
 if fade<1.:
  frame=express(v,age,span,reflected=False)
 else:
  line=route()
  frame=pose(line,line.travel(age,span),-12.5-WHEEL)
 v.all(C,fade)
 x,y,f,a,l,top,b,low,c=open_pane(q,s,glass(frame))
 field=v.c.getTotalMatrix()
 with v.at(x,y,1.,a):
  v.clip(l-x,top-y,b-l,low-top,c)
  v.c.setMatrix(field)
  inside(v,q,x,y,q.disc[2]*f)
