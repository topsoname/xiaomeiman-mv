"""A small enamel pin. Use the moving key from Carnelian01.blend, not a
baked image. The original silhouette, irregular lobe lengths and ink survive.
Both 3D and 2D take their cues from the same clock, at the ray's centre time."""
from paper import *
import json,hashlib
from pathlib import Path
import motion,sunblink,crossover,accordions
from softstop26 import e
import numpy as np
import os
from relay import pool
folder=Path(__file__).parent/'blender'
def read(fn,digest):
 b=(folder/fn).read_bytes()
 if hashlib.sha256(b).hexdigest()!=digest:raise IOError(fn)
 return json.loads(b)
axes=read('Carnelian01-light.json','a8ae4aad4a18be5fd0b4a88a25181660351974041cb6e968bb70317b8411ba60')
guides=read('FiligreeGauge01.json','a99c4bc88c9b6aefe6a3dee117a97352fdbb78090fe7e94619f36f539cbe78b8')
EXPOSE=float(os.environ.get('ENAMEL26','1'))
first=11276
axes=np.array([axes[str(n)]for n in range(11276,11467)],np.float64)
for sample in guides.values():sample['rows']=np.array(sample['rows'],np.float64)
def at(t,a,n):
 q=max(.0,min(float(len(a)-1)-.00001,t*60.-n))
 j=int(q);u=q-j
 return a[j]*(1.-u)+a[j+1]*u
def data(t):
 return at(t,axes,first)
def ring(v,diam,lamps,strength,t):
 # Curved enamel fillet on the ivory hub.
 with v.at(.0,.0,diam[0]/32.,.0,diam[1]/32.):
  v.arc(.0,.0,16.3,-7.,142.,0xffd74124,3.15,.54*strength)
  sx,sy,_=lamps[-1][2]
  v.curve([(-6.98,12.72),(3.96,14.5,11.2,7.,12.65,-4.),
      (16.47,5.76,9.2,17.15,-6.98,12.72),()],0xffffba75,0.,.796*strength)
  v.oval(-4.6+15.*sx,-2.197-8.765*sy,10.84,8.57,WH,.909*strength)
  # The last bit of the shutter glint decays, leaving ivory, not a light bulb.
  g=e(t,188.018,188.131,188.731)+.371*e(t,189.447,189.688,190.263)
  if g>.001:pool(v,-4.,-4.,27.,27.,0xffffe487,.779*g*strength)
def facet(v,t,lamps,tips,diam,strength):
 if strength<=.0001:return
 strength*=EXPOSE
 for i,(radius,roll) in enumerate(zip(tips[::2],tips[1::2])):
  L,V,H,s=lamps[i];x,y,z=H
  # Convert the 3-D specular point to angular distance on a hand-shaped lobe.
  ang=degrees(atan2(x/.354,y/.474))
  shift=sin(radians(ang));up=cos(radians(ang))
  incidence=sat((L[2]-.16)*1.25)
  q=sat((up+.389)*1.02)*(.65+.35*incidence)
  with v.at(.0,.0,radius/73.,roll+90.):
   # Matte, darker corner at each tucked-in base. Shade favours the trailing edge.
   sgn=1. if L[0]<=.0 else -1.
   with v.at(.0,.0,sgn,.0,1.):
    tone=(.432-.181*up)*strength
    v.curve([(3.2,-17.3),(14.,-22.,16.4,-24.7,19.2,-32.3),
         (16.8,-22.5,12.6,-19.35,11.7,-13.2),(7.8,-14.,4.4,-16.4,3.2,-17.3),()],
         0xffce3425,.0,tone)
   # Just two ink widths on the far petals, broadening towards the light.
   if q>.003:
    with v.at(shift*12.,-41.-(5.2+10.4*up),.83+.116*up,ang*.76):
     c=.442+.381*q
     v.curve([(-15.,-1.),(-10.,-12.9,5.,-17.5,15.6,-6.8),
        (5.6,-11.9,-7.2,-9.5,-15.,-1.),()],0xffffb25e,.0,strength*q*c)
     v.curve([(-9.,-7.3),(-6.64,-11.4,-2.36,-12.9,3.9,-12.27),
          (.0,-11.98,-6.,-9.65,-9.,-7.3),()],0xffffe4a2,.0,strength*q*(.587+.213*incidence))
   # Very short bounce, blue side light fails softly.
   if up<.064:
    v.curve([(-11.,-63.1),(-4.,-68.,8.,-67.,15.,-59.),
        (9.,-70.,-.0,-71.,-11.,-63.),()],0xffff8863,.0,strength*.396*sat(-up+.06))
 ring(v,diam,lamps,strength,t)

def profile(v,t,name):
 ref=guides[name]
 x,y,w,h,*tips=at(t,ref['rows'],ref['first'])
 strength=S(t,188.021,188.109)
 with v.at(x+.5,y+.5):
  facet(v,t,data(t),tips,(w,h),strength)
def crest(v,x):
 crown(v,x)
 with v.at(365.-3.*x,346.+5.*x,1.+.032*x,8.+5.*x,1.+.058*x):
  tips=[s for i in range(5)for s in (66.3,-90.+i*72.)]
  facet(v,v.t,data(v.t),tips,(29.96,29.96),1.)
def install():
 if getattr(motion,'_carmine26',False):return
 global crown
 motion._carmine26=True
 crown=sunblink.crown
 sunblink.crown=crest
 accordions.negative.cache_clear()
 crossover.matte.cache_clear()
 before=motion.draw_cel
 def ink(v,name,img,w,h,p,sampling,mirrored=False):
  yes=before(v,name,img,w,h,p,sampling,mirrored)
  if yes and name in guides and 188.0<v.t<191.129:
   with v.at(0.,0.,w/1254.,0.,h/1254.):
    profile(v,v.t,name)
  return yes
 motion.draw_cel=ink
