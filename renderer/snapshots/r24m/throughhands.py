"""One continuous aperture, from a smile to her view across the water.
Use the same camera for the portrait and the two line-art hands. Change
their silhouettes only after the elbows have cleared the frame.
"""
from graphics import *
from viewline import eased
from reflection import density
from acting_curves import Curve as K
from rangefinder import camera
import summer
import finderpose as stage
import horizonhands

ENDLOOK=55.034
roll=K(54.368,1181.,54.513,811.,54.647,414.,54.751,113.,54.83,-143.,54.903,-286.)

def iris(v,t,hands=False):
 # Broad, moving front. A small offset lets the palm pick up the contour
 # before it slips off the original forearm.
 radius=roll(t)+(31. if hands else 0.)
 lo,hi=radius-263.,radius+263.
 r=max(.01,hi)
 uv=np.linspace(0.,1.,25)
 f=np.clip((r*uv-lo)/(hi-lo),0.,1.)
 value=f*f*(3.-2.*f)
 if not hands:value=1.-value
 mask=[round(q*255)<<24|0xffffff for q in value]
 paint=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kDstIn)
 paint.setShader(sk.GradientShader.MakeRadial((946.,414.),r,mask,uv.tolist()))
 v.c.drawPaint(paint)

def portrait(v,t,p):
 if t<54.368:
  stage.framegirl(v,p)
  stage.exposure(v,p)
 elif t<54.92:
  w=1.-.291*S(t,54.575,54.87)
  v.c.saveLayerAlpha(None,round(255*w))
  stage.framegirl(v,p)
  stage.exposure(v,p)
  iris(v,t)
  v.c.restore()
 a=1.-S(t,54.586,54.961)
 if a>.001:
  stage.opening(v,a)
  stage.second(v,a)

def hands(v,t,x,y,r,pan):
 a=S(t,54.494,54.568)*(1.-S(t,55.078,55.338))
 if a<.001:return
 h,theta=camera(t)
 z=1.+.505*eased(t,54.879,55.466,.47,.342)
 if t<54.92:v.c.saveLayer(None,None)
 with density(v,a):
  with v.at():
   v.disc(x,y,r)
   with v.at(946.,434.,z):
    v.c.translate(-946.,-434.)
    with v.at(966.,1132.,h/1254.,theta):
     v.c.translate(-627.,-1254.)
     horizonhands.draw(v,t,z*h/1254.,pan)
 if t<54.92:
  iris(v,t,True)
  v.c.restore()

def coast(v,t,u,p,x,y,r,rim,pan):
 a=S(t,54.64,54.996)
 if a<.001:return
 if t<55.056:v.c.saveLayer(None,None)
 with density(v,a):summer.vista(v,u,p,x,y,r,rim,pan)
 if t<55.056:
  h=lerp(913.,-418.,S(t,54.634,55.056))
  brush=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kDstIn)
  brush.setShader(sk.GradientShader.MakeLinear([(0.,h-359.5),(0.,h+359.5)],
      [0xffffff,0x1fffffff,0x86ffffff,0xddffffff,0xffffffff],[0.,.21,.5,.789,1.]))
  v.c.drawPaint(brush)
  v.c.restore()

def transfer(v):
 t=v.t
 u=t-ENDLOOK
 p=res(t,ENDLOOK,60.116)
 prev=res(t,52.314,ENDLOOK)
 rim=eased(t,54.721,55.133)
 pan=eased(t,54.988,55.515,.357,.501)
 g=eased(t,54.167,55.531,.47,.438)
 x,y=958.+g,521.-60.*g
 r=lerp(513.+27*prev,375+42*p,g)
 v.all(C)
 if rim<1.:v.all(L,1.-rim)
 v.dot(x,y,r,C)
 portrait(v,t,prev)
 coast(v,t,u,p,x,y,r,rim,pan)
 summer.words(v)
 a=S(t,55.284,55.515)
 if a>.001:
  with density(v,a):summer.pair(v,u,p)
 hands(v,t,x,y,r,pan)
