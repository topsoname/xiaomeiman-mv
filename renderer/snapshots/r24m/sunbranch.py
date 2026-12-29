"""Once the puppy is photographed, the wind lifts the leaf
out of the square. The two faces of a blade meet edge-on."""
from laurel import *
from dataclasses import replace
from graphics import cloud
from saltwind import leaf,spot,CLICK
from acting_curves import Curve as K
from moonbranch import cubic

START=62.716
INKED=replace(NIGHT,face=N,dark=0xff233d72,vein=0xfff7c370,light=0xff5879ac,cheek=0xffff7353,blush_gap=10.,vein_inset=10.2)
z,w0,a,h0=spot(CLICK)
Z=525.+496.j+(z-383.-481.j)*turn(-4.72)*(767./926.)
X=K(.0,Z.real,.272,917.,.559,1157.,.842,1264.,1.213,1334.,1.473,1401.,1.731,1471.)
Y=K(.0,Z.imag,.17,243.,.52,454.,.778,555.,1.046,573.,1.38,525.,1.71,482.)
ROLL=K(.0,a-4.72,.275,-12.,.507,7.4,.746,-3.,1.028,-12.,1.292,-22.,1.68,-18.6)
W=K(.0,w0*767./926.,.29,271.,.551,525.,.94,631.,1.293,648.,1.68,674.)
FOLD=K(.0,h0,.174,.619,.267,-.041,.409,-.71,.624,-1.045,.877,-.939,1.11,-.945,1.37,-1.087,1.707,-.953)
TWIG=K(-.17,5.,.35,-9.,.801,11.,1.26,-6.,1.628,-1.)

def close(v,u,drift=.0j,tilt=.0,size=1.,thin=1.,fade=.0,stem=1.):
 z=complex(X(u),Y(u))+drift;w=W(u)*size;theta=ROLL(u)+tilt;h=FOLD(u)*thin
 t=u+START
 if h>=.0:
  leaf(v,*xy(z),w,theta,max(.019,h),N,C)
  return
 wink=1.-S(t,63.008,63.224)
 k=S(t,63.716,63.94)
 openmouth=breath(t,63.742,63.988,64.499)
 mood=(-1.-.67j,max(wink,k),.035+.9*openmouth,-.189,.014*wink)
 scale=w/460.
 p=z-scale*turn(theta)*(221.+8.*S(h,-.331,.0)-17.j*S(h,.0,-.53))
 e=p-scale*turn(theta-4.*S(h,.0,-.776))*(99.+16.*S(h,-.372,.0))
 if stem<1.:e=lerp(p+turn(theta)*7.12*scale,e,stem)
 g=INKED
 if fade>.0:
  g=replace(g,eye=mix(g.eye,N,fade),vein=mix(g.vein,N,fade),
    cheek=mix(g.cheek,N,fade),tongue=mix(g.tongue,N,fade),
    dark=mix(g.dark,N,fade),light=mix(g.light,N,fade))
 bud(v,e,p,scale,theta,max(.008,-h),g,mood,.247*cos(7.34*u),.218*sin(u*6.34),14.*scale*stem*S(h,.0,-.423))
def twig(u,k):
 return cubic(2051.-54.j,1773.+66.j,1679.+213.j,1198.+127.j+1j*TWIG(u),k)
def corner(v,u):
 for i,(k,theta,size,sign,g)in enumerate(((.239,74.,206.,1.,INKED),(.324,131.,227.,1.,INKED),
       (.461,205.,185.,-1.,INKED),(.59,144.,120.,1.,CORAL),(.673,216.,177.,-1.,INKED),(.862,148.,167.,1.,INKED))):
  a=theta+sign*(2.31*sin(4.1*u+.81*i)+3.46*TWIG(u-.063*i)/12.)
  z=twig(u,k)
  end=z+turn(a+sign*7.)*(38. if size>180 else 24.)
  bud(v,z,end,size/460.,a,.657,g,None,.0,.48,-4.1*sign)
 tendon(v,twig(u,.0),1773.+66.j,1679.+213.j,twig(u,1.),
     53.,3.7,N)
def wake(v,u):
 path=shape((-23.,947.),(364.,874.,693.,1054.,985.,849.),
          (1148.,734.,974.,642.,931.,754.),(884.,873.,1318.,1016.,2008.,606.))
 for j in (1,0):
  h=u-.117*j
  with v.at(.0,18.*j,1.,-j*.26):
   v.trace(path,S(h,-.123,1.105),C,3.79-1.41*j,.84-.41*j,S(h,.317,1.827)*.884)
def flying(v,u,xout=.0):
 t=u+START
 q=S(u,.1,1.72)
 z=complex(944.+165.*cos(2.08*u+.35),86.+106.*q)
 leaf(v,*xy(z),159.-21.*q,-51.+33.*sin(u*2.53),.801-.38*sin(u*3.7),C,R)
 z=1992.+xout-341.*S(u,.144,1.471)+1j*(754.+175.*S(u,.037,1.395)+15.24*sin(6.*u))
 leaf(v,*xy(z),171.+32.*q,-52.+37.*sin(2.61*u-.5),.941-.37*cos(5.5*u),R,C)
 motes(v,u)
def motes(v,u):
 for i,(x,y,b,s)in enumerate(((862.,367.,.361,21.),(1125.,750.,.877,24.),(1542.,248.,1.213,24.),(1597.,283.,1.37,12.))):
  v.star(x+42.*(u-b),y-28.*(u-b),s*breath(u,b-.226,b,b+.336),C,1.,6.4*u)
def lyrics(v,u):
 for j,(x,y,n,col,ang)in enumerate(((333.,342.,195.,N,-5.),(561.,319.,195.,N,-7.),
       (337.,654.,248.,N,-5.),(673.,602.,319.,0xffd62d23,-8.))):
  v.sing('leaf',x,y,n,col,'m900',1.,j,j+1,r=ang,how='bloom',amplitude=.65,lead=.191)
 hit=S(u,1.055,1.242)
 if hit>0.:
  for j in range(3):
   q=turn(-71.+24.*j)
   z=766.+409.j+q*(43.+8.*hit)
   v.line(*xy(z),*xy(z+q*(48.+11.*(j==1))*hit),R,9.*hit)
def chorus(v):
 u=v.t-START
 v.all(P)
 cloud(v,-73.+u*21.,154.,496.)
 cloud(v,2008.-45.*u,683.,456.)
 corner(v,u)
 wake(v,u)
 flying(v,u)
 close(v,u)
 lyrics(v,u)
