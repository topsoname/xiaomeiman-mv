"""The gust crosses the clock. A single pin rests on the two heads in turn.
Avoid the two long dissolves of the old red drawing, which made two contours."""
from paper import *
from functools import lru_cache
import sys
import citrine41 as pin,tradewind41 as f
import breeze6_pearl as pearl
from breeze6_stage import snap,girl
release=66.644
seat=67.532
@lru_cache(1)
def bed():
 rings=np.exp(1j*np.arange(49)*2.*np.pi/49.)
 nodes=[(743.,200.,28.41),(771.,239.,29.26),(747.,282.,29.12),
        (693.4,272.6,30.14),(692.,218.1,28.86),(728.,243.,50.07)]
 return tuple(np.ravel([x+1j*y+r*rings for x,y,r in nodes]))
def anchor(v,q):
 z=pearl.points(q,bed())
 p=sk.Path()
 for a in np.stack([z.real,z.imag],axis=1).reshape(-1,49,2):
  p.addPath(pin.pathxy(a,True))
 v.path(p,0xff122447)
def shade(v,cast,a):
 if a<.002:return
 path=sk.Path()
 for s in cast:path.addPath(pin.pathxy(s,True))
 v.path(path,0xff051432,a=.51*f.dress.bias*a)
def charm(v,t,k,data):
 m,L,cast=data;c,A=f.f.silhouette(m)
 a=f.strength(t,k)
 sun=(event(t,64.379,1.28)+.72*event(t,65.852,.71)+event(t,67.106,1.03)+.51*event(t,69.343,1.03))
 # Arrange the three near-side meetings while the clip turns through
 # the plane of the lens. The shared perimeter is painted exactly once.
 order=(0,4,1,2,3) if t<=67.072 else (4,0,3,1,2)
 a*=1.-.994*event(t,66.982,.18)
 return pin.shell(v,m,L,c,A,f.dress,sun,order,a)
def act(k,provider=f.model,lens=f.lens):
 base=girl.Surface.act
 hair=pin.hair
 portrait=hair.Head.draw
 pose=hair.Head.place
 oldover=pearl.over
 def profile(self,v,q):
  base(self,v,q)
  if not 64.04<q.t<67.157:return
  # Cover only the underlying printed flower, following the same gust
  # as the surface of the hair even on the two edge-on frames.
  anchor(v,q)
  if q.t>=release:return
  data=provider(q.t,k)
  shade(v,data[2],f.shadelevel(q.t,k))
  charm(v,q.t,k,data)
  oldover(v,q,k.tuck*(1.-S(q.t,66.49,66.756)))
 girl.Surface.act=profile
 pearl.flower=pearl.over=lambda *args:None
 def bridge(v,t,z):
  if not release<=t<seat:return
  data=provider(t,k)
  offset,magnify=lens(t,k)
  # Physically re-seat on the receiving drawing just before the next
  # exposure. Use its exact optical centre rather than interpolating the
  # two independently sampled drawing pivots through the hand-off.
  if t<66.741:
   x0,y0,b=snap.bay.framing(t)
   factor=S(t,66.704,66.741)
   offset=lerp(np.array([x0,y0]),offset,factor)
   magnify=lerp(b,magnify,factor)
  if t>67.413:
   h,b=snap.placement(snap.second_rig(t),t)
   factor=S(t,67.413,67.484)
   offset=lerp(offset,np.array([h.real,h.imag]),factor)
   magnify=lerp(magnify,b,factor)
  with v.at(*offset,magnify):
   shade(v,data[2],f.shadelevel(t,k))
   under=charm(v,t,k,data)
   if t<66.756:oldover(v,girl.Pose(t),k.tuck*(1.-S(t,66.49,66.756)))
   if t>67.317:
    j=S(t,67.317,67.492)
    with snap.bay.wash(v,j):
     pin.strands(v,snap.second_rig(t),f.dress,under)
 prior=snap.change
 def page(v,t,x,y,r):
  prior(v,t,x,y,r)
  if release<=t<seat:bridge(v,t,None)
 snap.petals=lambda *args:None
 snap.change=page
 import breeze6_cloud as clouds
 earlier=clouds.change
 def daylight(v,t,x,y,r):
  earlier(v,t,x,y,r)
  if release<=t<seat:bridge(v,t,None)
 clouds.change=daylight
 if 'fable26'not in sys.modules:return
 mod=sys.modules['fable26']
 second=mod.second_rig
 def schedule(t):
  q=second(t)
  q.rise41=t
  return q
 mod.second_rig=snap.second_rig=schedule
 def tag(self,q):
  self.vestige41=q
  return pose(self,q)
 def printgirl(self,canvas,points,art,*args):
  portrait(self,canvas,points,art,*args)
  q=self.vestige41
  t=getattr(q,'rise41',.0)
  if not 67.04<t<70.92:return
  v=Paper(canvas,t)
  pin.bed(v,q)
  if t<seat:return
  data=provider(t,k)
  shade(v,data[2],f.shadelevel(t,k))
  under=charm(v,t,k,data)
  pin.strands(v,q,f.dress,under)
 hair.Head.draw=printgirl
 hair.Head.place=tag
def install():act(f.styles[9])
