"""At the projector, six views of the bay turn into a ring of prints."""
from paper import *
from silver import perspective
from indicate import keys,turn,xy
from music import FILM_GATE

def track(u,w=.253):
 # Cosine shoulders, even spacing halfway down the track.
 q=sat(u)
 if q>.5:return 1.-track(1.-q,w)
 return (q-.5*w if q>=w else .5*(q-w*sin(pi*q/w)/pi))/(1.-w)

def step(t,mode=2):
 if mode==0:return sum(S(t,x-.19,x+.063) for x in FILM_GATE)
 if mode==1:return sum(S(t,x-.38,x+.103) for x in FILM_GATE)
 span=((87.988,88.575,1.),(88.786,89.361,1.),(89.591,90.139,1.),(90.308,90.818,1.089),(90.94,91.391,.911))
 return sum(h*track(res(t,x,y)) for x,y,h in span)

def film(t,m=2):
 a=step(t,m)
 size=lerp(457./360.,.763,S(t,87.567,88.217))-.059*S(t,88.667,89.623)-.116*S(t,90.09,91.204)
 roll=-4.25*S(t,87.763,88.69)+8.44*S(t,89.426,91.235)-4.19*S(t,91.263,92.13)
 y=540.+13.3*S(t,87.81,88.557)-22.1*S(t,89.34,90.784)
 return a,size,roll,y
def bar(t,i):
 a,size,roll,y=film(t)
 # Location of the optical centre of a print as it travels on the film.
 pos=complex(960.,y)+complex((i-a)*762.,44.)*turn(roll)*size
 return pos.real,pos.imag,size,roll,0.,0.

def ring(t,j):
 # Points on a circular track seen from slightly above the plane.
 angle=keys(t,((91.251,-4.,0.),(92.24,-39.,-69.),(93.537,-126.,-54.),(94.50,-166.,0.)))
 th=radians(angle+(j-5)*60.)
 c=cos(th);s=sin(th)
 f=4080.;z=523.*c
 k=f/(f-z)
 x=960.+k*733.*s
 y=489.+k*(315.*c+2.)
 yaw=-27.*s
 return (x,y,.365*k,7.15*s,yaw,6.*c-3.9)
def flyaway(t,j,pt):
 x,y,size,roll,yaw,tilt=pt
 if j==2:
  # Come under her gaze before turning around in her fingers.
  q=S(t,93.107,93.966)
  x=lerp(x,1196.,q);y=lerp(y,562.,q)
  size=lerp(size,.653,q)
  roll=lerp(roll,-6.,q)
  yaw=lerp(yaw,5.,q)
  tilt=lerp(tilt,3.,q)
  pick=S(t,93.951,94.784)
  x=lerp(x,1257.,pick);y=lerp(y,681.,pick)
  size=lerp(size,.279,pick)
  yaw=lerp(yaw,133.,S(t,94.011,94.791))
  roll=lerp(roll,11.1,pick)
  tilt=lerp(tilt,-15.9,pick)
 else:
  x1,y1,k1,r1,a1,b1={
      0:(-319.,465.,.47,-27.,-39.,4.),
      1:(-138.92,860.3,.32712,-17.,-22.,-11.),
      3:(1840.72,300.06,.32712,17.,22.,-11.),
      4:(1850.,-292.,.232,21.,-15.,8.),
      5:(606.,-433.,.331,-28.,39.,12.)}[j]
  w=S(t,93.127-.067*(j%3),94.625-.054*(j%3))
  x=lerp(x,x1,w);y=lerp(y,y1,w)
  size=lerp(size,k1,w);roll=lerp(roll,r1,w)
  yaw=lerp(yaw,a1,w);tilt=lerp(tilt,b1,w)
 return x,y,size,roll,yaw,tilt

def carousel(t,i):
 j=i%6
 b=bar(t,i)
 r=ring(t,j)
 end=j==2 or j==3
 side=j==1 or j==4
 a=S(t,91.372,92.401)
 k=(S(t,91.57,92.55) if end else a)
 h=(S(t,91.28,92.069) if end else S(t,91.947,92.501) if side else S(t,91.333,92.356))
 g=S(t,91.365,92.041)
 pose=tuple(lerp(x,y,f)for x,y,f in zip(b,r,(k,h,g,a,g,a)))
 return flyaway(t,j,pose)
def plates(t):
 return [(i%6,carousel(t,i)) for i in range(3,9)]
def cornersof(t,j,p):
 return perspective(*p,t,follow=(j==2))[0]
