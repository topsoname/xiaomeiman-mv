"""Keep one streak of dawn as the curved eye opens into the bay.
Append to PaperSail01 and Finefold01 at [9330,9370).  The rest of
the eye, its two catches, the boat, the cloth and its lighting are unchanged.
"""
from functools import lru_cache
from paper import lerp,S
import daytide,oa_dawn

START=155.677
END=156.144

def axis(d):
 # Daybreak draws the disc first in angular coordinates, then in the
 # unrolled field. Its screen center must use the same blend as the rim.
 x,y,_=d.suntrack()
 return lerp(d.at(*d.sun()[:2]),complex(x,y),d.fade)

def install():
 if getattr(oa_dawn,'_shore13',False):return
 pose=oa_dawn.pose
 wave=oa_dawn.wavelet
 contour=daytide.Daybreak.contour

 @lru_cache(6)
 def light(t):
  p=pose(t)
  if not START<t<END:return p
  sun=axis(daytide.Daybreak(t))
  # Let the broad bay lighting take over underneath the passing cloth.
  f=S(t,START,155.761)*(1.-S(t,156.051,END))
  haze=f*(1.-S(t,156.013,156.064))
  return p._replace(x=lerp(p.x,sun.real,haze),y=lerp(p.y,sun.imag,haze),
                    beam=lerp(p.beam,sun.real,f))

 def glint(v,x,y,w,h,c,a):
  if START<v.t<END and c in (oa_dawn.P,oa_dawn.C):
   # Keep the original motion of foreground facets and the reflected
   # lights under the boat. Follow the disc most closely at the horizon.
   p=pose(v.t)
   x+=S(y-p.h,13.,78.)*(p.beam-light(v.t).beam)
  return wave(v,x,y,w,h,c,a)

 def ribbon(d,y,l=-282.,r=282.,steps=100):
  points=contour(d,y,l,r,steps)
  # Only the ten short sun strokes in Bay.stripes have twelve intervals.
  # Preserve the blue water strokes, horizon arc and ocular light mask.
  if steps==12 and 155.717<d.t<156.013 and 3.9<y<100.:
   shift=(d.at(*d.sun()[:2]).real-axis(d).real)/d.z
   shift*=1.-.84*S(y,7.,65.)
   return [(x+shift,b)for x,b in points]
  return points

 oa_dawn.pose=light
 oa_dawn.wavelet=glint
 daytide.Daybreak.contour=ribbon
 oa_dawn._shore13=True
