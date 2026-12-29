"""Hand a curved rim to the surf. Luminance tapers before the greatest travel."""
import nearshore as rack
import diopter as ref, enamel, sunfinder as s,shutter
from paper import *
from indicate import xy
from relay import tint,pool
from math import log
MARK=15.093
def sizes(t,r):
 pct=ref.run(t,14.838,16.107,.31)
 z=r*exp(log(1.653)*pct)
 u=res(t,MARK,16.046)
 frac=.79*sc(u)**1.185+.21*S(u,.095,.805)
 h=lerp(z,1132.,frac)
 # Far content drifts into the wide view; no extra left/right wobble.
 d=S(t,15.063,15.953)
 return h,z,lerp(r/ref.s.SIGHT,1.,d),d
def precision(v,t,front,case):
 grow=S(t,MARK,15.261)
 leave=1.-S(t,15.47,15.945)
 colour=S(t,15.305,15.642)
 u=S(t,MARK,15.44)
 k=grow*leave
 if k<.001:return
 # The enamel rim resolves into light over the water. Dark on the
 # bright surroundings at first, then cool on the backlit sea.
 base=lerp(16.,29.,u)
 shade=mix(0xff142542,0xff5076ab,colour)
 v.dot(.0,.0,front+.40*base,shade,k,1.25*base)
 v.dot(.0,.0,front+.998*base,shade,.518*k,.621*base)
 v.dot(.0,.0,front+1.366*base,shade,.13*k,.418*base)
 v.dot(.0,.0,front+.938*base,0xffd2ddf2,(1.-colour)*k*.775,2.4)
 v.arc(.0,.0,front+.42*base,16.-21.*u,67.,0xffffd486,2.37,k*.93)
 v.arc(.0,.0,front+.43*base,157.+42.*u,84.,0xffbcdef7,2.37,k*.83)
 v.dot(.0,.0,front+1.36,C,k*.717,2.22)
def angle(t):
 if 14.798<t<15.185:return 5,.4
 if 15.185<=t<15.394:return 7,.4
 if 15.394<=t<15.94:return 9,.40
 if 15.94<=t<16.095:return 5,.285
 return ref.default_angle(t)
def install():
 rack.MARK=MARK
 rack.install()
 ref.surfaces=rack.sizes=sizes
 rack.rim=precision
 shutter.samples=angle
