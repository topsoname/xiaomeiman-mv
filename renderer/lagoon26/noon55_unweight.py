"""PearlGlass01. The spring returns under a still winking kitten.
Keep the authored click, iris, glint, lift of the chin and loose flower.
Only the follow-through of the wrist and the order of the smile change.
The small timing chart uses picture numbers from 185s at 60 fps.
"""
from paper import S
from indicate import keys
from surf6_glass import MARK
from surf6_paw import RETURN
import cabinet,contact27

FIRST=38.65
LAST=72.53
LIFT=(MARK+RETURN-.010-185.)*60.
AIR=(MARK+RETURN+.226-185.)*60.
TUCK=(MARK+1.271-185.)*60.

def bell(n,a,b,c):
 return S(n,a,b)*(1.-S(n,b,c))

def wrist(r,n):
 if not 39.98<n<66.81:return
 # Advance only the airborne portion of the existing depth curve.
 # The airtime, resting height, gap and contact shadow stay coupled.
 advance=2.09*S(n,39.98,44.3)*(1.-S(n,45.42,52.8))
 rise=S(n+advance,LIFT,AIR)-S(n,LIFT,AIR)
 tuck=2.86*bell(n,42.19,50.36,66.81)
 r.gap+=31.5*rise
 r.y-=31.5*rise
 r.x+=tuck
 r.z-=6.32*rise+.18*tuck

def look(q,n):
 # The near eyelid starts to open as daylight clears the pad.
 # Let the muzzle begin only after the eye has started to lift.
 if 39.71<n<54.:
    q.lids=(.93*S(n,43.62,52.21),q.lids[1]-.012*bell(n,40.28,45.32,53.78))
 if n<58.:
    u=(FIRST-TUCK)/12.
    q.jaw=keys(n,((FIRST,.47*S(u),.235*u*(1.-u)),
                  (39.75,.02561,0.),(46.49,.02561,0.),(56.94,.47,0.)))
 # On the glance towards the glint, keep the smile alive under
 # the original nod. Both responses settle before the pin moves.
 q.jaw+=.266*bell(n,57.27,64.91,LAST)
 if 57.7<n<71.91:
    soft=.043*bell(n,57.7,64.79,71.91)
    q.lids=tuple(v+soft for v in q.lids)

def portrait(t):
 f,r,q=previous(t)
 n=t*60.-11100.
 if FIRST<n<LAST:
    wrist(r,n)
    look(q,n)
 return f,r,q

def shadow(c):
 r=traveller(c)
 wrist(r,(c+MARK)*60.-11100.)
 return r

def install():
 global previous,traveller
 if getattr(cabinet,'_noon55_unweight',False):return
 previous=cabinet.portrait
 traveller=contact27.Travel
 cabinet.portrait=portrait
 contact27.Travel=shadow
 cabinet._noon55_unweight=True
