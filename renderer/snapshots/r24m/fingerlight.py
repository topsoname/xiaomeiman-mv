"""Second contact with the flower. World projection in 1920 × 1080 units.
Only the petal under the index finger takes pressure. The movement of
the whale is included in the contact solve, including roll and depth."""
from paper import *
from indicate import turn
from math import sqrt
START=.914
LAND=1.31
CAST=1.452
END=1.942
def compress(t):
 return 1.-.059*event(t,LAND,CAST-LAND)+(.232*.059)*event(t,CAST,.138)
def carried(t):
 from windflower import sailing,point,flightpath
 p=complex(*point(sailing(None,t),t))
 _,_,r,h=flightpath(t)
 # Follow the painted ellipse, letting the finger roll to the right
 # of the tip. Scale the two axes reciprocally to conserve area.
 a=(t-LAND)/(CAST-LAND)
 y=lerp(-.48,.20,a)
 f=compress(t)
 x=f*(.48+.53*sqrt(1.-y*y))
 inset=2.14*(1.-.18*event(t,LAND,CAST-LAND))
 return p-(r*complex(x,.3475*y/f)-inset)*turn(126.+h)
def free(t):
 from windflower import flightpath
 return complex(*flightpath(t)[:2])
def tangent(fn,t):
 return (fn(t+.00005)-fn(t-.00005))*10000.
@lru_cache(None)
def boundaries():
 return ((free(START),carried(LAND),tangent(free,START),tangent(carried,LAND),LAND-START),
         (carried(CAST),free(END),tangent(carried,CAST),tangent(free,END),END-CAST))
def segment(t,x,y,a,b,span):
 k=t/span
 return x*(1.-sc(k))+y*sc(k)+t*(1.-k)*(a*(1.-k)-b*k)
def center(t):
 if t<=START or t>=END:return free(t)
 first,last=boundaries()
 if t<LAND:return segment(t-START,*first)
 if t>CAST:return segment(t-CAST,*last)
 return carried(t)


def rim(z,t):
 # The gold particle settles onto the outer lunar ring before fading.
 p=t/3.03
 q=complex(938.-18.*p,415.+28.*p)
 d=z-q
 a=degrees(atan2(d.imag,d.real))-2.2*S(t,1.629,2.023)
 return q+lerp(abs(d),349.*1.127,S(t,1.481,1.763))*turn(a)
def sparks(t):
 for j,(start,span,stride,c,r,g,angle) in enumerate((
       (1.439,.475,158.,P,13.3,19.,156.),(1.463,.392,143.,R,11.,18.,19.),
       (1.485,.460,178.,R,5.,27.,118.),(1.528,.291,103.,P,4.4,24.,45.))):
  f=(t-start)/span
  if not 0<f<1:continue
  z=center(start)+(51.+stride*f*(1.58-.58*f))*turn(angle)+1j*g*f*f+(18.-14j)*f
  b=event(f,0.,1.)**.35
  d,gamma=r*b,-16.+54.*f
  if not j:
   z=rim(z,t)
   d+=3.5*event(t,1.676,.197)
   gamma-=33.*S(t,1.74,1.923)
  yield z,d,S(b,.01,.62),c,r<6.,gamma,j
def spray(v,t):
 for z,d,alpha,c,dot,gamma,j in sparks(t):
  if dot:v.dot(z.real,z.imag,d,c,alpha)
  else:v.star(z.real,z.imag,d,c,alpha,gamma,1.26)
def accents(v,x,y,r,h,q):
 for j in range(3):
  z=complex(x,y)+1.48*r*turn(h+120.*j)
  d=r*(.14+.09*cos(radians(h)+j))
  v.star(z.real,z.imag,d,P,S(abs(z-q),28.,60.),9,1.2)
def blossom(v,x,y,r,h,t):
 k=compress(t)
 for scale,c in ((1.106,C),(1.,R)):
  with v.at(x,y,r*scale,h):
   for j in range(5):
    p=k if j==3 else 1.
    v.oval(0.,-.48*p,.695/p,1.06*p,c)
    v.c.rotate(72.)
 v.dot(x,y,.224*r,C)
