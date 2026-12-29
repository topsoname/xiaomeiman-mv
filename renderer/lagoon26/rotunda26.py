"""A delayed shoulder and a soft arc of the chin over the supporting paw.
Keys are at the exact film clock. Deeper in-between drawings are priced
separately from the slow shoulders on either side of them.
"""
from paper import *
import nacre6_cut as ink
import heldbreath as hb,shutter
from contextlib import contextmanager
mode=[11932,11952,1.,1.]
def setpose(start=11932,stop=11952,arc=1.,soft=1.):
 mode[:]=[start,stop,arc,soft]
 a=start/60.;b=stop/60.
 ink.A=a-.009
 hb.PROFILE=a
 hb.ARRIVE=b
def remain(t):
 if t<=198.632:return t
 h=hb.PROFILE-198.632
 f=res(t,198.632,hb.PROFILE)
 return (198.632+h*f+(199.06666667-hb.PROFILE)*sc(f)+h*.56*f*f*(1.-f))
def release(t):
 if t>=199.672:return t
 h=199.672-hb.ARRIVE
 f=res(t,hb.ARRIVE,199.672)
 return 199.083333+h*f+(hb.ARRIVE-199.083333)*sc(f)-h*.222*f*(1.-f)**2
def exposure(self):
 v=self.v;u=self.u
 # Match the ink spread on the resting poses. Limit the cost to the
 # isolated line drawing. Never combine images from separate poses.
 radius=mode[3]*(.612+.506*(1.-S(u,.0,.334))+.243*S(u,.67,1.))
 focus=(radius*v.k>.27)
 if focus:
  inkpaint=sk.Paint(AntiAlias=True)
  inkpaint.setImageFilter(sk.ImageFilters.Blur(radius,radius,sk.TileMode.kClamp))
  v.c.saveLayer(sk.Rect.MakeLTRB(596.,-12.,1936.,1094.),inkpaint)
 try:
  self.suit()
  # Head bones describe a small closing arc. The displaced chin remains
  # in front of the neckline, while the hair mass follows on its own clock.
  g=sin(pi*self.w)*mode[2]
  x=-3.45*g + .95*sin(2.*pi*self.w)*g
  h=10.84*g
  with v.at(1420.+x,594.+h,1.,-.623*g):
   v.c.translate(-1420.,-594.)
   self.back()
   self.cheek()
   self.fringe()
 finally:
  if focus:v.end()
def install():
 if getattr(hb,'_rotunda26',False):return
 hb._rotunda26=True
 setpose()
 hb.remain=remain
 hb.release=release
 ink.Turn.paint=exposure
 sample=shutter.samples
 def samples(t):
  if hb.PROFILE-.01<=t<hb.ARRIVE:
   # The initial pen contact and last few frames have less translation.
   f=res(t,hb.PROFILE,hb.ARRIVE)
   return (7 if .092<f<.909 else 3,.321)
  return sample(t)
 shutter.samples=samples
