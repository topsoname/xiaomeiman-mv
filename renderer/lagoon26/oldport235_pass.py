"""Two views of the same miniature. The hilltop street moves in camera
space, in front of the distant hills and behind the sea wall and actor.
Let the last ridge clear the peach sky before the sun opens its eyes.
"""
from functools import wraps
import windward
import baylight235 as light
from paper import S
look=(.674,.831,2.)
active=True
def install():
 base=windward.houses
 if getattr(base,'_harbour235',None):return
 @wraps(base)
 def street(v,u):
  t=v.t
  if not active or not (3.72<t<7.72 or 23.21<t<26.91):
   return base(v,u)
  shift=0.
  if t>8.:
   shift=64.*(1.-S(t,23.408,23.933))+54.*S(t,26.160,26.63)
  with v.at(.0,shift):
   light.draw(v,u,look)
 street._harbour235=True
 windward.houses=street
