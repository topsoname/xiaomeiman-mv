"""Three impulses. Shadows and highlights ride on the same projected
ridges. Only the last wave opens into the sun behind the portrait.
"""
from paper import *
from wellwater import expand,halo
from tearglass import LAND
from dew6_glass import field,glimmer
from indicate import xy

def silence(v,t,cam,Q):
 u=t-LAND
 h=S(t,201.592,201.824)*(1.-S(u,.183,.448))
 if h<.002:return
 k=S(u,-.272,.008)
 i=S(u,-.026,.29)
 w=316.+74.*k+299.*i
 e=sin(radians(cam.pitch))
 if Q.mist:
  # Radiance from the sky at a low angle. Keep the paper showing through
  # in the distance rather than defining a second horizon line.
  field(v,.0,18.,w*1.53,42.+w*e*.731,0xff89bdf5,.371*h)
  field(v,.0,-12.,w,.36*w*e,L,.74*h)
 s=S(u,-.307,.0)
 for x,z,a,b,l in ((-211.,-22.,131.,4.,.731),(187.,22.,106.,5.,.484),
                   (99.,-30.,47.,4.,.687),(-111.,31.,62.,5.26,.578)):
  hit=.000457*hypot(x,z/.188)
  f=h*(1.-S(u,hit-.091,hit+.011))
  d=(1.18-.18*s)+.89*i
  glimmer(v,x*d,z*(.66+.44*s),a*(.44+.56*s),b,J,f*l)
  if Q.mist:
   glimmer(v,x*d+9.,z*(.66+.44*s)-3.4,a*.86,4.85,WH,f*.889)
 flash=event(u,-.003,.077)
 if flash>.001:
  field(v,.0,.0,226.,52.,WH,.83*flash)
  glimmer(v,.0,-4.,171.,12.,WH,.89*flash)

def strip(v,p,w,color,a):
 if a<=.008:return
 # Use an actual normal, not a radial stroke, to retain line weight on
 # the sides of the ellipse as the camera lifts through ninety degrees.
 tangent=np.empty_like(p)
 tangent[1:-1]=p[2:]-p[:-2]
 tangent[0]=p[1]-p[0]
 tangent[-1]=p[-1]-p[-2]
 if abs(p[0]-p[-1])<.0001:tangent[-1]=tangent[0]=p[1]-p[-2]
 q=.5j*w*tangent/np.maximum(np.abs(tangent),.0001)
 v.poly([xy(z)for z in np.r_[p-q,(p+q)[::-1]]],color,0.,a,True)

def clear(pin,p):
 if pin is None:return 1.
 # Keep the crest on the same circle but let the glint die just before
 # it passes behind the flower, as on a real masked reflection.
 position,weight=pin
 u=np.clip((np.abs(p-position)-36.)/61.,0.,1.)
 return 1.-weight*(1.-u*u*(3.-2.*u))

def passage(t,c):
 from pinfall import flight,Heart
 q=S(t,202.046,202.102)*(1.-S(t,202.38,202.546))
 if q<.002:return None
 return (flight(Heart(t))[0]-c,q)

@lru_cache(5)
def angles(n):
 h=np.linspace(0.,1.,n)
 return h,np.sin(pi*h)**.77

def ridge(v,cam,t,i,Q,pin):
 u=t-LAND
 lag=(0.,.093,.224)[i]
 k=u-lag
 if k<=.0:return
 energy=S(k,.0,.025)*(1.-S(k,*((.271,.581),(.198,.473),(.192,.466))[i]))
 if energy<.005:return
 if i!=2:
  r=expand(k)*(1.-.136*i)*(1.+(Q.first-1.)*(1.-S(k,.042,.377)))
 else:r=halo(t)[0]
 if r<1.:return
 # Each pressure ridge spreads and flattens. The reflection breaks
 # a little later, so the high spot of each arc is easy to follow.
 age=S(k,.052,.359)
 f=1.-.572*age
 w=(8.,6.1,5.6)[i]*f
 under=(0xff3b6ad3,0xff6c9ee2,0xff6099dc)[i]
 hold=(1.-S(k,.071,.242)) if i!=2 else 1.-S(k,.091,.303)
 if hold>.008:
  p=cam.jet(0.,0.,r)
  strip(v,p,.62*w*clear(pin,p),under,energy*hold*.895)
 time=S(k,.098,.482)
 arcs=[(-1.04,.672,.121),(.83,2.28,.033),(2.54,3.87,-.144),(4.05,5.04,.102)]
 for j,(x,y,m) in enumerate(arcs):
  x+=m*time+.122*time+.35*i
  y+=m*time-.097*time+.35*i
  if y<=x:continue
  sweep,taper=angles(97)
  a=x+(y-x)*sweep
  ca=np.cos(a)
  sa=np.sin(a)
  crest=cam.point(r*ca,r*sa)
  ink=w*taper*clear(pin,crest)
  level=energy*(.9+.1*hold)
  if i==0:
   # A wider translucent base under a thinner cornflower ridge.
   strip(v,crest,ink*(2.3+.487*age),0xff99c8f2,.557*level)
   strip(v,crest,ink,under,.966*level)
   p=cam.point((r-1.8)*ca,(r-1.8)*sa,2.1*f)
   strip(v,p,ink*.615,WH,.977*level)
  elif i==1:
   strip(v,crest,ink*1.32,under,.867*level)
   strip(v,crest-1.65j*f,.5*ink,WH,.87*level)
  else:
   strip(v,crest,ink*1.44,under,.755*level)
   strip(v,crest+1.4j*f,ink*.587,C,.89*level)

def skyshine(v,cam,t,Q):
 u=t-LAND
 r,col,w=halo(t)
 if not w:return
 rim=cam.jet(0.,0.,r)
 p=polygon([xy(z)for z in rim])
 if cam.pitch>89.995:v.dot(.0,.0,r,col,w)
 else:v.path(p,col,0.,w)
 s=S(u,.211,.352)*(1.-S(u,.401,.601))
 if s<.001:return
 with v.at():
  v.clipshape(p)
  field(v,14.,-.51*r*cam.pitch/70.,r*.91,.61*r,WH,s*.391)
  field(v,-.51*r,.45*r,r*.73,r*.66,0xff4c88e2,s*.184)
