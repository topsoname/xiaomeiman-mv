"""The two portraits meet on the same scale and on the original camera lock.

The pair of photographs becomes eye glints. Leave space for the five petals
and chin within the right portrait and let the kitten own its whole profile.
"""
from functools import wraps
from paper import S,polygon,F,sk
from indicate import xy
import dualprint as duo

ANCHOR=704.6+363.j
RADIUS=226.75
# Until the shared exposure, exclude the unseen foreleg. The uncut cel
# deliberately includes it below the jaw. Do not clip the girl's skin.
BELOW=duo.GAP+((571.,519.),(597.,534.),(626.,563.),(635.,577.),(630.,613.),
               (565.,735.),(514.,795.),(491.,920.),(493.,1180.),(-97.,1180.))

def pair(v,t):
 poses=[duo.lens(t,j) for j in (0,1)]
 # A common field of peach comes first. The second circle must never
 # erase the nose of the left-hand portrait.
 for j,(c,q) in enumerate(poses):
  with v.at(*xy(c)):
   v.disc(0.,0.,q*duo.RADII[j])
   v.all(F)
 for j,(c,q) in enumerate(poses):
  with v.at(*xy(c)):
   v.disc(0.,0.,q*duo.RADII[j])
   with v.at(*xy(-q*duo.CROPS[j]),q):
    v.clipshape(polygon((duo.LEFT,BELOW)[j]),bool(j))
    v.art('touch',0.,0.,1024.,0.,0.)

class Locks:
 # As the common aperture overtakes the second curl, let the dark stem
 # appear before the fine crossings and the separate light tip below it.
 def __init__(self,v,t):self.v=v;self.t=t
 def __getattr__(self,n):return getattr(self.v,n)
 def clipshape(self,path,inv=False):
  from paper import sk
  f=self.t*60
  d,z=duo.camera(self.t)
  def plate(pts):return polygon([xy(d+z*complex(x,y)) for x,y in pts])
  bottom=plate([(416,352),(464,352),(472.,383.),(476.4,398.),(483.,414.),(494.,440.),(474.,441.),(449.,431.),(431.,422.),(416.,417.)])
  pos=337.+133.*S(f,11698.68,11700.54)
  delay=plate([(410,pos+8),(498,pos-9),(498,520),(410,520)])
  cut=sk.Op(bottom,delay,sk.PathOp.kIntersect_PathOp)
  self.v.clipshape(sk.Op(path,cut,sk.PathOp.kDifference_PathOp),inv)

def install():
 old=duo.draw
 if getattr(old,'_portraits403',False):return
 @wraps(old)
 def draw(v,t):
  f=t*60.
  if f<=11660.12 or f>=11709.25:return old(v,t)
  # Reframe beneath the opaque photographs before the portraits develop.
  # Once the subjects share a camera the right rim can grow into the old
  # aperture. The tips of the hair leave the final circle under its own mask.
  q=S(f,11660.12,11663.7)*(1.-S(f,11698.3,11709.25))
  crops,radii,apart=duo.CROPS,duo.RADII,duo.apart
  try:
   duo.CROPS=(crops[0],crops[1]+q*(ANCHOR-crops[1]))
   duo.RADII=(radii[0],radii[1]+q*(RADIUS-radii[1]))
   duo.apart=pair
   if duo.MEET<=t and f<11700.54:v=Locks(v,t)
   return old(v,t)
  finally:
   duo.CROPS,duo.RADII,duo.apart=crops,radii,apart
 draw._portraits403=True
 duo.draw=draw
