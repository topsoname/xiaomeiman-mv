"""A low chuff in the bay, three cabin windows in succession and a
kitten's brief answering glance. The paws stay on their filmed marks.
"""
from paper import *
import windward as quay,throughtrain as inlet,gait,shutter,lightskipper as boat
from relay import ray,pool
from softstop26 import e
from dataclasses import replace
sill=quay.sill
draw=boat.draw
def reply(v,k,d):
 t=v.t
 g=e(t,5.667,5.835,6.103)
 p=13.17*g+2.62*e(t,6.026,6.17,6.344)
 a=S(t,5.745,6.004)*(1.-S(t,6.588,7.153))
 # The farther ear stays with the hull of the head. The nearer one
 # turns first, showing a sliver of the inside to the morning light.
 v.curve([(-47,-3),(-56,-31,-54-p*.36,-63+p,-50-p*.54,-68+p),(-44-p*.52,-70+p,-13,-48,-6,-37),
     (11,-36,31,-61,39,-63),(46,-61,47,-30,47,-14),
     (56,-5,55,1,61,9),(60,21,49,24,42,30),
     (25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],N)
 v.oval(0,-2,109,86,N)
 v.curve([(-46.-p*.44,-57.+p),(-42.-p*.37,-57.+p,-27.,-43.,-21.,-41.),(-31.,-37.,-39.,-31.,-43.,-26.),
       (-46.,-35.,-47.-p*.44,-52.+p,-46.-p*.44,-57.+p)],0xff6776a0,0.,(.319+.339*g)*d)
 v.curve([(19.,-41.),(25.,-47.,36.,-54.,37.1,-54.),(40.,-53.,41.,-39.,40.,-31.),
       (33.,-36.,25.,-39.,19.,-41.),()],0xffbcb9b2,0.,.418*d)
 # Eye and lid share the same axis, even at the bottom of the blink.
 x=27.+.49*d;y=-.64*a
 lid=S(k,.041,.36)
 xx=x+1.64+.961*a
 yy=y-.44-.942*a
 if k>.001:
  v.oval(x,y,12.5+3.97*d,(15.+2.86*d)*k,C,lid)
  with v.at(xx,yy,1.,0.,k):
   v.oval(.0,.0,5.2+3.73*d,5.2+5.39*d,N,lid)
   v.dot(-1.49,-2.48,1.746,C,lid*d)
   v.dot(1.14,2.44,1.3,0xff9ccfff,lid*d)
   q=e(t,5.913,6.062,6.352)
   if q>.001:
    pool(v,-1.68,-1.39,7.,6.4,P,.469*q)
    v.star(-1.17,-1.89,4.22*q,0xfffff3b4,q,-8.)
 if lid<1.:
  v.curve([(19.5,1.16),(23.7,-2.84,30.,-3.36,34.,.665)],C,3.12,1.-lid)
 v.oval(58.,7.,11.+.43*d,9.,R)
 v.dot(57.6,5.4,1.29,C,d*.654)
 v.curve([(37.,15.5),(45.,12.2,57.,12.,68.,13.),(61.,12.,45.,15.,37.,15.5)],N,1.91)
 v.curve([(37.,19.1),(47.,18.,60.,20.,65.,23.4),(52.,20.,44.,20.,37.,19.1)],N,1.83)
 for i in (0,1):v.line(14.+i*4.2,10.,12.5+i*4.2,13.8,0xffff9268,1.67,d*(.218+.643*a))
def loose(v,r,t,d):
 # Use the same tie's three attachment points. The sun hits the
 # upper fold and the outer half of the knot.
 with v.at(*r.origin,r.zoom,r.theta):
  with v.at(*r.head,1.,r.turn):
   a=-36.;b=37.
   def gust(w):return (8+3*r.gait)*sin(t*tau*1.51-w*2.4)+5*sin(v.t*5.1-w*3.51)
   p=gust(.48);q=gust(1)
   v.curve([(a-6.,b-5.),(a-33.,b-14.+p,a-58.,b-33.+q,a-98.,b-17.+q),
       (a-49.,b-29.+q,a-35.,b-7.+p,a-6.,b-5.)],0xffffca82,0.,d*.695)
   v.curve([(a-5.,b+3.),(a-30.,b+9.+p,a-46.,b+18.+q,a-62.,b+12.+q),
        (a-51.,b+19.+q,a-39.,b+13.+q,a-5.,b+3.)],0xffb52a28,0.,d*.76)
   v.curve([(-30.,40.5),(-12.,45.4,11.,45.,26.6,38.3),(12.,48.7,-12.,49.,-30.,44.)],0xffbe352d,0.,d*.716)
   v.arc(a,b,8.16,28.,139.,0xffbc3028,2.27,.913*d)
   v.arc(a,b,8.3,202.,91.,0xffffc880,2.12,.851*d)
def walk(v,x,y,z,phase,c=N,hot=R,outline=False,*,stride=232,look=0):
 t=v.t;d=S(t,5.013,5.367)
 watch=e(t,5.764,6.241,7.468)
 r=gait.pose(x,y,z,phase,stride,look=.526*look+.971*watch)
 # Two degrees of neck movement near the boat, then ease into the
 # sky. The tail and both knee joints retain their original paths.
 r=replace(r,turn=r.turn-2.94*watch,head=(r.head[0]+2.11*watch,r.head[1]-.66*watch))
 shut=e(t,5.401,5.48,5.593)
 gaze=1.-shut
 gait.draw(v,r,phase,c,hot,gaze,face=lambda v,op:reply(v,op,d))
 loose(v,r,phase,d)
 return r
def wall(v,u):
 t=v.t
 d=S(t,5.01,5.439)
 if d>.001:
  v.box(-1.,913.,1922.,10.,0xff7697bf,0.,.44*d)
  v.line(-3.,917.,1923.,917.,C,2.02,d)
  v.line(-3.,921.,1923.,921.,N,2.61,d*.652)
 sill(v,u)
 if d>.001:
  # Travertine capping has a light edge, interrupted by real joints.
  x,y,r=quay.loc(v.t)
  v.line(-1.,954.7,1921.,954.7,J,2.61,.54*d)
  for i in range(14):
   b=(i*174.-162.*u)%2436.-230.
   k=e(b,x-270.,x+22.,x+300.)
   h=58.+64.*k
   if -176.<b<1940.:
    v.line(b+10.,959.4,b+10.+h,959.4,0xff86ace0,2.26,d*(.21+.31*k))
    v.line(b+7.,953.,b+161.,953.,P,3.5,d*k*.521)
def cabin(v,u,day=False):
 draw(v,u,day)
 if not(day and 5.388<v.t<6.642):return
 theta=2.48*cos(4.72*u+.163)-.814*sin(1.782*u)
 yaw=21.-17.4*S(u,.0,3.4)
 structure=boat.Board(191.38+.45*u,yaw,7.21+.775*cos(3.1*u))
 with v.at(0.,1.26,1.,theta):
  for j in range(4):
   m=u
   x,y=structure.pt(-16.2+15.5*j,-66.,14.)
   q=v.t-.058*j
   lit=e(q,5.496,5.762,5.968)
   v.sq(x,y,7.4,8.,0xffffdc95,1.,lit*.933)
   pool(v,x,y,29.,23.,P,.306*lit)
   if 0<j<3:
    f=e(q,5.673,5.846,6.066)
    if f>.0:ray(v,x,y,(17.8 if j==1 else 8.27)*f,f,-5.)
  q=e(v.t,5.815,6.056,6.353)
  if q>.0:
   for i in range(4):
    j=sin(4.16*v.t+i*2.173)
    v.oval(-14.+13.*j,30.+6.*i,17.+10.*j,2.89,0xffffd689,q*(.54-.076*i))
def street(v,x,y,*args,**kw):
 if v.t<5.:return inlet.backlit(gait.walk,v,x,y,*args,**kw)
 return inlet.backlit(walk,v,x,y,*args,**kw)
def install():
 inlet.install()
 if getattr(quay,'_breakwater',False):return
 quay._breakwater=True
 quay.sill=wall;quay.walkingcat=street
 boat.draw=cabin
