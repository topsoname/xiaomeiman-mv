"""Follow the left flower from the previous two prints to the last one.
Coordinates in the 1920 line field. All timing here is in native 60 Hz
frames; Blender and the cel camera share the same guide."""
from math import sin,cos,pi,radians
from dataclasses import dataclass,replace
import numpy as np
@dataclass(frozen=True)
class Route:
 start:float=11813.9
 stop:float=11849.4
 lead:float=.0
 wind:float=-23.
 side:float=7.
 depth:float=29.
 flap:float=13.
 spin:float=72.
 fly:float=2.
 gloss:float=.068
 draw:float=.0
 site:float=.0
 stamp:float=.0
 delay:float=.0
 def with_(s,**kw):return replace(s,**kw)
r=Route()
cases=[
 r,r.with_(stop=11854.8,lead=.095,wind=-31.,side=17.,depth=43.,spin=144.,flap=20.),
 r.with_(start=11812.75,stop=11846.1,lead=.071,wind=-18.,side=9.,depth=13.,flap=9.,spin=0.),
 r.with_(start=11816.1,stop=11856.8,lead=.124,wind=-39.,side=21.,depth=39.,flap=24.,spin=-72.,gloss=.096),
 r.with_(start=11814.4,stop=11854.1,lead=.092,wind=17.,side=-11.,depth=38.,flap=11.,spin=72.,fly=4.),
 r.with_(start=11816.6,stop=11858.8,lead=.089,wind=-44.,side=19.,depth=19.,flap=14.,spin=72.,fly=.85,draw=.59),
 r.with_(start=11812.9,stop=11850.4,lead=.12,wind=-32.,side=17.,depth=32.,flap=12.,spin=72.,fly=1.,draw=.988),
 r.with_(start=11813.7,stop=11853.4,lead=.121,wind=-24.,side=20.,depth=26.,flap=14.,spin=72.,fly=2.3,draw=.823),
 r.with_(start=11810.5,stop=11846.8,lead=.058,wind=-16.,side=9.8,depth=21.,flap=16.,spin=72.,fly=.5,draw=.5),
 r.with_(start=11811.75,stop=11849.95,lead=.113,wind=-38.,side=12.,depth=44.,flap=18.,spin=144.,fly=1.,gloss=.109,draw=.3)]
cases+=[
 r.with_(site=11840.,stamp=.0736,start=11813.6,stop=11849.8,wind=-20.5,side=10.,draw=1.),
 r.with_(site=11839.75,stamp=.0697,start=11813.4,stop=11853.7,wind=-34.,side=12.,depth=32.,flap=17.,spin=72.,draw=1.),
 r.with_(site=11841.2,stamp=.0729,start=11812.7,stop=11851.5,wind=-26.,side=16.,depth=38.,flap=17.,spin=144.,draw=1.),
 r.with_(site=11838.5,stamp=.0731,start=11812.3,stop=11848.,wind=-14.,side=7.,depth=21.,flap=10.,spin=0.,draw=1.),
 r.with_(site=11839.1,stamp=.071,start=11811.8,stop=11850.4,wind=-22.,side=10.5,depth=41.,flap=24.,spin=72.,draw=1.),
 r.with_(site=11841.,stamp=.0713,start=11814.3,stop=11853.3,wind=-33.,side=-6.,depth=38.,flap=12.,spin=-72.,draw=.78),
]
cases+=[
 r.with_(site=11840.5,stamp=.0744,start=11810.6,stop=11849.85,wind=-19.,side=6.,depth=25.,flap=14.,spin=72.,draw=1.,delay=.034,fly=3.2),
 r.with_(site=11841.2,stamp=.0737,start=11811.95,stop=11852.4,wind=-27.,side=8.,depth=33.,flap=15.,spin=72.,draw=1.,delay=.132,fly=2.6),
 r.with_(site=11841.2,stamp=.0744,start=11809.4,stop=11849.875,wind=-22.,side=6.5,depth=20.,flap=12.,spin=72.,draw=1.,delay=.159,fly=2.5),
 r.with_(site=11841.2,stamp=.0745,start=11809.4,stop=11852.8,wind=-27.,side=5.,depth=23.,flap=15.,spin=-72.,draw=1.,delay=.149,fly=2.3)]
def sat(x):return min(1.,max(0.,x))
def sc(x):
 x=sat(x)
 return x*x*(3.-2.*x)
def stm(x):
 x=sat(x)
 return x*x*x*(10.-15.*x+6.*x*x)
def mm(a,b,f):return a+(b-a)*f
def stamp(layout):
 x,y,s,r=layout
 a=radians(r)
 dx=.809*s;dy=1.034*s
 return x+dx*cos(a)-dy*sin(a),y+dx*sin(a)+dy*cos(a),r-11.
def params(f,k,layout):
 # The printed emblem exactly inherits the position, velocity, scale
 # and angular velocity of the letter at one end, of the paper at the
 # other. During the handoff the coating lifts in a shallow roll.
 x,y,target=stamp(layout)
 u=sat((f-k.start)/(k.stop-k.start))
 z=sc(u);lift=sin(pi*u)**2
 a=mm(z,stm(u),.274)
 b=mm(sc(u/(1.-k.lead)),stm(u/(1.-k.lead)),.215)
 dx=mm(206.,x,a)+lift*k.wind
 dy=mm(681.,y,b)+lift*k.side
 thick=sin(pi*sc(u))**1.5
 radius=mm(25.,15.,stm(u))+k.fly*lift
 if k.site:
  bx,by,s,ang=layout
  line=by+(1.034*s+(dx-bx)*sin(radians(ang)))/cos(radians(ang))
  m=sat((f-k.start)/(k.site-k.start))
  dy=mm(681.,line,mm(sc(m),stm(m),.271))+k.side*sin(pi*m)**2
  rad=min(k.stamp*s,15.)
  if 13.75<k.stamp*s<16.25:rad=15.-((16.25-k.stamp*s)**2/5.)
  radius=mm(25.,rad,stm((m-k.delay)/(1.-k.delay)))+k.fly*sin(pi*m)**2
 spin=mm(31.*(f/60.-191.)+146.6,360.+target+k.spin,stm(u))
 yaw=k.depth*lift*sin(1.54*pi*u-.944)
 tilt=k.depth*lift*cos(1.28*pi*u+.284)
 h=68.*lift
 return dx,dy,h,radius,spin,yaw,tilt,thick*k.flap,thick
def rx(a):
 a=radians(a)
 return np.array([(1.,0.,0.),(0.,cos(a),-sin(a)),(0.,sin(a),cos(a))])
def ry(a):
 a=radians(a)
 return np.array([(cos(a),0.,sin(a)),(0.,1.,0.),(-sin(a),0.,cos(a))])
def rz(a):
 a=radians(a)
 return np.array([(cos(a),-sin(a),0.),(sin(a),cos(a),0.),(0.,0.,1.)])
def folds(p):
 x,y,h,r,spin,yaw,pitch,fold,open=p
 base=ry(yaw)@rx(pitch)@rz(spin)
 bulb=np.array([x,y,h])
 for j in range(5):
  alpha=j*72.
  m=base@rz(alpha)@rx(fold*(1.+.571*cos(radians(alpha+spin))))
  centre=bulb+r*m@np.array([.0,-.48,.0])
  yield centre,m,np.array([.3475,.53,.041])*r
 yield bulb+base@np.array([0.,0.,r*(.003+.067*open)]),base,np.array([.224,.224,.073])*r
def matrix(p):
 return np.array([np.column_stack((m*np.asarray(w)[None,:],b)) for b,m,w in folds(p)])
def axes(mat):
 # An ellipsoid under an orthographic lens has an elliptical rim.
 b=mat[:,:2,:3];v=b@b.transpose(0,2,1)
 w,q=np.linalg.eigh(v)
 d=2.*np.sqrt(w)
 a=np.degrees(np.arctan2(q[:,1,0],q[:,0,0]))
 return np.column_stack((mat[:,0:2,3],d,a))
