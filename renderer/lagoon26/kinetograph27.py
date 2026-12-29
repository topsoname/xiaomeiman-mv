"""A six-print strip with a long enough pitch to read at half rate.
Same registration on the negative and the released prints.
"""
from paper import *
import rp_gate as g
from rp_tint import gradient,field
import shutter
from functools import lru_cache

RINGS=4
WIDTH=59.
ANCHOR=.5
SHADE=.204
EDGE=.292
HINGE=0.42
ROLL=.68
SPAN=((88.051,88.553),(88.869,89.353),(89.608,90.083),(90.311,90.752),(90.939,91.418))
BEG=.113
END=.140
BLUR=.57
LAMP=.01
CENTRE=.012
transport=g.film
light=g.light
shut=shutter.samples

def cam(u):
 # Integral of a two-sided smooth velocity profile, with equal spacing
 # between a short pick-up and a slightly slower set-down.
 length=1.-.5*(BEG+END)
 if u<BEG:
  r=u/BEG
  return BEG*r**3*(1.-.5*r)/length
 if u>1.-END:
  r=(1.-u)/END
  return 1.-END*r**3*(1.-.5*r)/length
 return (u-.5*BEG)/length

@lru_cache(256)
def film(t,m=2):
 p,s,r,y=transport(t,m)
 if 87.716<t<92.13:
  if t<91.418:
   p=sum(cam(res(t,a,b)) for a,b in SPAN)
  # The lamp is steady. Let the roll come up when it leaves the gate
  # rather than oversteering the middle two pictures.
  q=S(t,87.8,88.721)*S(t,91.603,90.759)
  s*=1.-CENTRE*q
  r*=1.-(1.-ROLL)*q
  y=lerp(y,540.,.47*q)
 return p,s,r,y

@lru_cache(256)
def speed(t):
 return 762.*(film(t+1./120.)[0]-film(t-1./120.)[0])

@lru_cache(24)
def samples(t):
 m,w=shut(t)
 if not 88.<=t<91.51:return m,w
 p=speed(t)
 if p<=1.0:return m,w
 # Resolve a whole stroke through equally spaced samples of the drawing.
 w=lerp(w,BLUR,S(p,1.,25.))
 count=ceil(film(t)[1]*p*w*1.03)
 count=min(17,max(m,count+(count%2==0)))
 return count,w

def perforations(v,t,a):
 h=S(t,91.175,91.584)
 if h>=1.:return
 z=1.-h
 k=S(t,87.795,88.053)
 lamp=k*(1.-S(h,.405,.981))
 ht=944.*(1.-S(t,91.235,91.588))
 v.sq(0.,0.,4552.,ht,mix(N,C,S(t,91.182,91.566)))
 active=(1.-S(h,.189,.911))
 rim=active*k
 shade=mix(C,g.border(v,t),.36)
 dim=(1.-SHADE*(.2+.8*S(speed(t),1.,22.))*S(t,87.749,88.021)*S(t,91.474,91.145))
 step=762./RINGS
 for j in (-1,1):
  y=j*(423.-28.*h)
  v.sq(0.,y,4440.,103.*z,N,0.,active)
  if rim>.002:
   with v.at():
    v.clip(-2114.,y-50.*z,4228.,102.*z)
    gradient(v,(-1008.,y),(1008.,y),[op(J,0.),op(J,rim*.134),op(J,rim*.205),op(J,rim*.033),op(J,0.)],
      [.0,.34,.466,.714,1.])
    v.line(-2014.,y+j*43.*z,2014.,y+j*43.*z,L,3.45,.207*rim)
  for i in range(floor(a*RINGS-2036./step),ceil(a*RINGS+2036./step)+1):
   xc=step*(i+ANCHOR)-762.*a
   heat=1.-S(abs(xc),268.,1063.)
   outer=S(abs(xc),337.,1433.)
   intensity=(1.-EDGE*outer*lamp)
   if rim>.001:v.sq(xc,y+1.1,WIDTH+2.,34.*z,0xff09122e,5.*z,rim*.899)
   v.sq(xc,y,WIDTH,29.*z,mix(shade,X,.117*heat),4.*z,dim*intensity*(1.-S(h,.517,.924)))

def lens(v,t,i,a):
 light(v,t,i,a)
 # The light reaching the emulsion falls just a little during transport.
 # No black interval, and no change to a well-seated print.
 k=S(speed(t),3.,29.)*S(t,91.274,91.035)
 if k>.001:v.sq(.0,.0,720.,720.,N,0.,LAMP*k)
 d=abs(i-a)
 if d<.75 and 87.953<t<91.251:
  # A thin warm glint only on the lip facing the projection lamp.
  u=(1.-S(d,.03,.63))*S(t,87.953,88.256)*S(t,91.251,90.964)
  p=(i-a)*762.
  with v.at():
   v.clip(-365.,-370.,730.,5.)
   gradient(v,(-341.-p,0.),(334.-p,0.),[op(P,0.),op(P,u*HINGE),op(C,0.)],[0.,.46,1.])

def install():
 if getattr(g,'_wind27',False):return
 g._wind27=True
 g.film=g.roll.film=g.drum.film=film
 g.perf=perforations
 g.light=lens
 shutter.samples=samples
