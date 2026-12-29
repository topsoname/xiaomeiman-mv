"""A point of light drops into a dog's reach. The finger of the
second singer has a little pad and the same golden four-point light."""
from nightpaw import *
from acting_curves import axes

# Body keyed in seconds relative to the second "you see..." cut.
DX=K(-.13,-13.,.308,-5.,.716,11.3,.923,7.,1.156,1.,1.43,6.,1.886,-1.,
    2.008,2.,2.277,-8.,2.56,-6.)
DY=K(-.12,4.5,.236,1.,.858,19.,1.073,22.,1.368,-3.,1.518,-7.5,1.858,7.,1.991,12.,
     2.235,-6.,2.508,1.8)
WONDER=K(-.13,-2.4,.218,-3.1,.631,6.7,1.007,11.71,
        1.192,7.41,1.421,4.39,1.699,-1.56,1.94,2.271,2.207,-4.62,2.552,-1.27)
YAW=K(-.05,-2.5,.343,-3.,.99,2.17,1.411,2.47,1.876,1.18,2.317,-3.1,2.67,-2.67)
ROLL=K(-.1,-2.,.291,1.,.827,3.14,1.48,1.35,1.869,-.613,2.182,3.26,2.577,2.1)
GLINT=K(.0,9.,.169,14.4,.618,15.,1.186,13.7,1.439,13.47,1.763,11.2,2.054,14.5,2.573,11.8)
GLEAM=K(.0,-5.,.217,-3.,.579,4.,.959,6.,1.394,2.2,1.614,-4.52,1.988,-2.4,2.382,-3.7)
WOOF=K(.0,.147,.144,.0,.318,.0,.765,.234,1.05,.078,1.244,.0,1.375,.0,1.695,.429,
       1.84,.226,1.959,.0,2.011,.0,2.155,.928,2.237,1.,2.289,.935,2.46,.483,2.6,.314)

def gaze(u):
 a=-1.95*breath(u,.12,.35,.596)+3.8*breath(u,.535,.798,1.184)
 a-=4.35*breath(u,1.169,1.417,1.861)
 a+=2.1*breath(u,1.593,1.776,1.972)-3.14*breath(u,2.078,2.319,2.556)
 b=2.4*breath(u,.227,.58,.836)+3.71*breath(u,1.293,1.578,1.876)
 b+=3.04*breath(u,2.181,2.31,2.491)
 eyes=1.-breath(u,.338,.413,.502)
 brow=.78*breath(u,-.037,.338,.841)+.687*breath(u,1.104,1.498,1.788)+.948*breath(u,1.992,2.231,2.486)
 air=.78*breath(u,.782,1.306,1.722)+.97*breath(u,1.795,2.012,2.253)
 return Turn(DX(u),DY(u),WONDER(u),YAW(u),ROLL(u),a,b,complex(GLINT(u),GLEAM(u)),eyes,brow,WOOF(u),air)

TIP=1.439
IN=1.382
OUT=1.511
PALMX,PALMY=axes(-.14,1398.,548.,.205,1407.,537.,.424,1403.,553.,
         .892,1454.,471.,1.009,1457.,469.,1.309,1441.,401.,
         1.435,1443.,387.,1.512,1447.,394.,1.825,1453.,452.,1.977,1446.,466.,
         2.284,1431.,417.,2.548,1441.,452.)
PZ=K(-.143,-133.,.392,-136.,.797,-91.,1.112,-85.,1.464,-65.,1.821,-51.,2.32,-77.,2.55,-72.)
TH=K(-.237,68.,.341,62.4,.477,65.,.93,31.4,1.097,34.,1.396,12.,
    1.539,9.7,1.764,20.6,1.936,25.9,2.312,16.54,2.55,20.3)
TILT=K(-.11,-41.,.41,-45.,.845,-28.,1.283,-13.,1.463,-1.76,1.71,4.5,1.983,-3.84,2.518,-4.58)
TUCK=K(-.11,13.,.486,18.,.881,10.,1.199,8.,1.451,.0,1.752,-2.,2.014,7.,2.538,-1.)

def gesture(u):
 return Reach(PALMX(u),PALMY(u),PZ(u),TH(u),TILT(u),TUCK(u),.924*breath(u,IN,TIP,OUT))

SCALE=.984
ORIGIN=502.+524.j-SCALE*complex(1112.,495.)
def screen(z):return ORIGIN+SCALE*z
def actor(u,c=DUSK):
 s=Seat(u,gaze(u),c)
 return s,Pad(s,gesture(u))
def sit(v,s,p,style=0):
 with v.at(*xy(ORIGIN),SCALE):show(v,s,p,style==1)

# One star at two corners of the composition, moving in an arc.
def contact(u):
 q,p=actor(u)
 return screen(p.spot)
def radius(u):
 q=breath(u,IN,TIP,OUT)
 return 41.5-4.*S(u,-.04,.605)+4.56*S(u,.594,1.287)+3.8*q+3.9*breath(u,1.52,1.689,1.937)+8.2*breath(u,2.128,2.296,2.54)
def light(u):
 q=breath(u,IN,TIP,OUT)
 return contact(u)-1.3-1j*(1.08*(1.-.21*q)*radius(u)-6.45)
@lru_cache(2)
def match(u):
 return light(u),(light(u+.0003)-light(u-.0003))/.0006
def arcpath(t,points):
 # Component-wise cubic to include a knot that lies exactly on a frame.
 return keys(t,[(u,x.real,v.real)for u,x,v in points])+1j*keys(t,[(u,x.imag,v.imag)for u,x,v in points])
def jewel(u):
 if IN<=u<=OUT:return light(u)
 if u<IN:
  p,m=match(IN)
  return arcpath(u,((-.17,1063.+34.j,-241.+189.j),(.111,1001.+94.j,-216.+272.j),
          (.498,945.+217.j,-95.+268.j),(.832,928.+293.j,-37.+81.j),
          (1.045,917.+300.j,-89.-63.j),(1.228,875.+267.j,-207.-120.j),(IN,p,m)))
 p,m=match(OUT)
 return arcpath(u,((OUT,p,m),(1.681,883.+183.j,253.-495.j),
       (1.848,917.+136.j,207.+.0j),(2.117,956.+165.j,99.+88.j),
       (2.29,964.+141.j,-23.-249.j),(2.617,877.+63.j,-418.-89.j)))
def glint(v,u):
 z=jewel(u)
 r=radius(u)
 s=breath(u,IN,TIP,OUT)
 a=K(-.27,-99.,.872,-14.,IN,.0,OUT,.0,1.987,77.,2.31,115.,2.659,197.)(u)
 d=1.08*(1.-.21*s)
 v.star(*xy(z),r,P,1.,a,d)
 v.star(*xy(z),r*.362,C,1.,a,d)
