"""Reversible review stages. A stage only intercepts its own exact time range."""
import cut,shutter
import droplets
def mount(tag,a,b,paint,exposure=None):
 assert 101.1<=a<b<=126.0
 # The approved bottle and three pearls are the starting point.
 droplets.install()
 if getattr(cut,'_stitch_'+tag,False):return
 previous=cut.draw
 previous_exposure=shutter.samples
 def film(v):
  if a<=v.t<b:return paint(v)
  return previous(v)
 def times(t):
  if a<=t<b:
   result=exposure(t)
   if result is not None:return result
  return previous_exposure(t)
 cut.draw=film
 if exposure is not None:shutter.samples=times
 setattr(cut,'_stitch_'+tag,True)
