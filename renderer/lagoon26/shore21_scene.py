"""Read a constellation first. Let the same dog develop at the same instant.

Append after noon10_scene in the two Dogstar plates flanking frame 8490.
Only the private drawing clock used by noon10_trace.View.reading changes.
The global star field, model, exposure of the coat, wind and fall stay put.
"""
from copy import copy
from functools import cached_property
from paper import S,lerp
import noon10_trace as plate
import ns_sky as ns

# Knots on the locked 118-point contour. The two fronts still start at the
# haunch, meet above the wrist and remain still until the wash arrives.
# Give the head its own interval before the crowd of short paw chords.
KNOTS=((0,.242),(15,.346),(26,.383),(35,.427),(43,.464),(48,.504),
       (55,.548),(62,.591),(65,.656),(68,.788),(73,.724),(76,.685),
       (82,.642),(90,.590),(97,.528),(101,.497),(107,.413),
       (114,.304),(118,.242))
LEAD={36:.042,43:.049,48:.055,73:.037}

class Lantern(plate.Threads):
 @cached_property
 def levels(self):
  rows=super().levels
  assert len(rows)==KNOTS[-1][0]
  result=[]
  for (i,a),(j,b) in zip(KNOTS,KNOTS[1:]):
   d=[abs(self.pts[k]-self.pts[(k+1)%len(rows)])for k in range(i,j)]
   total=sum(d)
   run=.0
   for k,length in enumerate(d,i):
    _,weight,accent=rows[k]
    q=.23*(k-i)/(j-i)+.77*run/total
    result.append((lerp(a,b,q),weight,accent))
    run+=length
  return tuple(result)

 @cached_property
 def lanterns(self):
  # A few existing points brighten slightly before their chords. Use the
  # approved shimmer, diameter and glints without repainting any point.
  lights=plate.Threads(self.pattern)
  def lead(i):
   return LEAD.get(i,.025 if 39<=i<=57 or 67<=i<=77 else .0)
  levels=tuple((t-lead(i),w,a)for i,(t,w,a)in enumerate(self.levels))
  object.__setattr__(lights,'levels',levels)
  return lights

 def beads(self,v,u):
  self.lanterns.beads(v,u)

 def part(self,v,u):
  # Nose, eye, then small details. The two eases return to the original
  # score before the picture appears. Both curves remain monotonic.
  first=S(u,.356,.546)*(1.-S(u,.563,.803))
  last=S(u,.468,.734)*(1.-S(u,.834,.958))
  super().part(v,u+(.089*first+.049*last))

 def threads(self,v,u,width=1.):
  edge=S(u,.164,.388)*(1.-S(u,.889,1.166))
  super().threads(v,u,width*(1.+.184*edge))

def install():
 if getattr(ns.CAST,'_shore21',False):return
 if not isinstance(ns.CAST,plate.View):
  raise RuntimeError('shore21_scene requires noon10_scene first')
 view=copy(ns.CAST)
 read=copy(view.reading)
 sky=copy(read.sky)
 stars=Lantern(sky.bear.pattern)
 object.__setattr__(sky,'bear',stars)
 object.__setattr__(read,'sky',sky)
 # Clear only this copy's derived midpoint times if a viewer was warmed up.
 read.__dict__.pop('inlays',None)
 object.__setattr__(view,'reading',read)
 object.__setattr__(view,'_shore21',True)
 ns.CAST=view
