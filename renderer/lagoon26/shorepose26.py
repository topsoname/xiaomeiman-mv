"""One rig throughout both expressions, including the turning photograph.
The reference head goes on last, with its own eye, mouth and wind cels."""
from paper import *
import slantstep as stage
import crossover,afterglint as host,accordions
from indicate import xy
from cmath import phase
ref=host.girl

def carrier(t,b):
 d,q=stage.relative(t,b)
 if not b and t<188.018:
  from heliograph import brooch,CENTRE
  d+=host.dolly(t,0)[1]*(brooch(t)[0]-CENTRE)
 return d,q
def head_reference(v,t,b):
 d,q=carrier(t,b)
 with v.at(*xy(-d/q),1./abs(q),-degrees(phase(q))):
  ref(Paper(v.c,t,v.k),t,b)
def pose(v,t,b):
 if not 187.56<t<191.151:return ref(v,t,b)
 d,q=carrier(t,b)
 f=S(t,stage.FIRST,stage.OPEN) if not b else 1.-S(t,stage.NEXT,stage.LAST)
 q=lerp(q,1.+0.j,f);d*=1.-f
 with v.at(*xy(d),abs(q),degrees(phase(q))):
  stage.collar(v,res(t,stage.FIRST,stage.LAST))
  # Crossover sampling holds its end keys. Outside the actual transition
  # use the current exposure, preserving the wink, lip sync and gaze.
  stage.far(v,t,b)
  stage.broad(v,t)
def install():
 crossover.install()
 host.girl=pose
 stage.headink=head_reference
 crossover.matte.cache_clear()
 accordions.negative.cache_clear()
