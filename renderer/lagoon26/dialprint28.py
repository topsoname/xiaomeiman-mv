"""The tiny star imprisons its last reflection, then uncovers the portrait.
Expose the real kitten negative behind the dial rather than a white cutout.
"""
from hn_tint import *
import dialskin28 as dial
import redmorning as dawn
import seaphoto as portrait
from indicate import xy
ORIGINAL=dawn.proof
def mask(v,centre,inner,outer,a=1.):
 # This clips only an isolated, complete picture layer, not the outer bezel.
 if outer<=.02:return
 p=sk.Paint(AntiAlias=True)
 colors=[op(WH,a),op(WH,a),op(WH,.905*a),op(WH,.50*a),op(WH,.095*a),op(WH,.0)]
 lo=max(.001,min(.986,inner/outer))
 stops=[.0,lo,lerp(lo,1.,.19),lerp(lo,1.,.5),lerp(lo,1.,.81),1.]
 p.setShader(sk.GradientShader.MakeRadial(xy(centre),outer,colors,stops))
 p.setBlendMode(sk.BlendMode.kDstIn)
 v.c.drawPaint(p)
def printgate(v,t,phase,radius,method,preset):
 if t>=85.476 or method!=4:return ORIGINAL(v,t,phase,radius,method)
 unit=radius/500.
 sun=complex(-184.,-228.-22.*S(phase,-.1,1.899))*unit
 if preset==1:
  u=S(t,84.947,85.391)
  o=86.+759.*u;d=43.+87.*sin(pi*u)
  alpha=S(t,84.951,85.026)
 elif preset==2:
  u=S(t,84.933,85.437)
  o=87.+886.*u;d=81.+156.*sin(pi*u)
  alpha=S(t,84.958,85.122)
 elif preset==3:
  u=S(t,84.968,85.315)
  o=82.+789.*u;d=68.+146.*sin(pi*u)
  alpha=S(t,84.968,85.169)
 elif preset==4:
  u=S(t,84.945,85.379)
  o=265.+784.*u;d=204.+206.*sin(pi*u)
  alpha=S(t,84.947,85.232)
 else:raise ValueError(preset)
 if alpha<=.0:return
 R=lerp(393.,radius,S(t,85.004,85.171))
 with v.at():
  v.disc(.0,.0,R)
  v.c.saveLayer(sk.Rect.MakeLTRB(-R-1.,-R-1.,R+1.,R+1.),None)
  with v.at(-radius,-radius,unit):
   portrait.scene(v,phase)
  if o-d<radius+abs(sun) or alpha<1.:
   mask(v,sun,o-d,o,alpha)
  v.end()
def fit(preset,face=1):
 dial.fit(face)
 dawn.proof=lambda v,t,p,r,m:printgate(v,t,p,r,m,preset)
def install():fit(1)
