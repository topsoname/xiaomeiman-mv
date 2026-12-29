"""Pull back from a foam crest to the train. All sky events use song
time. Track dimensions and scenery use the railway's local coordinates."""
from paper import *
import numpy as np
from saltcurve import OX,OY,SCALE
U0=43.081

def taper(t,first,last,acc,brake):
 # Integral of a speed with smooth entry, cruise and a soft landing.
 q=res(t,first,last)
 d=1.-.5*(acc+brake)
 if q<acc:
  r=q/acc
  return acc*r**3*(1.-.5*r)/d
 if q>1.-brake:
  r=(1.-q)/brake
  return 1.-brake*r**3*(1.-.5*r)/d
 return (q-.5*acc)/d

def trackway(u):
 # Define screen travel on the rail first. Derive both the scale
 # of the railway and the origin from that same degree of freedom.
 r=1.-taper(U0+u,42.141,43.717,.261,.369)
 r*=1.-.267*(1.-r)
 return 393.*r,1.+.489*r
def sidestep(k):
 return -599.*(k-1.)
def color(u):
 near=.553*S(u,-.358,.218)+.447*S(u,.38,1.547)
 far=.512*S(u,-.557,.414)+.488*S(u,.406,1.514)
 return mix(U,L,lerp(near,far,.74))
def elevation(u):
 t=u+U0
 return (1038.*(1.-taper(t,42.137,43.412,.282,.366))
        +38.*(1.-taper(t,42.827,43.925,.434,.446)))
def mass(u):
 r=1.-S(u,.574,1.721)
 return ((-328.,236.),(-215.,144.,-39.,105.,93.,158.),
   (172.,48.,382.,34.,472.,156.),
   (580.,69.+62.*r,706.,56.+132.*r,786.,142.+301.*r),
   (857.,76.+228.*r,966.,116.+249.*r,1031.,156.+273.*r),
   (1152.,24.+381.*r,1460.,-4.+399.*r,1561.,158.+251.*r),
   (1669.,118.+207.*r,1765.,211.+160.*r,2208.,340.+71.*r))
@lru_cache(None)
def edge():
 # Sample the six original arcs, preserving every notch.
 points=np.asarray([z for h in mass(.0) for z in h]).reshape(-1,2)
 f=np.linspace(.0,1.,85)
 basis=np.c_[(1.-f)**3,3.*(1.-f)**2*f,3.*(1.-f)*f*f,f**3]
 return np.vstack([basis@points[i:i+4] for i in range(0,18,3)])*SCALE
def nearer(a,b,w):
 return np.minimum(a,b)-np.maximum(0.,w-abs(a-b))**2/(4.*w)
def crest(v,t,k):
 u=t-U0
 x,y=edge().T
 x=x+(23.-31.*u)*SCALE+OX
 y=y+elevation(u)*SCALE+OY
 h=847.+77.*k
 s=t-41.773
 # Keep the chord sampling of the kite wave during the handoff.
 def waveat(amp,period,speed):
  def ordinate(xx):
   return amp*(np.sin((xx+s*speed)*tau/period)+.23*np.sin((xx-s*speed)*tau/(period*.58)+1.6))
  fine=ordinate(x)
  if t>=42.305:return fine
  grid=np.arange(-400.,2351.,22.)
  return lerp(np.interp(x,grid,ordinate(grid)),fine,S(t,42.022,42.305))
 a=h+waveat(lerp(35.,63.,k),1025.,334.)
 z=h+54.+waveat(lerp(29.,53.,k),940.,456.)
 # Leave the same highlight on top. Let its contour round out
 # and its value warm as the larger stationary bank emerges.
 bright=lerp(a,nearer(a,y,171.),S(t,42.266,42.395))
 tint=mix(mix(J,L,k),C,S(t,42.215,42.707))
 dark=lerp(z,-nearer(-z,-(a+31.),58.),S(t,42.022,42.293))
 dark+=185.*S(t,42.288,42.685)
 for values,ink in ((bright,tint),(dark,mix(mix(L,U,S(k,.0,.59)),N,S(k,.43,1.)))):
  if values.min()<1083.:
   v.poly(np.vstack((np.c_[x,values],[[2260.,1359.],[-255.,1359.]])),ink)

END=43.091
def marry(v,t,k,old):
 first=t<42.151
 q=S(t,42.022,42.151) if first else S(t,42.94,END)
 def a():old() if first else crest(v,t,k)
 def b():
  if first:crest(v,t,k)
  else:
   with v.at(OX,OY,SCALE):paintbank(v,t-U0)
 weight=round(q*255.)
 if weight==0:return a()
 if weight==255:return b()
 # Interpolate coverage at the edge, including fractional contours.
 # Only pay for both outlines during the two short overlaps.
 with v.at():
  if first:v.clip(-2.,718.,1924.,368.)
  v.c.saveLayerAlpha(None,255)
  for opacity,layer in ((255-weight,a),(weight,b)):
   paint=sk.Paint(BlendMode=sk.BlendMode.kPlus)
   paint.setAlpha(opacity)
   v.c.saveLayer(None,paint)
   layer()
   v.end()
  v.end()
def bank(v,u):
 if u+U0>=END:paintbank(v,u)
def paintbank(v,u):
 with v.at(23.-31.*u,elevation(u)):
  v.curve([*mass(u),(2228.,1338.),(-245.,1396.),()],C)
def sea(v,u):
 import skyport
 skyport.sky(v,v.t)
