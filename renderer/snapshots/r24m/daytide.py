"""Push through the cornea. The wake behind the ferry lifts as white linen."""
from night import *
from afterglow import Bay
from coastline import ferry
from moonwake import blend
import eyedream
import dawneye as dawn
from linen import Bolt,patch
import linen
LEFT=155.48
RIGHT=156.43
LIFT=156.226
def pair(z):return z.real,z.imag
class Daybreak(Bay):
 def __init__(self,t):
  d=dawn.cues(t)
  super().__init__(t,d)
  a,b,z=dawn.camera(t)
  self.eye=a-z*d.x+(b+z*d.y)*1j
  self.z=z
  s=t-LIFT
  self.elapsed=s
  # Scale in octaves. Begin before the handoff of the reflection.
  self.mag=5.18**S(s,-.746,.144)**1.431
  self.center=lerp(self.eye,970.+553j,S(s,-.443,.083))
  self.shade=S(s,-.618,-.128)
  self.fade=S(s,-.549,-.213)
  self.waterline=lerp(self.at(0,0).imag,864.,S(s,-.082,.199))
  self.q=S(s,-.475,-.057)
 def at(self,a,b):return self.eye-self.z*complex(*self.point(a,b)).conjugate()
 def suntrack(self):
  s=self.elapsed
  tilt=S(s,-.495,-.089)
  solar=self.at(*self.sun()[:2])
  x=solar.real-255.*tilt
  y=lerp(solar.imag,453.,tilt)
  y+=51.*S(s,-.481,-.108)
  return x,y,74.6+48.*tilt
 def liner(self):
  s=self.elapsed
  t=self.t
  z=self.z
  where=self.at(*self.ship())
  x=where.real-205.*S(s,-.39,.067)
  y=lerp(where.imag,self.waterline+69.+3.*sin((t-154.31)*4.3+.2),self.fade)
  a=-self.azimuth(*self.ship())*(1.-self.q)
  k=.367*z*(1.+self.q*1.286)
  return x,y,a,k
 def silver(self):return 1190.-273.*S(self.elapsed,-.51,-.078)+477.*S(self.elapsed,-.055,.561)
 def sparkle(self,v):
  h=1.-S(self.elapsed,-.531,-.311)
  if h<.0004:return
  with v.at(0.,0.,1./self.mag):
   blend(v,h,self.shine)
 def sky(self,v):
  from h_sail import sea_line
  s=self.elapsed
  t=self.t
  v.all(D)
  h=self.fade
  stars(v,s-1.575,81,178,C,21,h,((104,178,1376,687),))
  if h<1.:
   with v.at(*pair(self.eye),-self.z,0.,self.z):
    blend(v,1.-h,self.pupil)
  if s<.039:
   x,y,rad=self.suntrack()
   u=np.linspace(0.,tau,111)
   q=np.stack([x-rad*np.sin(u),y+rad*np.cos(u)],-1)
   if h<1.:
    p=np.array(self.disc(*self.sun()))*[-self.z,self.z]+np.array(pair(self.eye))
    q=lerp(p,q,h)
   v.poly(q,P,close=True)
  if h<1.:
   raw=np.array(self.contour(0.))*[-self.z,self.z]+np.array(pair(self.eye))
   verts=raw[::-1]
   lift=(1.-h)*(verts[:,1]-self.waterline)
   edge=np.stack([verts[:,0],self.waterline+lift],-1)
   # Continue each tangent with decaying slope as the horizon unrolls.
   def extend(i,d):
    bend=(edge[i,1]-edge[i+d,1])/(edge[i,0]-edge[i+d,0])
    u=np.linspace(0.,1.,29)[1:]
    return list(zip(edge[i,0]-d*1000*u,edge[i,1]-d*bend*166*(1.-np.exp(-u*1000./166))))
   rim=[*extend(0,1)[::-1],*edge,*extend(-1,-1)]
   v.poly([*rim,(2100.,1420.),(-100.,1420.)],mix(U,MN,h),close=True)
   v.poly(rim,mix(L,SB,h),lerp(2.3*self.z,3.,h),.9-.16*h)
   with v.at(*pair(self.eye),-self.z,0.,self.z):
    blend(v,1.-h,self.stripes)
   blend(v,h,sea_line,s-1.575,self.waterline,self.silver(),True)
  else:sea_line(v,s-1.575,self.waterline,self.silver())
  if s<-.071:self.hull(v)
 def hull(self,v):
  t=self.t
  x,y,a,k=self.liner()
  class City:
   u=t-154.18
   ferry=(0.,0.)
  with v.at(x,y,-k,a,k):ferry(v,City)
 def pupil(self,v):
  v.dot(-6,122,177,U)
  v.dot(0,-16,self.d.pupil,N)
 def face(self,v,t,d):
  if self.fade<=0. and self.mag<=1.:return super().face(v,t,d)
  with v.at(d.x,d.y):
   v.dot(0.,0.,207.5,N)
   with v.at():
    v.disc(0.,0.,205.)
    with v.at(0.,0.,-1./(self.mag*self.z),0,1./(self.mag*self.z)):
     v.c.translate(*pair(-self.center))
     self.sky(v)
    self.sparkle(v)
   v.dot(0.,0.,207.5,N,1.,11.)
 def camera(self,v):
  t=self.t
  s=self.elapsed
  rad=742.+485.*S(s,-.134,.116)
  hub=lerp(eyedream.MARK,964.+544j,S(s,-.133,.108))
  v.all(mix(MN,D,S(s,-.331,.108)))
  if s<.101:
   with v.at():
    v.disc(*pair(hub),rad)
    v.c.saveLayerAlpha(None,255)
    v.all(L)
    with v.at(*pair(self.center),self.mag):
     v.c.translate(*pair(-self.eye))
     dawn.actor(v,t,self.d,self.face)
    if self.shade>0.:
     # Only the crescent visible between the lids is the mirror.
     with v.at(*pair(self.center),-self.z*self.mag,0.,self.z*self.mag):
      v.c.translate(-self.d.x,-self.d.y)
      up,lo=dawn.guides(self.d)
      lids=shape(tuple(dawn.eye._L),up.letter(),lo.letter(False),())
      pupil=sk.Path()
      pupil.addCircle(self.d.x,self.d.y,202.1)
      v.clipshape(sk.Op(pupil,lids,sk.PathOp.kIntersect_PathOp),True)
      h=self.shade
      v.all(mix(U,D,S(h,.487,1.)),1.-(1.-h)**1.362)
    v.end()
  else:self.sky(v)
  with v.at(-49.*S(s,-.119,-.068),0.):
   blend(v,1.-S(s,-.14,-.065),eyedream.golden,t)
   blend(v,1.-S(s,-.135,-.073),eyedream.letters)

 def shot(self,v):
  self.camera(v)
  s=self.elapsed
  if s<-.485:return
  if s>=.057:patch(v,Bolt(s));return
  l=Plume(self)
  v.poly(l.edges(),C,a=S(s,-.485,-.418))
  thread(v,l,s)
  h=S(s,-.127,.042)
  if h>0.:
   linen.hem(v,l,h)
   for j in (-1,1):blend(v,h,linen.flower,l,j)
  if s>-.068:linen.typeface(v,l,s)

def ease2(r):
 q=np.clip(r,0.,1.)
 return q*q*(3.-2.*q)
class Plume(Bolt):
 """The leading and trailing edges share abscissae until the near edge turns."""
 def __init__(self,world):
  super().__init__(world.elapsed)
  self.world=world
 def map(self,f,k):
  f,k=np.broadcast_arrays(f,k)
  t=self.t
  x,y,r,z=self.world.liner()
  ax,ay=np.moveaxis(super().map(f,k),-1,0)
  u=.5+k*.5
  d=1.-f
  gr=S(t,-.503,-.285)
  # Narrow wake. By the time its trailing edge folds, let the tip
  # ride on the swell while the heel still touches the liner.
  px=x+z*(74.+(144.+154.*gr)*f)
  y0=y-z*(4.+8.*f+gr*10.*np.sin(tau*f-4.*t))
  girth=np.maximum(0.,np.sin(f*pi))**.7
  py=y0+z*k*(.56+girth*(3.+gr*12.))
  # Width travels out on the bow of the gust. Lift propagates upstream.
  m=S(t,-.334,.038)
  start=-.304-.147*f
  n=ease2((t-start)/(.056-start))
  by=lerp(py,ay,n)
  bx=lerp(px,ax,m)
  wave=event(t,-.471,.363)
  shaft=.5-.5*k
  lip=np.exp(-((f-.717+.54*(t+.313))/.183)**2)
  lift=wave*shaft**1.28
  by-=lift*(41.*lip+14.*girth)
  bx+=wave*(4.*np.sin(u*pi))*f*f
  by+=wave*(6.*np.sin(tau*f*1.39-10.*(t+.431)))*girth
  bow=event(t,-.298,.344)
  width=1.-k*k
  # Radiused leading edge.
  bx-=bow*width*d**1.6*14.
  bx+=lift*(-9.*lip+4.*f)
  return np.stack([bx,by],-1)

def thread(v,l,s):
 t=np.linspace(0,1,95)
 for i in range(2):
  sign=2.*i-1.
  # Width in k units. Threads meet the top and bottom seams.
  fill=S(s,-.392+.044*i,-.071+.019*i)
  align=S(s,-.289-.027*i,-.044+.023*i)
  h=S(s,-.439+.013*i,-.308+.012*i)*(1.-S(s,-.083+.019*i,.023+.009*i))
  if h<.001:continue
  f0=lerp((.257,.068)[i],.03,fill)
  f1=lerp((.943,.741)[i],.97,fill)
  f=lerp(f0,f1,t)
  start=(.476,.386)[i]+.102*np.sin(1.57*pi*t+2.15*i)
  k=sign*lerp(start,.862,align)
  d=lerp(.136-.031*i,.0089,align)*np.sin(pi*t)**lerp(.67,.21,align)
  v.poly([*l.map(f,k+d),*l.map(f,k-d)[::-1]],mix(SB,L,S(s,-.339+.033*i,-.064+.021*i)),a=h)

def cross(v):
 if v.t<LEFT:eyedream.wake(v)
 else:Daybreak(v.t).shot(v)
