"""Keep each forepaw clear of the approaching hind paw on the sunlit shore.

Only the unweighted arc changes. At 60 fps the forepaw starts peeling
0.73 frame earlier while the hind contact finishes 0.73 frame later.
Both feet still plant on their own stationary footprints. In particular
the projected silhouette, contact shadow and the paw share one rig.
"""
import hn_heat as ht
from paper import N,R,S,event
from noon9_stride import clearance
g=ht.gait

START=76.84
END=78.92

def install():
 if getattr(ht,'_noon9_steps',False):return
 ht._noon9_steps=True
 old=ht.walker
 def walker(v,t,y,sun):
  if not (START<t<END) or y>1195.:return old(v,t,y,sun)
  u=t-ht.noon.DAY
  phase=u*315./(232.*.72)
  rig=clearance(g.pose(630.+315.*u,y,.72,phase,look=event(u,.17,1.88)))
  ht.shadows(v,rig,phase,sun)
  soft=1.-S(t,77.861,78.026)*(1.-S(t,78.28,78.464))
  g.draw(v,rig,phase,N,R,soft)
 ht.walker=walker
