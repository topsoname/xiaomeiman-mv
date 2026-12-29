"""Sixteen advancing poses between the pinned red florets. Handoff begins before the
previous edit, while the smile recedes. The small print remains on its original clock."""
from paper import *
from arcface import Face
import breath as b
import shutter
from indicate import xy
PROFILE=198.883333333
ARRIVE=199.15
def remain(t):
 # Cubic Hermite timing, with a short settling interval for the jawbone.
 if t<=198.632:return t
 h=PROFILE-198.632
 f=res(t,198.632,PROFILE)
 return (198.632+h*f+(199.06666667-PROFILE)*sc(f)+h*.56*f*f*(1.-f))
def release(t):
 # The closed eye opens just after the head reaches three quarters.
 if t>=199.672:return t
 h=199.672-ARRIVE
 f=res(t,ARRIVE,199.672)
 return 199.083333+h*f+(ARRIVE-199.083333)*sc(f)-h*.222*f*(1.-f)**2
# The two changes of drawing happen between exposure intervals.
def see(v,t,picture):
 if not 198.632<t<199.672:return picture(v,t)
 space=b.inward.color(t)
 v.all(C)
 if t<PROFILE-1./120.:
  b.near(v,remain(t))
 elif t<ARRIVE-1./120.:
  v.dot(1288.,511.,578.,space)
  Face(v,res(t,PROFILE,ARRIVE)).paint()
 else:
  v.dot(1288.,511.,578.,space)
  now=release(t)
  d,s=b.inward.carriage(now)
  b.inward.bh.girl(v,now,d,s)
  with v.at(*xy(d),s):
   b.inward.tg.onface(v,now)
   b.inward.tg.neck(v,now)
 b.kitten(v,t)
 b.book.letters(v,t)
 b.book.printcard(v,t)
def install():
 if getattr(b.book,'_arc',False):return
 b.book._arc=True
 # Close tiny navy seams between the petals and the cream disc.
 bh=b.inward.bh
 drawn=bh.replacepin
 def setpin(c,t,r=92.2):
  drawn(c,t,r)
  if r>87:
   bh.rg.oval(c,710.48,372.28,.328*r,.328*r,0.,b.R)
   bh.rg.oval(c,710.48,372.28,.253*r,.25*r,0.,bh.rg.SKIN)
 bh.replacepin=setpin
 prev=b.book.develop
 b.book.develop=lambda v,t:see(v,t,prev)
 sample=shutter.samples
 def expose(t):
  if 198.827<t<199.292:
   return (7 if 198.911<t<199.156 else 3,.321)
  return sample(t)
 shutter.samples=expose
