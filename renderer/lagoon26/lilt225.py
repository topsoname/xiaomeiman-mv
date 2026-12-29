"""First the eyes smile, the cheek rises under the lid, the leaf catches
a tiny gust. Hold the sung opening, then hand off exactly to the old bank.
Use the actual exposure clock: the leaf's design clock is different before the bank.
"""
from functools import wraps
from paper import S,sat,lerp,mix
import sunbranch as leaf
import shore55_scene as sh
from indicate import turn
presets={
 # lid rise and arrival, mouth start and peak, leading corner, cheek rise, stem swing, rebound
 'A':(3808.4,3827.9,3817.4,3829.4,.35,3.8,.0,.0),
 'B':(3806.5,3825.4,3814.7,3828.3,.45,6.4,.0,.0),
 'C':(3807.4,3826.4,3815.7,3829.9,.57,7.2,1.67,1.95),
 'D':(3809.7,3829.3,3819.2,3831.1,.51,6.6,1.35,1.2),
 'E':(3806.1,3824.1,3815.3,3828.5,.395,5.4,1.44,2.7),
 'F':(3806.8,3827.2,3816.0,3829.1,.43,6.1,.89,1.46),
 'G':(3807.2,3825.8,3815.55,3828.95,.515,6.3,1.33,1.96),
 'H':(3808.4,3826.8,3814.77,3828.83,.548,7.9,1.60,2.21),
 'I':(3807.8,3827.2,3813.36,3828.54,.568,6.8,1.50,2.39)}
choice='F'
def lobe(n,a,b,c,d):
 return S(n,a,b)*(1.-S(n,c,d))
class Rise:
 def __init__(self,v,g,intensity,amount):
  self._v=v;self._g=g;self._q=intensity;self._m=amount
 def __getattr__(self,name):return getattr(self._v,name)
 def line(self,x,y,X,Y,c,w=3.,a=1.):
  if c==self._g.cheek:
   # Lift the crest of the blush. The outside tip lags by a fraction.
   q=self._q;h=self._m*q
   c=mix(c,0xffff8054,q*.49)
   y-=h+.73*q;Y-=h-.37*q
   w+=.62*q
  return self._v.line(x,y,X,Y,c,w,a)
def feel(n,mood,params):
 a,b,u,w,lead,raise_,push,echo=params
 look,happy,mouth,tilt,wink=mood
 shy=lobe(n,a+1.5,b-3.,b+.36,3835.7)
 give=lobe(n,u,w,w+1.31,3838.9)
 lash=lobe(n,a,b,b+1.72,3835.)
 # Close the small bright spots in the same aperture as the master.
 # One eye sees what is about to happen a little before the other.
 if params in (presets['G'],presets['H'],presets['I']):
  lash=S(n,a,b)
  happy=happy+(1.-happy)*lash*.926
 else:
  happy=happy+(1.-happy)*lash*.834
 wink-=.027*shy
 lift=lead*.127*lobe(n,a+3.,u+.35,u+1.26,w)
 mouth+=(1.-mouth)*lead*give+lift
 tilt-=.27*shy-.09*give
 look+=complex(-.12,-.44)*shy
 nod=lobe(n,a+2.6,3819.15,3820.4,3827.8)
 up=lobe(n,3821.,3831.2,3831.5,3839.12)
 bank=push*nod-echo*up
 return (look,happy,mouth,tilt,wink),shy,nod,up,bank
def install():
 old=leaf.bud
 if getattr(old,'_lilt225',False):return
 original=sh._eye
 @wraps(original)
 def crescent(v,g,look,closed,weight,active):
  n=60.*v.t
  if g is leaf.INKED and 3817.<n<3832. and choice in ('G','H','I'):
   # Maintain just enough white against deep blue at thumbnail scale.
   weight+=dict(G=.83,H=1.32,I=1.71)[choice]*lobe(n,3817.,3824.9,3826.,3832.)
  return original(v,g,look,closed,weight,active)
 sh._eye=crescent
 @wraps(old)
 def bud(v,orig,position,k,a,h,g,mood=None,ripple=.0,sway=.0,bend=13.):
  n=60.*v.t
  if not choice or mood is None or g is not leaf.INKED or not 3805.6<n<3839.15:
   return old(v,orig,position,k,a,h,g,mood,ripple,sway,bend)
  P=presets[choice]
  new,shy,nod,up,roll=feel(n,mood,P)
  r=Rise(v,g,shy,P[5])
  # Keep the base in the existing petiole. Move the far tip, not the lyrics.
  d=P[6]*(.016*up-.019*nod)
  return old(r,orig,position,k,a+roll,h*(1.+d),g,new,ripple,sway,bend)
 bud._lilt225=True
 leaf.bud=bud
