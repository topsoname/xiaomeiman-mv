"""Animate the lock tucked into her comb. A few paint tests on the upwind temple."""
from baypin40 import *
from camellia40 import pulse
import baypin40 as pin
def wisp(v,s,u):
 if not s:return
 d=2.75*hair.breeze(u-.076)-1.112*hair.breeze(u-.247)
 x,k=[(-10.68,.81),(-13.57,.68),(-15.04,.74),(-12.6,.55),(-11.98,.76)][s-1]
 h=(1.3 if s==4 else 0.)
 # One airy lock crossing only the upwind edge of the comb.
 with v.at(x,0.):
  line=shape((630.,123.),(634.,156.,663.+d,202.-h,705.+d,214.),
                (661.+d,205.4,633.,156.,630.,123.),())
  v.path(line,0xff142749,a=.974)
  if s==5:return
  with v.at(-1.,0.):
   v.curve([(623.,114.),(641.,158.,669.+d,207.,697.+d,219.),
                   (667.+d,209.,638.,159.,623.,114.),()],
                   0xff62799b,a=.62*k)
def style(q,s):
 def add(v,t):
  brush(v,t,q);wisp(v,s,t-hair.zero)
 return add
def install():
 q,s=8,1
 prior=motion.animate_face
 def act(name,t,out,outside,mirrored=False):
  prior(name,t,out,outside,mirrored)
  if name=='aeronaut' and 173.388<t<176.408 and not outside(609.,89.,747.,225.):
   surf=motion_eyes._surface(out)
   style(hair.forms[q],s)(Paper(surf.getCanvas(),t),t)
   surf.flushAndSubmit()
 motion.animate_face=act
