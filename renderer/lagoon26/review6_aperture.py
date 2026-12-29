"""Recover four isolated single-sample frames within continuous afternoon moves."""
import shutter

# The transition images agree at all three edit positions. Even the nearest
# tap (frame 4919) stays more than one millisecond short of the cut.
EXPOSURES = {
 4604 / 60.: (7, .202),
 4605 / 60.: (7, .202),
 4745 / 60.: (7, .171),
 4919 / 60.: (5, .175),
}

def install():
 if getattr(shutter, '_review6_afternoon', False):
  return
 prior = shutter.samples
 def samples(t):
  result = prior(t)
  if result == (1, 0):
   return EXPOSURES.get(t, result)
  return result
 shutter.samples = samples
 shutter._review6_afternoon = True
