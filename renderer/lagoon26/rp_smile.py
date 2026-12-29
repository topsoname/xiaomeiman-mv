"""A paw print, a smile, the cat's dark tail and the first note."""
from paper import *
from rp_tint import field,gradient
from brises import wash
from rp_room import lightmap
from acting_curves import Curve
import motion_eyes as eyelid
import dazzle
import pawshine as iris

base_take=dazzle.take
base_iris=iris.through
old_cue=eyelid.CUES['crown']

OPEN=Curve(98.203,.0,98.225,96.,98.245,172.,98.275,291.,
           98.307,457.,98.346,578.,98.454,826.)

@lightmap
def sunlit(v,k,pulse):
 v.all(P)
 if k<.001:return
 gradient(v,(878.,-128.),(1016.,1123.),
      [op(0xffffefd0,.363*k),op(P,.0),op(0xfff78239,.281*k)],[.0,.538,1.])
 field(v,1003.,397.,793.,782.,C,(.328+.093*pulse)*k)

def daylight(v,t):
 sunlit(v,S(t,98.185,98.422),dazzle.radiance(t))

def solar(v,t,x,y,r):
 k=S(t,98.279,98.497)
 if k<.001:return
 with v.at():
  v.disc(x,y,r)
  gradient(v,(x-153.,y-.959*r),(x+183.,y+.843*r),
   [op(P,.231*k),op(R,0.),op(0xffbd1d30,.293*k)],[.0,.379,1.])
  field(v,x-35.,y-r*.863,392.,237.,0xffffb557,.137*k)

def shot(v):
 t=v.t
 if not 98.57<=t<101.522:return base_take(v)
 r=488.+58.*dazzle.radiance(t)+33.*S(t,98.6,100.23)
 daylight(v,t)
 v.dot(960.,527.,r,R)
 solar(v,t,960.,527.,r)
 dazzle.fans(v)
 dazzle.sparkle(v)
 dazzle.girl(v)
 dazzle.printwords(v)

def reveal(v):
 t=v.t
 if t<=98.145:return base_iris(v)
 if t>98.57:return shot(v)
 a,M,c=iris.cloud(t)
 x,y=c
 ring=iris.WARM(t)
 if ring<1109.:iris.start(v,t,False)
 if ring>.001:
  with v.at():
   v.disc(x,y,ring)
   daylight(v,t)
   dazzle.fans(v)
   dazzle.sparkle(v)
 iris.sun_ink(v,a,M,c)
 r=lerp(iris.SEAL(t),488.+58.*dazzle.radiance(t),S(t,98.327,98.472))
 solar(v,t,x,y,r)
 # Follow the smile out onto both closed eyes. The lower tip of the
 # mouth no longer appears in isolation at the very bottom of the iris.
 g=1.-S(t,98.213,98.316)
 dy=53.*g+.381*iris.LOWER(t)
 dx=17.*g
 opening=min(OPEN(t),ring-hypot(dy,dx)-12.)
 if opening>.1:
  with v.at():
   v.disc(x+dx,y+dy,opening)
   if t<98.27:v.all(C,S(t,98.209,98.221)*S(t,98.269,98.239))
   with wash(v,S(t,98.214,98.244)):dazzle.girl(v)
 if ring>1.:
  with v.at():
   v.disc(x,y,ring)
   dazzle.printwords(v)

def lids(c,out,t):
 # The two short arches have to survive at thumbnail size too. Keep
 # the individual dark dots in the source until each lid starts to move.
 k=eyelid._blink('crown',t)
 if k<=.001:return
 for x,y in ((516,197),(632,174)):
  cut=sk.Path()
  cut.addCircle(x,y,14.7)
  eyelid._clear_ink(c,cut,out[y-16:y+16,x-16:x+16],x-16,y-16)
  v=Paper(c,t)
  with v.at(x,y,1.+.388*k,-10.8,1.):
   arch=7.51*k
   ht=11.15-8.04*k
   v.curve([(-11.,arch),(-10.7,arch-1.32*ht-2.21*arch,
           10.7,arch-1.32*ht-2.21*arch,11.,arch),
           (10.7,arch+1.32*ht-2.21*arch,-10.7,arch+1.32*ht-2.21*arch,-11.,arch),
           ()],N)
def install():
 # First a brief blink, then the kitten smiles as the second paw settles.
 eyelid.CUES['crown']=((99.474,.055,1.099),(100.142,.217,1.421))
 eyelid._crown=lids
 dazzle.take=shot
 iris.through=reveal
