"""Amber to moonlight. The same keeper's lamp, two levels of scatter.
Keep the red cap and a single stripe on the post even on the far side.
"""
from paper import *
from cape28 import Lantern
from relay import pool,ray,tint,wavelet
from dataclasses import dataclass
import coastline,throughtrain,ns_harbor as evening
@dataclass(frozen=True)
class Light:
 path:float=.92
 haze:float=.78
 glow:float=.98
 veil:float=.995
 length:float=.934
 crest:float=.781
 pupil:float=.93
 day:float=.94
mood=Light()
def rock(v,l):
 # The pier occludes the broken image of the band below it.
 v.poly([(-92.,188.),(-58.,154.),(-2.,149.),(96.,173.),(280.,176.),(304.,183.)],D)
 if l.wide:return
 s=l.lit
 with v.at(.0,163.,s,0,1.):
  v.poly([(-25.,-2.),(-52.,-1.),(-78.,8.),(-38.,6.),(-19.,3.)],N)
  v.poly([(19.,-.2),(43.,-.3),(80.,7.),(37.,4.)],0xff274279,a=.75)
  v.line(34.1,.831,47.86,2.17,0xff7ba0cc,1.24,.757)
  v.line(37.,3.16,56.32,4.22,0xff5881bb,1.07,.756)
  v.line(42.18,5.7,59.01,6.01,0xff365990,1.3,.895)
def cone(v,l,day=False):
 # Direction and vertical divergence are reprojected from the actual
 # rotating light. In profile the illuminated haze is a long ribbon.
 # Crossing the camera, the beam is exchanged for the specular core.
 if abs(l.spin)<.043:return
 tau0=.211 if day else .996
 path= (.73 if day else 1.)*mood.length
 distance=868.*path
 end=l.source+l.axis*distance
 a,b=l.p(*end)
 x,y=l.pivot
 if abs(a-x)<3.:return
 amp=mood.haze*tau0*S(abs(l.spin),.043,.336)*(.742+.258*S(l.aim,-.831,.622))
 if amp<.008:return
 beam=sk.Paint(AntiAlias=True)
 # Edge envelopes keep a clear centre with a slight halo. The
 # distant end is allowed to close into the humid air.
 top=[l.p(*(end+[0.,0.,h])) for h in (79.*path,69.*path,42.*path)]
 bot=[l.p(*(end-[0.,0.,h])) for h in (79.*path,69.*path,55.*path)]
 for i,(up,down,w,f) in enumerate(zip(top,bot,(8.6,7.,3.57),(.066,.176,.071))):
  a0=amp*f
  c=0xfffff2c1 if i==2 else 0xfffff2d1
  beam.setShader(sk.GradientShader.MakeLinear([(x,y),(a,b)],
             [tint(c,m*a0)for m in (1.,.81,.504,.222,.0)],[.0,.178,.418,.665,1.]))
  v.c.drawPath(shape((x,y-w),up,down,(x,y+w),()),beam)
def core(v,l,day=False):
 peak=l.flash
 n=l.aim
 m=1. if day else .391
 weight=(.277+.723*S(n,-.131,.981))
 x,y=l.pivot
 x*=.728
 warm=0xffffe19a
 amp=mood.glow*(.86 if day else 1.)
 dose=(.205+.795*peak)*amp
 if day:
  dose*=S(n,.317,.894)
  weight*=S(n,.091,.786)
 with v.at(x,y):
  pool(v,.0,.0,96.,78.,P,.199*dose)
  pool(v,.0,.0,52.,53.,warm,.486*dose)
  pool(v,.0,.0,27.,23.,C,.481*dose)
  if peak>.006:
   v.oval(0.,0.,52.*peak,2.687,C,.81*peak*amp)
   if not day:
    v.dot(.0,.0,35.+11.*peak,C,.148*peak*amp,1.39)
    v.arc(.0,.0,41.+15.87*peak,192.-26.*peak,51.,P,1.13,.261*peak*amp)
  if peak>0 or weight>.0:
   ray(v,.0,.0,(5.31*weight+(13.4 if day else 18.43)*peak)*mood.pupil,amp*weight,4.2 if day else 3.6,.917)
def wet(v,q,l):
 u=q.u
 a=throughtrain.dawn(v.t) if v.t<10. else (throughtrain.ride(v.t) if not l.wide else .394)
 a*=mood.path
 if a<.012:return
 h=l.onwater
 # Cold broken strokes closest to the footing have the tower's
 # projected width. The red stripe, then the clear lantern follow.
 with v.at(.0,196.):
  pool(v,.0,22.,36.6,79.,0xff173882,.184*a)
  if h>.01:pool(v,l.pivot[0]*.314,105.,35.,119.,0xffffdd97,.217*h*a)
  for i in range(19):
   k=i/19.
   phase=2.27*i+(2.417+.58*sin(i*7.431))*u
   z=.506+.49*cos(phase)
   px=sin(i*2.3999+1.291)*(7.+24.*k)+3.9*cos(phase)
   py=6.+145.*k**1.318+1.741*sin(phase)
   w=(22.+29.*z)*(1.-.283*k)
   hot= i in (9,10,11)
   color=D if i<3 else R if hot else (C if i%3 else D)
   bright=a*(.52+.481*z)*(.64 if i<3 else (.484 if not hot else .713))*(1.-.267*k)
   wavelet(v,px,py,w*.86,3.36+3.68*k,color,bright)
   if i>12 and h>.01:
    wavelet(v,px-l.spin*4.19,py+2.33,w*.713,4.611,0xffffdf92,a*h*(.44+.552*z))
def day(v,q):
 if not (3.914<v.t<7.84 or 42.812<v.t<50.):return prior(v,q)
 x,y=q.pier
 mode='harbour' if v.t<10. else ('shore' if x==0. and y==0. else 'window')
 l=Lantern(mode,v.t)
 v.oval(x+108,y+24,314,7,D,.4)
 v.oval(x+6,y+33,83,4,C,.91)
 with v.at(x,y-188.57,1.09):
  wet(v,q,l)
  rock(v,l)
  if not l.wide and l.aim<=0.:cone(v,l,True)
  l.tower(v)
  if not l.wide and l.aim>0.:cone(v,l,True)
  core(v,l,True)
 for j in range(5):
  xx=x+38.+j*29.+9.*sin(j+4.6*q.u)
  v.bar(xx,y+53.+7.*sin(j*5.+q.u),34.-3.*j,.0,C if j%2 else N,2.4,.5)
def houses(v,q,l):
 v.poly([(-118.,190.),(-67.,165.),(91.,157.),(142.,167.),(248.,162.),(389.,158.),(438.,143.),
   (507.,122.),(569.,121.),(645.,102.),(661.,190.)],D)
 v.poly([(175.,172.),(298.,151.),(368.,159.),(469.,141.),(613.,84.),(655.,94.),(652.,189.),(398.,179.)],D)
 rock(v,l)
 for j,(x,w,y) in enumerate(((89.,29.,24.),(121.,31.,33.),(148.,21.,25.))):
  v.poly([(x-w*.5,172.),(x-w*.5,172.-y),(x,163.-y),(x+w*.5,172.-y),(x+w*.5,172.)],D)
  v.line(x-w*.5,172.-y,x,163.-y,0xff5176af,1.5,.86)
  v.sq(x-4.,182.-y,5.,6.,P,1.12,.886)
  if w>24:v.sq(x+4.,182.-y,5.,6.,C,1.12,.63)
  pool(v,x-3.,182.-y,9.,13.,P,mood.crest*(.176+.079*cos(j*1.63+q.u*1.9)))
class Shore:
 def __init__(self,q,l):
  self.origin=q
  self.flare=lerp(q.flare,l.onwater,.83)
 def __getattr__(self,k):return getattr(self.origin,k)
def night(v,q):
 l=Lantern('moon',q.t)
 evening.lagoon(v,Shore(q,l))
 tx,ty=q.lamp.real,q.lamp.imag
 with v.at(tx,ty,1.15*q.scale):
  if l.aim<=0.:cone(v,l)
  houses(v,q,l)
  l.tower(v)
  if l.aim>0.:cone(v,l)
  core(v,l)
def install():
 global prior
 if getattr(coastline,'_gentian28',False):return
 prior=coastline.rock
 coastline.rock=day
 coastline._gentian28=True
 evening.city=night
