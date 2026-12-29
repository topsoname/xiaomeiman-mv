"""Keep the constellation on the original plate and change only its reading
order. A long back-and-belly pass branches at the haunch. The near ear
follows its outer edge. The lifted paw closes after the muzzle.
"""
from copy import copy
from functools import cached_property
from paper import C,S,lerp,sk
from stitchsky import BEAD,HUSH,Stitch,bright_star,segment
from starline import Pattern
from pupseat import FLAG,SIT,POST
import ns_sky as ns

START=140.800
STOP=142.572
ORIGINAL=ns.CAST

class Features(Pattern):
 # Eyes, nose and paw pads use exactly the same painter as the plate.
 @cached_property
 def curves(self):
  _,eye,nose=super().curves
  return {},eye,nose

class Threads(Stitch):
 @cached_property
 def levels(self):
  # (Vertex on the approved outline, local score time). Only the
  # timing changes. Main accents retain their position, size and hue.
  spans=((0,.242),(14,.337),(26,.399),(35,.490),(43,.576),(48,.630),
         (55,.678),(62,.723),(65,.788),(68,.834),(73,.791),(76,.751),
         (82,.683),(90,.618),(97,.544),(101,.511),(107,.413),(114,.304),(118,.242))
  rows=super().levels
  out=[]
  for (i,x),(j,y) in zip(spans,spans[1:]):
   d=[abs(self.pts[k]-self.pts[(k+1)%len(self.pts)]) for k in range(i,j)]
   total=sum(d)
   for k in range(i,j):
    q=(k-i)/(j-i)
    edge=sum(d[:k-i])/total
    u=lerp(x,y,.23*q+.77*edge)
    _,weight,accent=rows[k]
    out.append((u,weight,accent))
  return tuple(out)
 @cached_property
 def accent(self):
  return Stitch(Features(self.pattern.model,self.pattern.tol))
 @cached_property
 def detail(self):
  # Sample the existing projected coat, not a second drawing. Stop the
  # turned tip where the back occludes it. Adjacent lines share a node.
  inside,_,_=self.pattern.curves
  paths={name:list(stars) for name,stars in inside.items()}
  m=self.pattern.model
  s=m.dog
  def arc(page,part,places):
   pm=sk.PathMeasure(page.path(part),False,3.)
   return [m.view(complex(*pm.getPosTan(t*pm.getLength())[0])) for t in places]
  paths['plume']=arc(s.flag,FLAG[13:17],[.01,.16,.32,.465,.616,.761,.91])
  paths['curl']=[m.view(s.flag(*p))for p in ((884.,557.),(885.,583.),(897.,610.))]
  paths['tail'][1:3]=[paths['curl'][-1],paths['plume'][-1]]
  paths['leg']=arc(s.leg,POST[:2],[1.,.741,.501,.265,.067])
  paths['shoulder']=arc(s.hip,SIT[:2],[.036,.259,.478,.653])+[paths['leg'][2]]
  for key,index in [('leg',0),('tail',-1),('collar',0),('collar',-1)]:
   z=paths[key][index]
   paths[key][index]=min(self.pts,key=lambda e:abs(e-z))
  return paths
 times={'curl':(.145,.316),'tail':(.312,.508),'plume':(.235,.402),
        'leg':(.545,.666),'shoulder':(.754,.642),'collar':(.528,.712),
        'bib':(.647,.722),'sing':(.647,.802),'near':(.544,.638)}
 def rows(self):
  # Avoid double flashes at joins, even as the coat becomes opaque.
  marked=set(self.pts)
  for key in ('curl','plume','tail','near','collar','bib','leg','shoulder','sing'):
   pts=self.detail[key]
   a,b=self.times[key]
   h=(b-a)/(len(pts)-1)
   for i,p in enumerate(pts):
    q=pts[i+1] if i+1<len(pts) else None
    bright=(key=='curl' and i==0)or(key=='bib' and i==1)
    yield p,q,a+h*i,h,bright,p not in marked
    marked.add(p)
 @cached_property
 def entries(self):return tuple(self.rows())
 def part(self,v,u):
  f=1.-S(u,1.014,1.256)
  if f<=.004:return
  for p,q,t,h,bright,node in self.entries:
   if u<t+min(h,.0)-.086:continue
   if q is not None:segment(v,p,q,t,t+h,u,2.54,HUSH,.813*f)
   if not node:continue
   amount=S(u,t-.082,t+.04)
   if amount>.004:
    bright_star(v,p,amount*f,4.26+1.03*bright,21. if bright else .0,BEAD if bright else C,1.,.75)
  phase=u+.068*S(u,.521,.675)*(1.-S(u,.737,.954))
  self.accent.part(v,phase)

class Chart(ns.Watch):
 @cached_property
 def sky(self):
  a=copy(ORIGINAL.sky)
  object.__setattr__(a,'bear',Threads(ORIGINAL.sky.bear.pattern))
  return a
 @cached_property
 def glow(self):return ORIGINAL.glow

class View(ns.Watch):
 @cached_property
 def sky(self):return ORIGINAL.sky
 @cached_property
 def reading(self):return Chart()
 def puppy(self,v,t):
  plate=self.reading if START<t<STOP else ORIGINAL
  return plate.puppy(v,t)
def install():
 if getattr(ns,'_noon10_trace',False):return
 ns._noon10_trace=True
 ns.CAST=View()
