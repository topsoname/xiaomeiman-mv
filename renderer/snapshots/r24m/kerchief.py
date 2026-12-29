"""The two tips of red fabric and the dark end of a white tail."""
from kitlook import *
from pounce import *
from catline import trio,pair

FLEX=K(-.59,0.,-.14,9.,.18,-5.,.38,-14.,.571,-34.,.721,12.,.896,23.,
       1.091,-7.,1.464,16.,1.729,2.,2.11,-11.,2.417,-27.,2.621,-4.,
       2.76,27.,3.021,-6.,3.245,9.)
HOOK=K(-.613,-6.,-.146,-27.,.1,31.,.353,5.,.574,-2.,.73,8.,1.,-20.,1.286,4.,
       1.63,-12.,1.861,9.,2.149,17.,2.447,-24.,2.638,6.,2.875,-7.,3.39,-1.)
def angles(u,s):
 # Both direction changes are delayed towards the tip. The curl has
 # its own pulse. Each successive bone turns about its parent.
 t=u-s*.158
 theta=FLEX(t)+18.*S(t,2.873,3.039)
 p=S(t,.601,.995)*S(t,2.57,2.03)
 a=lerp(-16.,-41.,p)+theta
 b=lerp(-47.,8.,p)+theta*.83
 c=lerp(-106.,-117.,p)+theta*.5
 d=lerp(-144.,-160.,p)+HOOK(t)+theta*.37
 d+=26.*event(t,.409,.378)+21.*event(t,.786,.358)
 d+=26.*event(t,1.459,.422)+33.*event(t,2.638,.526)
 r=1.-s
 return a*r**3+3.*b*s*r**2+3.*c*s*s*r+d*s**3+7.*sin(8.11*t+s*6.52)
def plume(q,n=28):
 root=q.hip+q.s*complex(15.,-9.)*turn(.44*q.roll)
 d=151.*q.s/n
 spine=[root]
 for j in range(n):
  spine.append(spine[-1]+d*turn(angles(q.t,(j+.5)/n)))
 return spine
def tangent(centers):
 return [unit(centers[min(j+1,len(centers)-1)]-centers[max(0,j-1)]) for j in range(len(centers))]
def quad(points):
 # Midpoints are on the contour. Avoid flat segments on the outside.
 return [point(points[0])]+[pair(p,(p+q)*.5) for p,q in zip(points,points[1:])]+[point(points[-1])]
def tail(v,q):
 p=plume(q)
 n=len(p)-1
 d=tangent(p)
 r=[q.s*(8.95+3.87*S(j/n,.02,.83)+.35*sin(pi*j/n)) for j in range(n+1)]
 a=[x+1j*w*u for x,u,w in zip(p,d,r)]
 b=[x-1j*w*u for x,u,w in zip(p,d,r)]
 coeff=4./3.*(sqrt(2.)-1.)
 m=d[-1]*r[-1]; tip=p[-1]+m
 cap=[trio(a[-1]+m*coeff,tip+1j*m*coeff,tip),trio(tip-1j*m*coeff,b[-1]+m*coeff,b[-1])]
 path=shape(*quad(a),*cap,*quad(b[::-1]),())
 v.path(path,FUR)
 with v.at():
  v.clipshape(path)
  j=21
  e=d[j]*r[j]
  c=p[j]
  v.curve([point(c+2.2j*e),trio(c+.88j*e-e*2.,c-.69j*e+e*1.8,c-2.2j*e),
     point(c-3.j*e+6.*e),point(c+3.j*e+6.*e),()],INK)
 v.path(path,INK,2.21*q.s)

def tie(q):
 a=.71*(phase(q.shoulder-q.head)-58.)-6.5
 return q.head+(48.+26.j)*turn(a)*q.s,a

FLOW=K(-.7,-21.,-.138,-31.,.1,-12.,.354,-25.,.557,-27.,
       .746,14.,1.126,-3.,1.526,-16.,1.904,-19.,2.129,-27.,2.364,-31.,
       2.566,-33.,2.768,-22.,2.948,-24.,3.133,-34.)
def stream(q,j):
 n=24
 span=q.s*(76.-11.*j)/n
 c=[tie(q)[0]]
 w=[7.12*q.s]
 for i in range(n):
  s=(i+.5)/n
  t=q.t-.216*s-.035*j
  a=FLOW(t)+(-15.9 if j==0 else 9.8)
  a+=22.7*sin(6.571*s-6.021*q.t+j*.807) + 11.*sin(5.81*q.t-3.913*s-1.43)
  a+=(8.-28.*(1.-s))*cos(4.54*q.t+2.01*s+j)
  c.append(c[-1]+turn(a)*span)
  r=(i+1.)/n
  w.append(q.s*(5.+5.5*sin(1.41*pi*r-.51)**2)*(1.-S(r,.54,1.114))*(1.-r**15))
 return c,w
def silk(v,q):
 for j in (1,0):
  p,w=stream(q,j)
  d=tangent(p)
  a=[x+1j*u*r for x,u,r in zip(p,d,w)]
  b=[x-1j*u*r for x,u,r in zip(p,d,w)]
  tip=d[-1]*q.s
  path=shape(*quad(a),*quad(b[::-1]),())
  v.path(path,ACC)
  v.path(path,INK,1.66*q.s)
def collar(v,q):
 root,a=tie(q)
 with v.at(*point(q.head),q.s,a):
  ink(v,[(-42.,19.),(-8.,39.,24.,30.,56.,11.),
        (58.,23.,55.,37.,48.,40.),(24.,57.,-30.,59.,-42.,32.),
        (-46.,25.,-44.,22.,-42.,19.),()],ACC,2.)
  ink(v,[(40.,17.),(45.,10.,49.,10.,56.,13.),(65.,14.,68.,29.,63.,34.),
     (60.,41.,51.,40.,44.,39.),(38.,36.,36.,24.,40.,17.),()],ACC,1.87)
  hair(v,42.+21.j,51.+25.j,54.+33.j,1.3)
