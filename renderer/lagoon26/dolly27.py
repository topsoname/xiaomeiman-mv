"""Move onto the right shoulder in one gently accelerating dolly.
Preserve the optical centre at the wide-shot handoff and the pressure.
All the projected mount planes continue to use a single camera.
"""
import catchlight as c, shutter
from surf6_glass import MARK
from indicate import keys
from paper import S,N,C,R
def cycle(t):
 t+=MARK
 return keys(t,((184.022,.0,.0),(184.142,.067,1.027),
       (184.258,.197,1.081),(184.338,.291,1.344),
       (184.512,.556,1.672),(184.69,.86,1.636),
       (184.805,.992,.463),(184.839,1.,.0)))
def phrase(v,t):
 if not c.FLAT<=t<-.011:return _phrase(v,t)
 # The two cues originally shared a small patch of blue sky for four
 # frames. Clear the upper line before its successor moves up.
 u=t+2.687
 a=S(t,-.154,-.014)
 b=S(t,-.257,-.128)
 v.sing('so',351.-32.*b,292.,135,N,'m700',1.29,0,2,how='bloom',a=1.-b)
 v.sing('so',506.-61.*a,517,158,N,'m900',1.12,2,6,how='hit',lead=.216,a=1.-a)
 v.flower(591.-46.*b,277.,46.*(1.-b),R,C,u*52.)
 v.sing('keep',350.,315.,125,N,'m700',1.19,0,2,how='rise',lead=(.137,.149),amplitude=.648)
 v.sing('keep',394.,547.,178,N,'m900',1.15,2,4,how='hit',lead=(.146,.189))
def sample(t):
 if 184.015<t<184.851:
  h=S(t,184.031,184.153)*(1.-S(t,184.74,184.833))
  return (11 if h>.36 else 7,.197+.189*h)
 return prior(t)
def install():
 global prior,_phrase
 if getattr(c,'_dolly27',False):return
 c._dolly27=True
 _phrase=c.phrase
 c.phrase=phrase
 prior=shutter.samples
 c.cycle=cycle
 shutter.samples=sample
