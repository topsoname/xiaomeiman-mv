"""Let the top of the carriage window ink in as a curve before the lifted lid appears."""
from paper import S
import numpy as np
import eyelid

def crest(t, co):
 # Round off the center of the travelling brush. At one radius the
 # value and slope already agree with the undisturbed leading edge.
 radius = .207 * (1. - S(co, .169, .383))
 d = np.abs(t - .487)
 u = np.minimum(1., d / max(1.e-9, radius))
 return .487 + np.copysign(d * (u * (2. - u)), t - .487)

def install():
 if getattr(eyelid, '_review6_crest', False):
  return
 original = eyelid.upperlid
 def upper(v, g, c, ink, co=1.):
  # Before 0.39 only the top stroke is present. Leave the actual seam,
  # the closing pose, her crease and the separate lashes fully intact.
  if not (49.52 < v.t < 49.775 and .0 < co < .383):
   return original(v, g, c, ink, co)
  t = np.linspace(.0, 1., 131)
  p, _, normal = g.points(t)
  q = eyelid.brush(crest(t, co)[:, None], co)
  w = eyelid.width(t, c)[:, None] * q
  eyelid.tapered(v, p - normal * (.55*q + .465*w*c),
                 p + normal * w * (1. - .465*c), ink)
 eyelid.upperlid = upper
 eyelid._review6_crest = True
