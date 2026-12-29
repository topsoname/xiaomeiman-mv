"""The close of the last refrain. The aperture, the opening arms and
the water are on one continuous clock. Cuts only label score changes."""
from paper import *
import homebay
import wellwater
from pinfall import figure,flower,Heart
def draw(v,t):
 if t<203.49:
  v.all(C)
  wellwater.draw(v,t)
 else:homebay.paint(v,t)
 if t>202.087:
  g=Heart(t)
  figure(v,g)
  flower(v,g)
 if t<205.574:
  from i_close import ending
  ending(v,t-202.213)
 homebay.word(v,t)
