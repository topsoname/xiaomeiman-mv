"""Return the still-lit ferry to the existing vanishing lane on the pier."""
from math import sin
from paper import S
import voyage,inspect
END=9843.62
def lane(n,p):
 peak,keep,end=3.58,9797.35,END
 # The old rail transports the flag across the frame, but the boat
 # stays nearer a little longer before returning to the far lane.
 drive=S(n,keep,end)
 fade=.39
 grow=.228
 peak-=(peak-2.984)*grow*(1.-S(n,9767.36,9785.89))
 k=(1.-fade)*(peak-(peak-1.)*drive)+fade*(peak**(1.-drive))
 # _register already eases the scale from BOARD until 9782.25
 x=p.real+41.*(1.-S(n,9768.,end))
 return complex(x,p.imag+(k-1.)*10.04),k
def carrier(v,u,h):
 n=v.t*60.
 if n<9800.58 or n>=END:return original_tail(v,u,h)
 p=complex(785.-50.*u,h+10.-3.*sin(2.95*u))
 at,k=lane(n,p)
 with v.at(at.real,at.imag,k):
  v.c.translate(-p.real,-p.imag)
  return source(v,u,h)
def install():
 global original_tail,source
 if voyage.ferry_moon is carrier:return
 original_tail=voyage.ferry_moon
 source=inspect.unwrap(original_tail)
 voyage.ferry_moon=carrier
