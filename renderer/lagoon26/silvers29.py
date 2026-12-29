"""Space the turning drawings along a slightly wider arc while both eyes
are closed. Leave the actual blinks, smile and open-eye exposures untouched."""
import crossover as cut
from paper import sat
first=cut.phases
def stay(begin,end):
 def time(t,b):
  row,u,w=first(t,b)
  f=(t*60.-begin)/(end-begin)
  return row,sat(f),w
 cut.phases=time
 cut.matte.cache_clear()
def install():stay(11368.68,11381.83)
