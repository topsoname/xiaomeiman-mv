"""Expose the ink from a passing bank of light. Let the last letter settle
before the jib lifts the cotton out of view. No change to the voice, the
duration of the shot, or the following lyric."""
import argent33 as moon
from argent33 import *
from hn_tint import stroke
@dataclass(frozen=True)
class Press:
 raise_last:float=.071
 sweep:float=.75
 turn:float= .55
 edge:float=.64
 point:float=.892
 span:float=.248
 ink:float=.321
 gleam:float=.292
 drum:float=.0
 def mod(self,**items):return replace(self,**items)
K=Press()
Z=B.new(sun=.188,soft=.72,line=.672,short=.68,grit=.874,shade=.43,pearls=.838)
tests=[None,(Z,None),(Z,K),(Z,K.mod(sweep=.886,turn=1.93,edge=.45,point=.978,gleam=.52)),
 (Z,K.mod(sweep=.641,turn=1.02,edge=.79,point=.68,span=.27,gleam=.14)),
 (Z,K.mod(raise_last=.044,sweep=.141,turn=.41,edge=.718,point=.71,span=.233,gleam=.0)),
 (Z,K.mod(raise_last=.082,sweep=.961,turn=.306,edge=.416,point=1.,span=.276,gleam=.38))]
pre=[None]
def use(key):
 pre[0]=key
 moon.use(key[0]if key else None)
def cue(t,i,p):
 o=Q['sheet'][1][i]-(.21 if i<3 else .251)
 if i==3:o-=p.raise_last
 if i==1:o-=.019
 if i==2:o+=.004
 # Each stroke belongs to a fixed patch of linen; the clock of the
 # curved shadow remains independent of how the sheet bends.
 dt=t-o
 mag=lerp(p.point,1.,arrive(dt,.0,p.span+.045))
 develop=S(dt,.0,p.span)
 return mag,develop
def reveal(v,n,xyz,i,letter,k,sun,r,test):
 opt=pre[0]
 if not opt or not opt[1]:return former(v,n,xyz,i,letter,k,sun,r,test)
 p=opt[1]
 scale,progress=cue(v.t,i,p)
 if progress<=0.:return
 if progress>=1. and scale>=.99999:return former(v,n,xyz,i,letter,1.,sun,r,test)
 pts,verbs,ids,rule=dye.thread(letter)
 z=dye.curvepoints(n,xyz,pts*scale,test)
 z[ids]=2.*z[ids]-.5*(z[ids-1]+z[ids+1])
 path=sk.Path.Make([tuple(q)for q in z],verbs,[],rule,True)
 side=complex(*n[8,6])
 heat=S(abs(side-sun)/r,1.7,.44)
 col=N if i<2 else mix(R,0xffbd201a,heat*test.bleed)
 start=np.array([cos(p.turn),sin(p.turn)])
 mid=np.mean(n[8:10,6],axis=0)
 local=(z-mid)@start
 span=(local.max()-local.min())
 softness=p.edge*span
 pace=progress*(span+2.*softness)+local.min()-softness
 a=mid+start*(pace-softness)
 b=mid+start*(pace+softness)
 # Subtle warm halo *inside* the stroke only. Maintain counters at phone size.
 faint=(1.-p.sweep)*progress
 strong=progress+(1.-progress)*p.sweep
 get=mix(col,0xffffc963,p.gleam)
 core=mix(col,get,.52)
 ink=[op(col,strong),op(core,lerp(strong,faint,.18)),
      op(get,lerp(strong,faint,.60)),op(col,faint)]
 curve=stroke(a,b,ink,[0.,.337,.692,1.])
 v.c.drawPath(path,curve)
former=dye.trace
def setup(which):
 moon.start(None)
 dye.trace=reveal
 use(which)
def install():setup(tests[2])
