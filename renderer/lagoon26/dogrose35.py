"""Sea at midnight: keep the five original inked lobes. Guide the tiny
returned lights by Tenderlight01's six normals, from the same filament
at the same instant as the reflection on the sea and the lip of the jar."""
from paper import *
from carmine26 import read,facet,ring,at
from dataclasses import dataclass
import motion
from contextlib import contextmanager
from pathlib import Path
import numpy as np
a=read('PierRoute01.json','a9769ec089ca23555c6737b3008c2ed1e56738b027ed780f14793b14cf851a2d')
b=read('Tenderlight01-light.json','be75dfceb41c249cb19a5ca7d71ceb1b41c171aa7cc4c5164762feb3886d0018')
first=a['first']
lamps=np.array([b[str(n)] for n in range(first,a['last']+1)],dtype=float)
marks=np.array(a['marks'],dtype=float)
distance=np.array(a['guide'],dtype=float)[:,-1]
del a,b
@dataclass(frozen=True)
class Film:
 classic:bool=False
 gain:float=1.
 aimed:float=.766
 pearl:float=.931
 edge:float=.42
 lift:float=.095
 crest:float=.052
 size:float=1.
 imax:float=.833
lights=Film()
aperture=-1
@contextmanager
def show(form):
 global aperture
 earlier=aperture;aperture=int(form)
 try:yield
 finally:aperture=earlier
def returnlight(v,t,beam,tips,diam,mix,d):
 for j,(radius,roll) in enumerate(zip(tips[::2],tips[1::2])):
  key,eye,hit,world=beam[j]
  # The normal is returned in petal coordinates. The peak of specularity
  # is deliberately squeezed into a single tapered stroke, as in dry ink.
  x,y,z=hit
  x/=.354;y/=.474
  a=atan2(x,y)
  s,c=sin(a),cos(a)
  k=sat(key[1]*1.2+.069)
  hot=(1.-d.aimed)*sat(c+.362)+d.aimed*S(c+.257,.0,1.254)*(.52+.48*k)
  with v.at(.0,.0,radius/73.,roll+90.):
   if d.edge>.0001:
    # Broad, quiet turn-under. Blend the two cusps where the light moves
    # across the petal axis, rather than flipping the darker side.
    for flip in (-1.,1.):
     weight=(1.-c*.427)*(.5-.5*flip*key[0])*mix
     if weight<.009:continue
     with v.at(0.,0.,flip,.0,1.):
      v.curve([(4.5,-17.),(14.,-21.4,16.1,-28.9,19.5,-36.),
          (18.,-30.,15.,-21.2,12.1,-13.5),(10.,-13.7,6.1,-16.3,4.5,-17.),()],
          0xffb5282d,.0,d.edge*weight)
   if hot>.006:
    # Offset from the highlight centroid and shave a brighter short core.
    with v.at((4.6+2.7*c)*s,-40.8-13.1*c,(.728+.143*c)*d.size,degrees(a)*.734):
     if d.lift>.01:
      v.curve([(-12.,6.),(-22.,-7.9,-4.,-22.,14.5,-9.),(21.,3.,6.,11.,-1.,10.),
               (-6.,10.,-8.,8.,-12.,6.),()],0xffffb16a,.0,d.lift*mix*hot)
     v.curve([(-14.4,-.18),(-11.,-13.9,5.,-17.5,15.3,-6.6),
       (6.3,-11.3,-7.4,-8.7,-14.4,-.18),()],0xffffbd74,.0,mix*hot*d.imax)
     v.curve([(-10.74,-6.14),(-7.91,-11.44,-2.36,-13.1,5.19,-12.16),
       (.6,-11.12,-6.1,-9.01,-10.74,-6.14),()],0xffffefba,.0,mix*hot*.936)
   if d.crest>.01 and c<.0:
    v.curve([(-11.,-60.4),(-5.,-67.,7.,-66.1,13.,-59.7),
       (9.1,-69.,-.0,-70.,-11.,-60.4),()],0xffff9961,.0,mix*d.crest*(-c))
 ring(v,diam,beam,mix*d.pearl,t)
def hairpin(v,config=None):
 t=v.t
 d=config or lights
 if d.gain<.01 or not 128.407<t<130.476:return
 exposure=S(t,128.407,128.804)*(1.-S(t,130.0,130.474))
 exposure*=.42+.58*(1.-S(float(at(t,distance,first)),257.,387.))
 if aperture>=0:exposure=.982
 if exposure<.001:return
 ray=lamps[aperture] if aperture>=0 else at(t,lamps,first)
 x,y,w,h,*tips=at(t,marks,first)
 with v.at(x,y):
  if d.classic:facet(v,t,ray,tips,(w,h),d.gain*exposure)
  else:returnlight(v,t,ray,tips,(w,h),d.gain*exposure,d)
def install():
 if getattr(motion,'_dogrose35',False):return
 motion._dogrose35=True
 draw=motion.draw_cel
 def actor(v,name,img,w,h,p,sampling,mirrored=False):
  yes=draw(v,name,img,w,h,p,sampling,mirrored)
  if yes and name=='lunar' and 128.407<v.t<130.476:
   with v.at(.0,.0,w/1364.,.0,h/1153.):
    hairpin(v)
  return yes
 motion.draw_cel=actor
