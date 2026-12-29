"""Animated hair at the back of the turning head. Interpolate local tangents,
independently propagate each gust from the scalp, then lay out each lock
in equal lengths. A lock facing away from the viewer recedes in depth.
"""
from turnaround import *
from curlbank import mark
THEN=K(-.18,.941,.35,.79,.65,.90,.961,-.75,1.133,-.94,1.316,.161,1.532,.981,1.813,.80,2.13,.634,2.547,.89)
U=np.linspace(0.,1.,61)
GAP=(U[1:]+U[:-1])*.5
GUST=.5-.5*np.cos(U*pi)
def axis(x,y):return x+1j*y
@lru_cache(None)
def interval(pairs):
 f=K(*[r for q in zip(np.linspace(0,1,len(pairs)),pairs) for r in q])
 return np.array([f(u) for u in U])
def shaft(a,t,i,loc,root,distance,swing,at_rest,radius,delta=.0):
 x,y=root
 # The drift reaching the outer lock is delayed by both height and length.
 depth=S(a*i,6.,75.)*(1.-S(a*i,92.,171.))
 q=t-.0117*loc-.019*i-.13*U
 thrust=np.array([THEN(tm) for tm in q])
 gust=.5+.5*i*thrust
 m=gust*1.13-.049
 gust_ang=sin(3.78*t+loc*.661+i)
 t0=interval(at_rest)
 t1=interval(swing)
 a0=t0+(t1-t0)*m
 a0+=(7.55*np.sin(q*8.9+i-.78*loc-6.91*U)+4.72*np.cos(4.83*q-1.05*loc-3.3*U))*U**.84
 a0+=3.7*gust_ang+delta
 if loc in (0,1,2,3,4,7,8,9,10):
  pitch=(16,18,12,8,3,0,0,8,12,6,6)[loc]
  a0+=(14.-26.*gust)*.68+gust*(8.-pitch)*np.sin(3.34*U+1.1)
 # Tip at the face side of a profile recedes behind the skull.
 phi=np.deg2rad(a0)
 rx=np.deg2rad(depth*(66+11*GUST))
 du=(np.cos(phi)*np.cos(rx)+1j*np.sin(phi)*(1.-.367*depth))
 ds=distance/60.
 z=axis(x-depth*43,y)+ds*np.r_[0.,np.cumsum(.5*(du[1:]+du[:-1]))]
 # Surface strips fitted on the normal. Constant projected width at the root.
 line=np.gradient(z);N=1j*line/np.maximum(np.abs(line),1.e-7)
 w=interval(radius)*(1.-.45*depth)*(1.-.54*U**1.7)
 # A single fine brushstroke at output scale. Finish the point within
 # the last two samples so that no isolated caps pick up a pale outline.
 hairline=(1.-smooth(U,.962,1.))*1.08
 w=np.sqrt(w*w+hairline**2)
 return z,N,w
def path(v,z,n,w,c=P):
 ring=np.r_[z+n*w,(z-n*w)[::-1]]
 v.poly(np.stack([ring.real,ring.imag],axis=-1),c,close=True)
def waves(v,t,a):
 # Root in the unrolled neutral skull, arc length, angles in the wind,
 # relaxed angles and half widths. Alternate the direction of the curls.
 return (
 ((67,-76),237,(12,46,17,1,21,3,22,76),(38,52,53,68,40,109,138,192),(23,19,14,9,4.8,3.1,2.,0)),
 ((79,-51),230,(27,45,32,14,10,33,83,149),(42,48,51,66,53,95,153,212),(24,21,17,10,12,9,5,0)),
 ((91,-26),191,(27,54,35,28,14,62,111,175),(43,49,78,63,81,106,166,236),(20,22,18,17,10,11,6,0)),
 ((85,-17),177,(32,58,57,41,62,98,159,202),(49,58,78,67,84,133,187,226),(19,24,17,18,13,9,6,0)),
 ((80,-3),154,(31,65,59,62,51,90,148,226),(56,89,112,98,91,146,187,273),(20,18,17,14,19,11,9,0)),
 ((65,-6),157,(59,73,71,49,75,111,157,214),(73,81,116,104,103,177,210,250),(20,20,22,20,18,15,9,0)),
 ((51,9),132,(69,60,65,85,106,135,176,215),(65,81,103,130,128,169,201,251),(20,29,25,24,17,12,6,0)),
 ((54,-95),236,(14,31,16,7,18,63,137,211),(32,31,53,76,99,102,162,218),(10,8,5.6,3.6,3.1,2.4,1.3,0)),
 ((57,-87),283,(33,46,13,-1,-8,23,89,151),(31,40,55,70,43,86,149,226),(2.1,2.6,1.5,1.1,2.1,2.25,1.3,0)),
 ((92,-56),211,(38,19,37,4,-26,-29,15,73),(55,76,66,67,77,101,162,202),(1.6,2.2,2.,1.5,1.1,2.3,1.6,0)),
 ((76,-30),204,(34,39,56,36,41,108,189,224),(32,46,54,54,87,151,223,262),(5,6.1,5.6,3.1,2.1,2.9,1.6,0)))

def sweep(v,t,a):
 side=sin(radians(a))
 cx=-22.*side
 v.oval(cx,-17,262,253,P)
 v.oval(cx-4*side,-31,246,222,P)
 nape(v,t,a,side)
 for i in (-1,1):
  strands=waves(v,t,a)
  with v.at(cx,0,i,0,1.):
   bank=[]
   for j,tup in enumerate(strands):
    z,N,w=shaft(a,t,i,j,*tup)
    path(v,z,N,w)
    bank.append((z,N,w))
   for j in [0,2,4]:
    z,n,w=bank[j]
    f=.1+.17*(j==2)+.21*(j==4)
    l=U>f
    m=U<f+.279
    sub=(l&m)
    u=(U[sub]-f)/.279
    beam=np.sin(pi*u)**1.31
    path(v,z[sub]+n[sub]*(w[sub]*.17),n[sub],w[sub]*.112*beam,B)
 x=-18+25.*sin(radians(a+8))
 with v.at(x,-114.):
  h=6.5*sin(t*6.679-.4)
  mark(v,(-9,20),(-26,-42,-82,-38,-101,-6),(-77,-32,-25,-34,-16,20))
  mark(v,(-28,6),(-53,-43,34,-64,65,h-11),(25,-55,-46,-41,-20,14))
  mark(v,(-16,-1),(2,-45,74,-48,85,-3),(69,-42,8,-39,-16,-1))
def nape(v,t,a,side):
 b=abs(a)
 k=S(b,101,164)
 cx=-54*side
 with v.at(cx,9,1.-.074*abs(side),-3.1*THEN(t),.91):
  mark(v,(-94,-54),(-131,76,-109,101,-61,114),(-79,95,-74,93,-73,85),
     (-68,108,-48,126,-21,118),(-39,112,-42,101,-36,95),
     (-19,124+3*k,21,101+5*k,34,93+9*k),(47,117,99,115,88,77),
     (112,88,122,51,102,1),(57,-59))
def back(v,a,t):sweep(v,t,a)

def around(v,t,a):
 # The top layer sweeps over the nearer temple and covers the trailing
 # eyebrow and tip of the nose. The exposed cheek narrows to a shallow arc.
 b=abs(a)
 h=S(b,84,134)
 drift=1.-S(b,131.,174.)
 if h<1e-4 or drift<.001:return
 s=1 if a>0 else -1
 v.push(0,0,s*drift**.72,-1.54*sin(radians(a)),(1.-.11*S(b,132,170))*drift**.51)
 # The outer contour is tangent to the side curl as the ear disappears.
 x=-20+157.*h-6.*S(b,129,180)
 p=S(b,123,170)
 z=14*sin(t*3.2)
 mark(v,(-81,-76),(-36,-100,7.+x*.55,-126.,x-8.,-74.),
   (x+9,-45,x-19,-6,x-3.,25),(x+11.,51,x+9.,91,x-21.,114),
   (x-9.,91,x-19.,73.,x-22,74),
   (x-25,97,x-35,116,x-73,118),
   (x-54,111,x-53,103,x-48,96),
   (x-72,123,x-95,120,x-110,112),(-63,98,-72,7,-81,-76))
 with v.at(x-22,-73,.66+.15*S(b,106,133),-5+2.*z/14.,1.011):
  mark(v,(-47,-5),(30,-1,14,63,39,84),(22,80,19,73,13,61),
       (25,114,56-p*11,107,45,155+z),(42,120,5,131,-1,61),(-4,33,-1,0,-47,-5))
  with v.at(-5,29,1.-S(b,116.,144.),0.,1.-S(b,116.,144.)):
   mark(v,(0,0),(8,32,9,47,23,73),(10,63,-2,14,0,0),ink=B)
 v.end()
def lightcomb(v,t,a):
 # Taper the few broad white marks with the turning scalp.
 angle=radians(a)
 b=abs(a)
 side=sin(angle)
 with v.at(-23.*side,0.,1.,-6.*side,1.):
  fade=S(b,93,153)
  if fade>.002:
   with v.at(0,-96,fade,2.*sin(5*t),fade):
    mark(v,(-41,-17),(-14,-4,7,10,40,5),(6,9,-18,6,-41,-17),ink=G)
  for i in (-1,1):
   weight=S(b,88,127) if side*i>=0. else .62*S(b,4.,44.)+.38*S(b,118,152)
   if weight<.008:continue
   with v.at(i*(68+13*sin(2.*angle)),-32,weight*i,i*4*sin(4*t),weight):
    mark(v,(-25,-56),(20,-44,12,47,50,63),(10,54,19,-38,-25,-56),ink=B)
    mark(v,(-9,36),(-14,79,2,117,42,124),(22,113,-8,95,-9,36),ink=B)
