"""A single second written by light. The six field stars keep their
exact still time. The upper and lower edges of that second are shared
with the click on the sound track and with the lunar cradle."""
from paper import *
from relay import tint,pool
from dataclasses import dataclass
from pathlib import Path
from functools import lru_cache
import secondhand as second
import moonwake as cradle
import numpy as np,hashlib
from math import atan2,degrees
FIRE=150.625
SLEEP=151.625
@dataclass(frozen=True)
class Style:
 diffuse:float=.76
 rim:float=.953
 sweep:float=.814
 length:float=1.
 lit:float=.722
 reed:float=1.
 bob:float=.704
 point:float=.81
 charge:float=.0
 handoff:float=.0
 seed:float=.0
shapeLight=Style()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(1)
def box():
 p=Path(__file__).resolve()
 z=p.parent/'blender'
 data=z/'CaseLight01-lit.npz'
 assert digest(data)=='e199bd849100fbdbefe0c8edf0407a45eb8003f9a43c0851b08a718562e18155'
 with np.load(data)as file:
  ticks=file['read'];chain=file['points']
  assert file['residual'].max()<.002 and np.all(np.argmax(ticks[:-1:8],1)==np.arange(60))
  # The surface is rotationally symmetric. Measure radial response on
  # the right meridian for both pieces, through the centre of the lamp.
  gleam=[]
  for i in range(2):
   knots=file['glint'][96:145,i,:]
   a=knots.max(1)
   r=np.sum(knots*file['radius'][i],axis=1)/np.maximum(1.e-14,knots.sum(1))
   gleam.append((r[24],a/a[24]))
 return chain,ticks,gleam
def sample(t):
 phase=sat(t-FIRE)
 n=480.*phase
 i=min(int(n),479);w=n-i
 path,fibers,gleam=box()
 x,y=lerp(path[i],path[i+1],w)
 direction=degrees(atan2(y-536.,x-960.))
 return phase,direction,lerp(fibers[i],fibers[i+1],w),gleam
def gradient(v,angle,r,amp,g,points,gap,colour,widen=1.):
 if amp<=.002:return
 col=[tint(colour,min(1.,amp*j)) for j in points]
 col[-1]=col[0]=tint(colour,0.)
 shader=sk.GradientShader.MakeSweep(0.,0.,col,None,sk.TileMode.kClamp,180.-18.*widen,180.+18.*widen)
 p=sk.Paint(pm(P,1.,g))
 p.setShader(shader)
 bound=xywh(0.,0.,r*2.,r*2.)
 with v.at(.0,.0,1.,angle-180.):
  for a in range(4):
   v.c.drawArc(bound,-90.+90.*a-angle+180.-gap,2.*gap,False,p)
def glass(v,t,r,q):
 step,angle,light,gleam=q
 profile=shapeLight
 a=S(step,.0,.034)*(1.-S(step,.961,1.))
 if a<.001:return
 px,py=pt(.0,.0,r,angle)
 b=profile.diffuse*a
 pool(v,px,py,110.,110.,P,.104*b)
 pool(v,px,py,49.24,49.24,0xffffc36d,.34*b)
 pool(v,px,py,17.,17.,C,.43*b)
 with v.at(px,py,1.,angle):
  pool(v,0.,0.,8.,43.,WH,.218*b)
  v.oval(.0,.0,6.38,18.,C,.53*profile.point*a)
  # The tip falls across the raised shoulder of the inner mount,
  # clearest when it comes to rest on the lower star.
  distance=min(abs(((angle+90.)%90.)-45.),45.)
  k=S(distance,22.,45.)
  transfer=profile.charge*a*k*(.26+.74*S(step,.37,.48)*(1.-S(step,.53,.6)))
  if transfer>.006:
   pool(v,-17.,-.41,32.,16.,P,.53*transfer)
   v.oval(-14.,0.,44.,3.51,C,.69*transfer)
 for i,(rad,pts)in enumerate(gleam):
  power=profile.rim*a*(1.-i*.202)
  gap=(36.,24.8)[i]
  g=profile.reed*(4.728-1.316*i)
  gradient(v,angle,rad,.84*power,g,pts,gap,P,1.66*profile.length)
  gradient(v,angle,rad,power,g*.617,pts,gap,WH,profile.length)
 for i,intensity in enumerate(light):
  tick=a*profile.lit*float(intensity)
  if tick<.014:continue
  A=-90.+6.*i
  foot=416.
  span=42. if i%5==0 else 16.
  s1=pt(.0,.0,foot,A);s2=pt(.0,.0,foot-span,A)
  pool(v,*s1,29.,29.,P,.22*tick)
  v.line(*s1,*s2,P,5.34 if i%5==0 else 2.62,.855*tick)
  v.line(*s1,*pt(.0,.0,foot-.46*span,A),WH,3.8 if i%5==0 else 1.981,tick*.871)
 with v.at(.0,.0,1.,angle):
  # A sliver of clear light lingers just behind the advancing tip.
  f=min(1.,step/.071)
  for j in range(6):
   length=18.*f*(1.-.14*j)
   v.arc(.0,.0,r,-length,length,C,7.7-j*.36,.216*profile.sweep*a)
  v.dot(r,.0,5.61,C,profile.point*a)
def spark(v,t):
 fade=shapeLight.handoff
 a=S(t,151.053,151.13)*(1.-S(t,151.174+fade*.294,151.832))
 if a<.001:return
 amt=shapeLight.bob*a
 if t<SLEEP:x,y,r=960.,995.,19.3
 else:
  u=t-SLEEP;m=cradle.k.pose(u)
  hub,r0,_=cradle.travel(u,m)
  p,_,_=cradle.train(u,m,hub,r0)
  x,y=p.real,p.imag;r=19.3+25.7*S(u,.032,.473)
 pool(v,x,y,2.81*r,2.72*r,P,.27*amt)
 pool(v,x,y,1.415*r,1.45*r,P,.532*amt)
 v.star(x,y,.927*r,C,.56*amt,.0,1.086)
 v.dot(x,y,3.83,WH,amt)
class Tip:
 def __init__(self,v):self.v=v
 def __getattr__(self,k):return getattr(self.v,k)
 def dot(self,x,y,r,*args,**kw):
  if r!=5.57:return self.v.dot(x,y,r,*args,**kw)
def install():
 if getattr(second,'_slip35',False):return
 base=second.dialface;old=second.minute
 def dial(v,t):
  if not FIRE<=t<SLEEP:return base(v,t)
  base(Tip(v),t)
  spark(v,t)
  if shapeLight.seed:
   a=S(t,FIRE,FIRE+.052)*(1.-S(t,FIRE+.13,FIRE+.264))
   pool(v,960.,63.,58.,46.,P,shapeLight.seed*.29*a)
 def rim(v,x,y,r,u):
  if not isinstance(v,Tip):return old(v,x,y,r,u)
  q=sample(v.t)
  if 0.<q[0]<.0055:
   # The round cap opens between the boundary and the first exposure.
   v.c.saveLayerAlpha(None,round(255.*S(q[0],.0,.0055)))
   old(v.v,x,y,r,q[0]);v.end()
  else:old(v.v,x,y,r,q[0])
  glass(v.v,v.t,r,q)
 second.minute=rim;second.dialface=dial
 previous=cradle.sleep
 def sleep(v,*a,**kw):
  p=previous(v,*a,**kw)
  if SLEEP<=v.t<151.84:spark(v,v.t)
  return p
 cradle.sleep=sleep
 second._slip35=True
