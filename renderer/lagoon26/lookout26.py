"""The two pressures are phrased on different sides of a single blink.
The lower edge, lashes, brow and reflections are separated in time.
"""
from paper import *
from acting_curves import Curve as K
from relay import pool,tint,ray
import viewline as line,rested,eyelid
from softstop26 import e
native=rested.expression
original=rested.edge
after=rested.glance
wash=(50.234,50.917)

def tap(t):
 return e(t,50.243,50.369,50.526),e(t,50.427,50.599,50.911)
def glance(u):
 c,p,a,b,w,g=after(u)
 t=u+49.914
 if 50.251<t<51.779:
  left,right=tap(t)
  root=2.*left+3.*right
  c+=.033*e(t,50.787,51.11,51.331)*(1.-c)
  a+=.389*(-left*16.+right*18.)
  b+=1.82*e(t,50.675,50.951,51.249)+3.56*e(t,51.307,51.484,51.793)
  p+=.152*right+.074*left
  w+=.093*e(t,50.514,50.686,50.933)
  # A soft rebound into the opened eye precedes the sideways dart.
  g+=-6.1*e(t,50.842,51.185,51.311)+4.6*e(t,51.244,51.352,51.47)
 return c,p,a,b,w,g
def press(t):
 return e(t,50.278,50.398,50.531),e(t,50.47,50.621,50.837)
def lid(u,c,p,a,w):
 upper,lower=original(u,c,p,a,w)
 t=u+49.914
 # The skin at the outer corner goes first. The lower line gives a
 # little and settles later. The edges stay joined during closure.
 if 50.25<t<51.45:
  l,r=press(t)
  outer=-9.11*l+12.37*r
  bend=e(t,50.248,50.604,50.837)
  for edge in upper,lower:
   edge.k[3,0]-=12.41*bend
   edge.k[0,0]+=5.36*bend
   edge.k[3,1]-=7.3*bend
   edge.k[1:3,0]+=outer
  lower.k[1,1]-=7.5*e(t,50.853,51.162,51.377)*(1.-c)
  lower.k[2,1]-=8.798*e(t,50.853,51.162,51.377)*(1.-c)
 return upper,lower
def tapered(v,P,width,color,a):
 s=np.linspace(0.,1.,35);q=1.-s
 pts=np.c_[q**2,2.*q*s,s**2]@np.array(P)
 n=np.gradient(pts,axis=0)[:,::-1]*[-1.,1.]
 n/=np.maximum(1.e-6,np.linalg.norm(n,axis=1,keepdims=True))
 w=(width*.5*np.sin(pi*s)**.67)[:,None]
 v.poly(np.r_[pts+n*w,(pts-n*w)[::-1]],color,0.,a,True)
def graphic(v,t):
 # A delayed pencil arc on each impulse, like the rising type.
 for j,(when,depth) in enumerate(((50.255,.816),(50.447,1.))):
  x=t-when
  if not .0<x<.384:continue
  val=S(x,.0,.091)*(1.-S(x,.139,.376))
  rho=S(x,.0,.348)
  ax=-14.+19.*rho
  with v.at(434.+32.*rho,47.+(j*2.-1.)*11.-22.*rho,.86+.121*val,ax-8.*j):
   for i in range(2):
    w=1.-i*.281
    with v.at(21.*i,-6.*i,w):
     tapered(v,((5.,-65.),(46.,-39.),(33.,14.)),9.-i*.672,0xffee6334,depth*val*(1.-i*.295))
def expression(v,u,c,p,w,f):
 t=u+49.914
 if not 50.238<t<51.287:return native(v,u,c,p,w,f)
 k=S(t,50.241,50.421)*(1.-S(t,50.735,51.129))
 x,y=press(t)
 pool(v,226.,306.-8.*p,199.,99.,0xffff9c6c,.194*k)
 with v.at(1.51*(-x+y),-3.4*k):
  native(v,u,c,p,w,f)
 graphic(v,t)
def install():
 if getattr(rested,'_almond26',False):return
 rested._almond26=True
 rested.edge=lid
 rested.expression=expression
 rested.glance=glance
