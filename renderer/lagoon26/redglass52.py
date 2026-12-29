"""Two depth planes at the click. The eye pauses as the nearer rim leads.
Spacing is in 60ths from the start of second 185. The pose, cap travel,
flash, syllables and subsequent transfer from the ear share their old clock.
"""
from dataclasses import replace
from math import pi,sin
import steadicam29 as rail, sandglass29 as iris, relief36, shutter
from paper import S

# Six low-order corrections to the integrated velocity. Every term
# vanishes at both ends. The cosine ramps also keep acceleration at zero.
CARRIAGE=(35.948,75.64862263,7.28,7.71224252,
           -.18124525,-.04023071,-.00431205,-.00095684,-.00275569,-.04415840)
BARREL=(35.22,74.207,4.05762236,4.85,
         .18510693,.03672653,.04224930,.02764078,.02141681,.02282751)

def glide(n,line):
 a,b,up,rest,*weights=line
 u=rail.glide(n,a,b,up,rest)
 if not 0.<u<1.:return u
 return u+sum(w*sin(pi*i*u)/(pi*i)for i,w in enumerate(weights,1))

def advance(t,plate):
 return glide(t*60.-11100.,CARRIAGE)

def margin(x,y,t,track):
 if track is _right:
  return x+(y-x)*glide(t*60.-11100.,BARREL)
 return _edge(x,y,t,track)

def daylight(t):
 count,angle=_measure(t)
 n=60.*t-11100.
 if 36.165<n<75.855:
  # Keep the first returning highlight, then the three cheek strokes,
  # distinct even as the cat gets small. All samples are centred in time.
  w=S(n,36.165,43.127)*(1.-S(n,66.905,75.855))
  blink=S(n,40.85,47.83)*(1.-S(n,52.71,60.79))
  angle+=w*(.051-.094*blink-.159*S(n,55.13,65.14))
  if w>.003:count=max(count,17 if w>.82 else 15 if w>.29 else 9)
 return count,angle

def install():
 global _right,_edge,_measure
 if getattr(rail,'_redglass52',False):return
 source=relief36.control
 assert rail.settings is source.path
 assert CARRIAGE[0]-source.path.ahead*60.>35.22 and CARRIAGE[1]<77.4
 _right,_edge,_measure=source.path.starboard,iris.edge,shutter.samples
 path=replace(source.path,end=185.+CARRIAGE[1]/60.)
 relief36.control=replace(source,path=path,soft=2.61,fade=.144)
 rail.progress,iris.edge,shutter.samples=advance,margin,daylight
 rail._redglass52=True
