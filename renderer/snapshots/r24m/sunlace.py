"""Can the centre of the rosette keep the eye as we look through it?"""
from paper import *
from glee import MAIN,ZERO,xy,turn,sol,aperture
from contextlib import contextmanager
SITE=503.+522.j
BEGIN=110.107
@contextmanager
def fade(v,opacity):
 v.c.saveLayerAlpha(None,round(255*sat(opacity)))
 try:yield
 finally:v.end()
def adrift(v,t,x):
 # A. Let the flower cast off its petals. The centre becomes the sun.
 u=t-ZERO
 fadeout=S(t,110.225,110.592)
 grow=S(t,BEGIN,110.429)
 p=S(t,110.251,110.759)
 landing=S(t,110.571,110.802)
 centre=complex(x,522.)
 z=centre+(SITE+MAIN.sun(u)-centre)*p-127.j*sin(pi*p)
 a=S(t,110.384,110.866)
 v.all(mix(C,P,S(t,110.233,110.786)),max(a,fadeout))
 if a>.001:
  with fade(v,a):
   with v.at(*xy(SITE),.779+.221*a):
    v.c.translate(*xy(-SITE))
    aperture(v,u,light=False)
 r=MAIN.radius*grow
 if r<.1:return
 with v.at(*xy(z),r/MAIN.radius):
  if landing<.9999:
   with v.at(.0,.0,1.,13.+69.*p):
    for j in range(5):
     v.oval(0.,-49.*(1.-landing),73.+36.*landing,113.+42.*landing,R)
     v.c.rotate(72.)
  k=.412+.588*landing
  with v.at(.0,.0,k):
   with v.at(*xy(-MAIN.sun(u))):
    sol(v,u,MAIN,S(t,110.616,110.867))
  v.dot(.0,.0,21.*(1.-landing),P)
def iris(v,t,x):
 # B. Let the circular frame become the next circular frame.
 u=t-ZERO
 a=S(t,110.187,110.578)
 k=S(t,110.208,110.852)
 z=lerp(x+518.j,SITE,k)-11.j*sin(pi*k)
 v.all(mix(C,P,k),a)
 if a>.001:
  with fade(v,a):
   with v.at(*xy(z),.63+.37*S(t,110.179,110.871),-8.*sin(k*pi)):
    v.c.translate(*xy(-SITE))
    aperture(v,u)
def petals(v,t,x):
 # C. Compare the earlier two-colour wipe, with more time for the yellow field.
 u=t-ZERO
 a=S(t,110.129,110.744)
 q=S(t,110.317,110.844)
 p=S(t,110.547,110.882)
 z=lerp(x,SITE.real,S(t,110.28,110.628))
 v.flower(z,522.,2274.*a**1.85,R,None,-10.+36.*a)
 v.dot(z,522.,1621.*q**1.72,P)
 if p>.001:
  with v.at():
   v.disc(503.,522.,429.*p)
   aperture(v,u)
STUDY=(adrift,iris,petals)

LIFT=110.047
def position(t,x):
 u=t-107.811;k=t-ZERO
 a=S(t,LIFT,110.746)
 anchor=(463.+17.*res(t,107.811,ZERO))/500.
 d=160.+7.*u
 pos=x+518.j+443.*anchor*turn(d)
 h=(69.+7.*sin(3.*u+8.))*anchor
 z=lerp(pos,SITE+MAIN.sun(k),a)-98.j*sin(pi*a)-12.*sin(tau*a)
 r=lerp(h,MAIN.radius,a)+10.9*sin(pi*a)
 return z,r,d+120.+u*37.+62.*a
def seed(v,t,x):
 z,r,angle=position(t,x)
 close=S(t,110.482,110.792)
 t0=t-ZERO
 with v.at(*xy(z),r/MAIN.radius):
  if close<.992:
   with v.at(.0,.0,1.,angle):
    for j in range(5):
     size=MAIN.radius
     v.oval(0.,-.48*size*(1.-close),(.695+1.298*close)*size,(1.06+.933*close)*size,R)
     v.c.rotate(72.)
  k=.347+.653*S(t,110.415,110.6)
  with v.at(.0,.0,k):
   with v.at(*xy(-MAIN.sun(t0))):sol(v,t0,MAIN,S(t,110.594,110.826))
  v.dot(.0,.0,.224*MAIN.radius*(1.-S(t,110.459,110.609)),C)
def window(v,t,x,m):
 u=t-ZERO
 z,r,_=position(t,x)
 f=S(t,110.218,110.488)
 a=S(t,110.304,110.854)
 field=S(t,110.227,110.78)
 v.all(mix(C,P,field),f)
 if a>.001:
  if m==0:
   with v.at(*xy(SITE),a):
    v.c.translate(*xy(-SITE))
    aperture(v,u,light=False)
  elif m==1:
   with v.at():
    v.disc(*xy(z),741.*a)
    aperture(v,u,light=False)
  elif m>=3:
   # First grow the window behind the flower, then let it come to rest.
   q=lerp(z,SITE,a**(1.835 if m==3 else 1.))
   with v.at(*xy(q),a):
    v.c.translate(*xy(-SITE))
    aperture(v,u,light=False)
  else:
   with v.at():
    v.disc(*xy(SITE),427.*a)
    aperture(v,u,light=False)
    v.dot(*xy(SITE),418.*a,C,1.,5.9*(1.-S(a,.77,1.)))
 seed(v,t,x)
