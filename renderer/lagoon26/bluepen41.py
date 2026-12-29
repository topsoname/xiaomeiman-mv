"""Waterlines inked around the moving sections. The chin, taper and
indigo pleats share the sections used by the shaded side and the near fin."""
from paper import *
from dataclasses import dataclass
import voyage_whale as keel
@dataclass(frozen=True)
class Pen:
 press:float
 under:float
 drop:float
 run:float
 release:float
 span:int
 ribs:float
 entry:float
 exit:float
 gate:float=116.
pencils=[
 Pen(1.,.94,.55,68.,68.,119,.55,0.,110.),
 Pen(.922,.87,.558,41.,102.,129,.487,5.,84.),
 Pen(.96,.89,.492,47.,95.,131,.469,4.,81.),
 Pen(1.,.866,.585,39.,101.,139,.506,3.,84.),
 Pen(.875,.86,.641,35.,84.,124,.44,7.,54.),
 Pen(.97,.87,.602,51.,91.,137,.517,8.,79.),
 Pen(.99,1.012,.436,42.,103.,126,.493,6.,64.),
 Pen(.968,.92,.569,48.,91.,133,.511,6.,72.),
 Pen(.972,.913,.576,42.,93.,131,.521,4.,78.,103.),
 Pen(.96,.94,.563,39.,89.,128,.522,5.,73.,99.),
 Pen(.98,.907,.544,43.,96.,133,.558,5.,76.,104.),
 Pen(.99,.896,.58,42.,95.,131,.513,4.,70.,101.6)]
def sm(t,lo,hi):
 z=np.clip((t-lo)/(hi-lo),0.,1.)
 return z*z*(3-2*z)
def verts(path):
 return np.asarray([list(p)for p in path.getPoints(path.countPoints())])
def ink(v,path,width,ink,a=1.,start=True):
 live=np.r_[True,np.linalg.norm(np.diff(path,axis=0),axis=-1)>.0005]
 xy=path[live];h=width[live]*.5
 if len(xy)<3:return
 # Use the bisector of unit tangents, not the chord; the sections near
 # the snout are close together and have shorter projected distances.
 t=np.diff(xy,axis=0);t/=np.maximum(.0001,np.linalg.norm(t,axis=-1)[:,None])
 d=np.r_[t[0:1],t[:-1]+t[1:],t[-1:]]
 d/=np.maximum(.0001,np.linalg.norm(d,axis=-1)[:,None])
 n=h[:,None]*np.stack([-d[:,1],d[:,0]],axis=1)
 right=(xy-n)[::-1]
 if start:
  # The first point is under the outline, including the far cheek.
  u=np.linspace(0.,np.pi,13)[1:-1,None]
  cap=(xy[0]-np.sin(u)*d[0]*h[0]-np.cos(u)*n[0])
  right=np.r_[right,cap]
 v.path(keel.pathxy(np.r_[xy+n,right],True),ink,0.,a)
class Study:
 def __init__(self,v,q,tip):
  self.v=v;self.q=q;self.tip=tip
  self.lip=None;self.mark=0
 def __getattr__(self,k):return getattr(object.__getattribute__(self,"v"),k)
 def path(self,p,col,sw=0.,a=1.):
  v,q,k=self.v,self.q,self.tip
  if col!=q.ink or sw==0.:
   return v.path(p,col,sw,a)
  if abs(sw-q.stroke*.55)<1.e-5 and .5<a<.99:
   route=verts(p)
   i=6+q.start+3*self.mark+np.arange(len(route),dtype=float)
   self.mark+=1
   w=k.ribs*(.963+.082*np.sin((i-8.)*.058+self.mark*.21))
   lo=k.exit+self.mark*1.26
   hi=min(i[-1],k.gate-(self.mark-1)*.59)
   w*=(.36+.64*sm(i,i[0],i[0]+k.entry))*(1-sm(i,lo,hi))**.653
   seat=i<ceil(hi)+.01
   ink(v,route[seat],(w*q.stroke)[seat],col,a)
   return
  if abs(sw-q.stroke*.94)<1.e-5:
   self.lip=verts(p);return
  if abs(sw-q.stroke*.55)<1.e-5 and self.lip is not None:
   pts=verts(p)
   assert len(pts)==51 and np.linalg.norm(pts[0]-self.lip[-1])<.01
   w=np.clip((q.stations+497.)/821.,0.,1.)
   front=np.clip(.20+.30*np.sin(np.pi*w*1.3)+.10*np.sin(np.pi*w*2),0.,1.)
   surface=q.surface(np.clip(front,q.top,q.bottom))
   route=np.r_[self.lip,surface[69:k.span]]
   i=k.span-len(route)+np.arange(len(route),dtype=float)
   p1=k.press+(k.under-k.press)*sm(i,21.,k.run)
   p2=p1+(k.drop-p1)*sm(i,k.run,k.release)
   scale=p2*(1-sm(i,k.release,k.span-1))**.604
   ink(v,route,scale*q.stroke,col)
   self.lip=None;return
  return v.path(p,col,sw,a)
def setup(which):
 if not which:return
 old=keel.Whale.abdomen
 def under(self):
  v=self.v
  k=which(self)if callable(which)else which
  if not k:return old(self)
  pen=Study(v,self,pencils[k])
  try:
   self.v=pen
   old(self)
   assert pen.mark==6 and pen.lip is None
  finally:self.v=v
 keel.Whale.abdomen=under
def install():setup(8)
