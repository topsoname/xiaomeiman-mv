"""Keep the wink in place for the sound of the exposure. The framing
tracks the same path in a single smooth deceleration, before the gaze
catches the light on the outer dial."""
from dataclasses import replace
import cabinet, aureole as halo, shutter
from paper import N,S,lerp
from indicate import keys
from surf6_glass import MARK
def line(t):
 if not 185.59<t<186.077:return original(t)
 f,p,face=original(t)
 s=cabinet.rig(t-MARK)
 old=(1.-f.setup.z/s.z)/.484
 u=keys(t,((185.601,.0,.0),(185.667,.137,3.673),
    (185.773,.556,4.026),(185.839,.816,3.41),
    (185.937,.989,.49),(185.996,1.,0.)))
 du=u-old
 f.setup=replace(f.setup,x=f.setup.x+du*(458.-s.x),
    y=f.setup.y+du*(628.-s.y),
    roll=f.setup.roll-.73*du,z=f.setup.z-.484*du*s.z)
 return f,p,face
def travel(t):
 x,y,r=previous(t)
 if halo.SHRINK<t<185.941:
  x=lerp(967.,halo.CX,S(t,halo.SHRINK,185.914))
  r+=34.*S(t,185.691,185.787)*(1.-S(t,185.796,185.94))
 return x,y,r
_sign=halo.sign
def sign(v,t):
 if not 185.697<=t<185.791:return _sign(v,t)
 # Allow each line to disappear before the narrowing rim reaches its
 # left side. This preserves all the sung onsets and the full wink.
 a=1.-S(t,185.697,185.77)
 b=1.-S(t,185.704,185.778)
 if a>0.:v.sing('keep',350.,315.,125,N,'m700',1.19,0,2,how='rise',lead=(.137,.149),amplitude=.648,a=a)
 if b>0.:v.sing('keep',394.,547.,178,N,'m900',1.15,2,4,how='hit',lead=(.146,.189),a=b)
_words=halo.titles
def words(v,t,a=1.):
 if not 185.738<t<186.182:return _words(v,t,a)
 # The first small character waits just over a frame, enough for the
 # white edge of the old exposure to have passed its entire column.
 from paper import C
 v.sing('halo',1489,379,110,C,'m650',1.15,0,3,how='bloom',lead=(.065,.139,.145),a=a)
def samples(t):
 count,angle=prior(t)
 if 185.595<t<185.967:
  k=S(t,185.601,185.729)*(1.-S(t,185.765,185.946))
  angle*=1.-.352*k
 return count,angle
def install():
 global original,previous,prior
 if getattr(cabinet,'_surf6_return',False):return
 cabinet._surf6_return=True
 original=cabinet.portrait
 previous=halo.dive
 cabinet.portrait=line
 halo.dive=travel
 halo.sign=sign
 halo.titles=words
 prior=shutter.samples
 shutter.samples=samples
