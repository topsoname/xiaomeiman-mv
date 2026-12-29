"""Three short strokes live on the moving muzzle. Keep the printed exposure intact."""
import saltwind

def install():
 if getattr(saltwind, '_review6_call', False):
  return
 original = saltwind.signal
 def answer(v, g, u):
  # The muzzle starts opening at 62.239. Let the drawing arrive while
  # the voice is on the rise, then wait on the final stamped pose.
  # u belongs only to the ink envelope. g still follows the actual jaw.
  if 62.285 < v.t < 62.534 and 2.173 < u < 2.403:
   u = min(2.403, u + .084)
  return original(v, g, u)
 saltwind.signal = answer
 saltwind._review6_call = True
