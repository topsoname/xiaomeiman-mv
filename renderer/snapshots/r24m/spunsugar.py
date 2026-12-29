"""A flower from the spun sugar. Reveal the blue silhouette at the
paper stick, leaving the tufts and petal in the foreground."""
from paper import *
from indicate import xy
import gesture,cottoncloud as cotton
from moonwake import blend
FLOWER=37.745

def stars(v,t):
 u=t-FLOWER
 for x,y,r,delay,life,drift in ((1150,194,12,.006,.66,-21),(1123,146,5,.12,.65,15),
    (1246,282,18,.13,.81,26),(1277,229,6,.26,.84,8),
    (1044,107,8,.34,.92,22),(1112,158,14,.61,.93,-21),
    (1171,183,6,.728,.84,-6),(1168,586,9,.85,.61,25)):
  q=S(u,delay,delay+life)
  if q>0 and q<1:v.star(x+drift*q,y-31*q,r*sin(pi*q)**2,U,1,-12+29*q,1.38)
def newtype(v,t):
 v.sing('candy',1512,501,182,[N,R,N],'m900',1.075,7,how='pop',r=-7)
 u=t-FLOWER
 v.star(1407,308,38*fly(u,.37,.42),R,1,14*u,1.25)
def backdrop(v,t):
 v.all(C)
 if t<FLOWER:v.dot(386,531,444+1610*(1.-S(t-35.92,1.397,1.825)),L)
 else:v.dot(386,531,444+55*sat((t-FLOWER)/1.417),L)
 stars(v,t)

def wash(v,a=1.,paper=J):
 m=1.-a;red,green,blue=[((paper>>k)&255)*a/255. for k in (16,8,0)]
 mat=sk.ColorFilters.Matrix([m,0,0,0,red,0,m,0,0,green,0,0,m,0,blue,0,0,0,1.,0])
 v.c.saveLayer(None,sk.Paint(ColorFilter=mat))
def develop(v,t,p,fn):
 if t<=37.608:return
 if t>=38.049:return cotton.position(v,p,fn)
 # Over the blue sky, let the fingers develop their colour, not
 # their opacity. The paper stem belongs behind the fingers throughout.
 tint=mix(L,mix(J,U,.161),S(t,37.607,37.695))
 wash(v,1.-S(t,37.75,38.049),tint)
 cotton.position(v,p,fn)
 if t<37.874:
  e=S(t,37.608,37.874)
  r=164.+1248.*e
  wet=(round(255*S(t,37.617,37.69))<<24)|0xffffff
  paint=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  hand=cotton.screen(t,cotton.RIGID)+42.j
  paint.setShader(sk.GradientShader.MakeRadial(xy(hand),r,[wet,wet,0xffffff],[.0,max(.001,1.-314./r),1.]))
  if t<37.702:
   edge=hand-150.+265.*S(t,37.612,37.659)
   wipe=sk.GradientShader.MakeLinear([xy(edge-5.),xy(edge+5.)],[0xffffffff,0xffffff])
   radius=sk.GradientShader.MakeRadial(xy(hand-11j),104.,[0xffffffff,0xffffffff,0xffffff],[0.,.756,1.])
   wipe=sk.Shaders.Blend(sk.BlendMode.kDstIn,radius,wipe)
   paint.setShader(sk.Shaders.Blend(sk.BlendMode.kSrcOver,paint.getShader(),wipe))
  v.c.drawPaint(paint)
 v.end()
def sugar(v,t):
 p=(t-FLOWER)/1.417
 u=t-35.92
 backdrop(v,t)
 if t>=38.066:cotton.girl(v,p)
 else:
  develop(v,t,p,cotton.coat)
  if t<37.714:gesture.cotton(v,u,False)
  else:cotton.position(v,p,cotton.lamp)
  develop(v,t,p,cotton.holds)
  blend(v,1.-S(t,37.928,38.066),gesture.bloom,u)
 if t<=37.758:
  v.sing('candy',464.,419.,112.,N,'m700',1.08,0,5,how='rise',a=1.-S(t,37.338,37.634))
  v.sing('candy',621.,608.,168.,R_ON_SKY,'m900',1.12,5,7,how='rise',amplitude=.441,lead=.178,a=1.-S(t,37.612,37.753))
 newtype(v,t)
