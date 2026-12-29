"""The two arms swing through the depth of the shot. The back of the hand
faces +Z in local space, the thumb is separately opposed. Distribute fingers
along the knuckle arc, with two grouped and one carried by the breeze.
"""
from footwork import *
from math import radians
def link(w,V,R,p,g,c=BONE,pen=2.):
 w.form(V,R,(1,0,2),profile(p,3),c,g,pen,count=24)
def fan(w,l,g):
 s=l.s;k=-s
 t=w.s.t
 # Roll the palm open on the way back, with a delay after the elbow.
 release=event(t,1.20+.03*k,.798+.14*k)
 curl=K(-.34,.214,.357,.561,.812,.751,1.187,.255,1.478,.209,1.89,.52,2.49,.486)(t-.042*s)
 bank=-3.
 twist=-k*(bank+9.2*curl-18.*release)+6.75*sin(t*3.56+s)-.34
 R=l.C@Rxyz(-3.+7*curl,twist,k*(2.4-4.3*curl))
 P=l.terminal
 def point(x,y,z=0):return P+R@vec(x*k,y,z)
 # Slightly hollow palm and a stepped row of knuckles.
 link(w,P,R,[(-15,9,8,1,1),(-5,16,12,0,0),(8,18.7,13,1,0),
     (19,22,14,1,0),(36,28.8,15,-k*1,0),(55,31.1,13,-k*.4,1),
     (64,27,12,k*2,1),(72,18,8,k*4,1),(74,0,0,k*7,1)],g,pen=3.)
 key=[(22.6,60.,2.8,8.11,33.,22.75,15.,9.3,4.2),
      (7.5,65.,4.5,8.43,36.,25.,16.,2.4,8.6),
      (-8.2,62.,4.,8.01,34.,23.,15.,-.83,12.3),
      (-22.7,54.5,1.,7.29,26.,19.,13.,-6.,11.)]
 for j,(x,y,z,width,a,b,c,slant,rake) in enumerate(key):
  slant+=(1.-curl)*[3.2,.62,.28,-2.8][j]
  rake+=curl*[4.,4.5,4.25,6.][j]
  slant+=(1.-.48*curl)*[.3,-1.27,.73,1.44][j]
  rake+=[-1.,1.,1.,.44][j]
  width*=[.94,.948,.946,.92][j]
  start=point(x,y,z)
  pitch=-rake*.87
  rot=R@Rxyz(0,0,-k*slant)@Rxyz(pitch)
  p1=start+rot@vec(0,a)
  r2=rot@Rxyz((-10.-1.88*j)*(.6+.84*curl),0,k*(5.-1.17*j))
  p2=p1+r2@vec(0,b)
  r3=r2@Rxyz(-2.-4.6*curl,0,k*1.7)
  # The outer contour has a short straight, one soft turn, a rounded tip.
  A=np.linspace(0,tau,17)
  rings=[]
  for origin,mat,h,r,zoff in [
   (start,rot,-9,.78,0),(start,rot,2,1.,0),(start,rot,a*.56,.971,0),
   (p1,r2,0,.92,0),(p1,r2,b*.65,.80,-.15),(p2,r3,0,.8,.1),
   (p2,r3,c*.63,.60,-.33),(p2,r3,c*.89,.31,-.66),(p2,r3,c,.01,-1.58)]:
   scale=r*width
   rings.append(origin+mat[:,1]*h+(mat[:,0]*np.sin(A)[:,None]+mat[:,2]*np.cos(A)[:,None])*scale+zoff*mat[:,2])
  w.fabric(cardinal(rings,4),BONE,g+j+1,1.8)
 # Thumb is on another plane and leaves the palm much earlier.
 cross=event(t,1.176+.029*k,.657)
 lift=7.3*cross
 T=R@Rxyz(-9.1-6.9*curl-lift,k*12,-k*(43.1+.96*curl-5.46*cross))
 root=point(14,20,-3)
 q=root+T@vec(0,35,0)
 M=T@Rxyz(-6.2-.345*lift,0,k*(16.+8.*curl+3.56*cross))
 joint=q+M@vec(0,23)
 D=M@Rxyz(-1.-3.*curl,0,k*7.5)
 link(w,root,T,[(-8,4,4),(3,10,11),(17,12.,12.2),(31,10.2,11.35),(39,8.41,9.1),(43,0,0)],g,pen=2.5)
 link(w,q,M,[(-7,6,7),(-1,9.87,10.),(8,9.43,9.33),(19,8.57,8.4),(25,8.,8),(28,.2,.2)],g+5,pen=2.2)
 link(w,joint,D,[(-7,6,6),(1,8.4,8.58),(9,7.9,7.82),(15,6.79,6.71),(19,4.84,4.8),(21,2.63,2.47),(22,.2,.2)],g+5,pen=2.2)
def arm(w,l,g):
 # Shoulder, elbow and wrist define one curving tapered stroke. The elbow
 # is soft on the inside and carries a small bony point on the outside.
 s=l.s
 P=[(0,46,44,1,4,0),(72,44,42,0,1,0),(142,37,34,1,0,0),
 (189,29.3,30.,.5,-1,.05),(211,28,31.5,-.8,-2,.48),
 (236,31,30,.7,-1,.95),(264,33.5,33,1.4,.3,1),
 (294,32.55,32,1.3,1,1),(369,21.3,20,.5,0,1),
 (401,17.4,14.4,0,0,1),(410,16.5,13.55,.1,.4,1),(420,12.8,9,.1,0,1)]
 a=np.linspace(0,tau,37)
 rings=[]
 for y,rad,rz,x,z,amount in P:
  R=l.A*(1-amount)+l.B*amount
  p=l.joint+R[:,1]*(y-212)
  rings.append(p+(rad*np.sin(a)+s*x)[:,None]*safeunit(R[:,0])+(rz*np.cos(a)+z)[:,None]*safeunit(R[:,2]))
 w.fabric(cardinal(rings,4),BONE,g,3.5)
def both(w):
 for j,l in enumerate(w.s.arms):
  g=20+10*j
  arm(w,l,g)
  fan(w,l,g)
