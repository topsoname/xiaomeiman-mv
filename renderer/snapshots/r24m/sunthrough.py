"""The sun behind the washing becomes the sunny side of the sea.
A late gust travels up the rope as we look under the wind-blown hem.
"""
from sandthought import *
from graphics import flock
from clothesline import hang
DAY=76.744
ORIGIN=75.031
FIRST=76.043
LAST=77.473

def sky(t):
 # The top edge of the sun stays almost level with the horizon.
 p=S(t,76.092,77.329)
 return (1449.-489.*p,286.+625.*p,187.+745.*p)

def wind(t,sample=0):
 a,b,k,r=((76.348,77.232,877.,9.1),(76.431,77.281,875.,13.7),(76.387,77.264,852.,15.84),(76.541,77.324,879.,20.044))[sample]
 p=S(t,a,b)
 q=S(t,a-.09,b-.184) if sample!=3 else S(t,76.346,77.303)
 return 1512.+58.*q,415.-k*p,r*4.*q*(1.-q)

def hangout(v,t,sample=0):
 x,y,a=wind(t,sample)
 if y< -386.:return
 with v.at(x,y,1.,a):
  v.c.translate(-1512.,-415.)
  hang(v,t-ORIGIN)

def horizon(v,t):
 a=t-ORIGIN
 u=t-DAY
 # The strip of sunlight between two waves grows into the beach.
 f=S(t,76.308,77.213)
 recess=234.*S(t,76.653,77.246)
 wave(v,a,915.+recess,46.,927.,U,0.,132.)
 wave(v,a,1042.+recess,98.,1196.,N,0.,159.)
 wave(v,u,1285.-391.*f,31.,1052.,C,0.,99.)
 wave(v,u,1314.-391.*f,14.,1131.,R,0.,68.,w=4.)
 if t>76.427:
  walkingcat(v,630.+315.*u,1446.+(1055.-1446.)*f,.72,u*315./(232.*.72),
    N,R,look=event(u,.17,1.88))
def printwarm(v,t):
 u=t-DAY
 v.sing('warm',960.,340.,108.,C,'m700',1.21,0,3,how='bloom',lead=(.072,.15,.15))
 v.sing('warm',964.,584.,281.,C,'m900',1.22,3,how='pop')
def light(v,sample=3):
 t=v.t
 x,y,r=sky(t)
 u=t-DAY
 f=S(t,76.312,77.128)
 v.all(L)
 if f>.0:v.dot(x,y,1771.*f,P)
 v.dot(x,y,r,mix(P,R,S(t,76.263,76.835)))
 if t>=76.361:
  w=S(t,76.362,77.262)
  with fade(v,w):
   with v.at(x,y,r/932.):
    raybursts(v,.0,-4.,711.,961.,39,C,u,12.,8.)
 if t<76.794:
  with v.at(.0,-266.*S(t,76.104,76.782)):flock(v,t-ORIGIN,229,141,.66,N,167)
 printwarm(v,t)
 horizon(v,t)
 hangout(v,t,sample)
