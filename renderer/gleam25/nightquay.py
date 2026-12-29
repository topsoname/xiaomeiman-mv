"""The harbour between the two choruses. The last cabin light as seen from two different shores."""
from paper import *
from relay import ray, pool, tint,wavelet
import starwell, harbor
from os import environ
LEVEL=int(environ.get("QUAY","2"))
HONEY=0xffffd280
MIST=0xff7894df
MOSS=0xff162d5a
LAPIS=0xff263e78
def weight():return (0.,.722,1.,1.218)[LEVEL]

def wall(v,l,t,r,b,colors,stops):
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeLinear([(0.,t),(.0,b)],colors,stops))
 v.c.drawRect(sk.Rect.MakeLTRB(l,t,r,b),p)

def moonlit(v,u,mx,h):
 # Only the sky outside the existing disc is exposed. Keep the two clean rings as orbits.
 t=starwell.START+u
 a=S(t,127.917,128.516)*weight()
 if a<.005:return
 ax,ay,r=starwell.moonplace(u)
 with v.at():
  v.disc(mx,ay,r-.31,True)
  wall(v,-330.,-122.,2150.,h+11.,[tint(0xff1c306b,.06*a),tint(0xff376ab9,.123*a),
     tint(0xff456db9,.528*a),tint(0xff83add9,.782*a)],[0.,.53,.845,1.])
  pool(v,mx,ay,r*3.57,r*3.57,0xff79b7ff,.18*a)
  pool(v,mx,ay,r*1.86,r*1.86,0xffffefa9,.205*a)
  pool(v,mx,ay,r*1.35,r*1.35,0xfffff9c9,.105*a)
  # A high, distant strata of clouds never intersects the lyric block.
  with v.at(mx+u*6.9,h,1.):
   for x,y,w in [(-35.,-92.,312.),(-146.,-73.,187.),(125.,-91.,93.),(-253.,-42.,244.)]:
    v.bar(x,y,w,0.,MIST,2.96,.212*a)
  with v.at(0.,h):
   v.curve([(-299.,-141.),(120.,-91.,75.,-126.,272.,-104.),
    (394.,-83.,442.,-62.,504.,-76.),(652.,-96.,725.,-31.,846.,-32.),
    (875.,-32.,935.,-16.,978.,-.13),(986.,24.),(-300.,24.),()],0xff36549a,a=.807*a)
   v.curve([(1050.,.0),(1209.,-19.,1250.,-89.,1367.,-83.),(1511.,-81.,1570.,-112.,1691.,-163.),
      (1740.,-181.,1827.,-142.,2210.,-251.),(2210.,38.),(1050.,32.),()],0xff3a5399,a=.801*a)

@lru_cache(None)
def rooftops():
 # Every roof is built on the same sea wall. Small gaps create two streets of reflected light.
 x=-45.;rng=rseed(2652);result=[]
 for i in range(20):
  w=rng.uniform(23.,41.);height=rng.uniform(14.,41.)
  height*=.45+.55*(1.-S(x,286.,612.))
  if i in (2,4,11):height*=1.28
  if i==7:height+=24
  result.append((x,w,height,rng.uniform(8.,15.)*(.7+.3*(1.-S(x,435.,597.))),rng.random()))
  x+=w-1.1+(13. if i in (4,5,7,13)else 0.)
 return result

def hamlet(v,u,h):
 a=S(u,.088,.527)*weight();drift=u*4.2
 if a<.004:return
 # A tiny village like the bright one behind the opening cat.
 with v.at(0.,h):
  for i,(x,w,y,g,f) in enumerate(rooftops()):
   x-=drift
   tone=[0xff1c3161,0xff12254c,0xff1e3672,0xff284886][i%4]
   if LEVEL==1 and i%4==0:continue
   roof=0xffbb6574 if i in (4,9,16) else 0xff234789 if i%2==0 else 0xff142e60
   v.poly([(x,.0),(x,-y),(x+w*.45,-y-g),(x+w,-y),(x+w,.0)],tone,0.,a,True)
   v.poly([(x+w*.45,-y-g),(x+w*.75,-y-g),(x+w*1.21,-y),(x+w*.834,-y)],roof,0.,a*.84,True)
   if i in (5,9,12):v.sq(x+w*.68,-y-g+2.,3.7,12.,0xff162754,.26,a)
   if y<12.:continue
   lit=(.43+.52*S(u,.131+f*.721,.422+f*.721))*(.957+.042*sin(3.7*u+i*4.629))
   for k in range(1+(y>30)):
    for j in range(2):
     if (j+k*i+i)%5==2:continue
     col=0xffffce83 if (2*i+j*k)%4==0 else C if i%3==0 else 0xffaecaf4
     px=x+w*(.26+.268*j);py=-y+7.1+k*10.
     v.sq(px,py,4.5,5.2,col,.51,a*lit*(1. if j==0 else .583))
     if j==k==0 and i%4==1:pool(v,px,py,18.,15.,HONEY,.266*lit*a)
  v.line(-150.,-2.21,687.,-2.21,0xff254996,4.9,a)

def ripples(v,u,h,mx):
 a=S(u,.087,.713)*weight()
 if a<=.003:return
 with v.at(0.,h):
  with v.at():
   v.clip(-398.,.0,2600.,501.)
   wall(v,-361.,.0,2190.,559.,[tint(0xff598de8,.371*a),tint(0xff345797,.173*a),tint(0xff0b1838,.694*a)],[.0,.267,1.])
   pool(v,mx,0.,317.,468.,0xff97bce1,.253*a)
   pool(v,mx,5.,101.,317.,0xffffeeaf,.111*a)
   for k in range(51):
    g=k*2.4114+u*(3.01+.79*cos(k*3.764))
    h1=(k+.45)/51.
    x=mx+(66.+104.*h1)*cos(14.782*k)+sin(g*.687)*17.
    y=4.+298.*h1**1.531+2.75*cos(.73*g)
    q=(.50+.496*cos(g))**1.74
    wavelet(v,x,y,11.+(11.+42.*h1)*q,3.8+3.91*q,C if k%4 else HONEY,q*.886*a)
   # Pin the reflection to each warm window on the quay, breaking it across successive swells.
   for i,(x,w,y,g,f) in enumerate(rooftops()):
    if i%3==2 or y<12.:continue
    for j in range(5 if i in (4,9,13) else 3):
     b=(9.16*i-j*4.93)+u*(4.17+f)
     z=6.+5.87*j+1.3*j*j+1.4*sin(b+j)
     film=cos(b+2.39*i)
     xx=x-u*4.2+w*.28+(1.8+j*1.494)*sin(.86*b)
     glow=(.66+.303*film)*(1.-j*.158)*a
     wavelet(v,xx,z,6.+j*2.6+3.*film,3.23+1.08*film,0xffffd18b if i in (4,9,13) else L,glow*.745)
   for i in range(9):
    x=156.+i*58.+cos(i*4.372+u*3.41)*11.
    y=158.+126.*sin(i*1.721)+cos(i*9.55+u*4.1)*4.3
    wavelet(v,x,y,55.-28.*cos(2.*u+i),4.86,0xff618dfe,.351*a)
   g=event(u,1.236,1.207)
   pool(v,1003.,76.,76.,18.,HONEY,.33*g)
   ray(v,1002.+12.*cos(4.3*u),76.+2.*sin(4.13*u),15.2*g,g,-6.)
 hamlet(v,u,h)

def cabin(v,u):
 # The 12 windows are on the two offset decks used by coastline.ferry.
 lamp=S(u,.194,.527)
 if lamp>.001:
  pool(v,25.,-121.,15.6,15.6,HONEY,.493*lamp)
  v.dot(25.,-121.,3.1,HONEY,lamp)
  q=event(u,.216,.735)
  ray(v,25.,-121.,13.7*q,q,-7.)
 for row,n,x,y,step in ((0,8,-61.,-44.,15.6),(1,4,-15.,-66.,14.)):
  for j in range(n):
   when=.249+.063*(n-j)-.02*row
   lit=S(u,when,when+.208)
   if lit<=.001:continue
   px=x+j*step
   pool(v,px,y,14.8,13.1,P,.294*lit)
   v.sq(px,y,7.7,7.9 if row==0 else 6.46,HONEY if (row+j)%3 else 0xfffff2ba,1.45,.967*lit)
   # Apply the same roll to the lamp's mirror, keep each dash horizontal.
   for k in range(3):
    u0=u*(4.8+.43*cos(j*2.518))+k*2.56+j*1.61
    xp=px+(.9+k*1.64)*cos(u0)
    yp=(-y*.674)+k*6.+1.41*sin(1.736*u0)
    wavelet(v,xp,yp,6.1+2.72*cos(u0+2.41),4.21,HONEY,lit*(.53+.25*cos(u0))*(1.-.28*k))
def liner(v,q,draw):
 u=q.u
 for j in range(6):
  w=92.-5.6*j;y=3.3+4.*j
  x=-3.+sin(u*3.23+j)*6.1
  wavelet(v,x,y, w,7.1 if j!=2 else 5.33, (0xff0d1b40,L,R,C,L,D)[j],(.64-.058*j)*weight())
 draw(v,q)
 with v.at(*q.ferry,1.08,-1.8*sin(3.65*u)):cabin(v,u)
 for i in range(3):
  a=(1.82*u+i*.328)%1.
  v.dot(76.+31.*a,2.-4.*a*(1.-a)*(10.+3.41*i),2.+.24*i,C,.583*sin(pi*a))

def visit(v,q,draw):
 # It is the same orbit (and its instantaneous projected coordinates) as the star in the glass.
 t=q.t
 if starwell.START+.2<=t<starwell.CATCH:
  x,y=starwell.incoming(t)
  glow=S(q.u,.181,.756)*(1.-S(t,starwell.CATCH-.095,starwell.CATCH))
  r=115.+56.*event(q.u,1.59,.68)
  pool(v,x,y,r,r,HONEY,.291*glow*weight())
  pool(v,x,y,.48*r,.48*r,0xffffe89c,.497*glow*weight())
 if starwell.CATCH<t<starwell.CATCH+.418:
  m=q.m
  pulse=event(t,starwell.CATCH,.418)**.678
  with v.at():
   v.clipshape(polygon(m.silhouette(starwell.INNER+5.)))
   pool(v,0.,m.h+4.,203.,84.,P,.458*weight()*pulse)
 return draw(v,q)
def install():
 if getattr(harbor,'_gleam',False) or not LEVEL:return
 harbor._gleam=True
 old=harbor.lastboat
 def boat(v,u,mx,h=610.):
  moonlit(v,u,mx,h)
  old(v,u,mx,h)
 harbor.lastboat=boat
 orig=harbor.lagoon
 def sea(v,u,y,x,*a,**kw):
  orig(v,u,y,x,*a,**kw)
  ripples(v,u,y,x)
 harbor.lagoon=sea
 ferry=harbor.ferry
 import lightskipper
 harbor.ferry=lambda v,q:(lightskipper.liner(v,q,ferry) if LEVEL!=1 else liner(v,q,ferry))
 visitor=starwell.visitor
 starwell.visitor=lambda v,q:visit(v,q,visitor)
