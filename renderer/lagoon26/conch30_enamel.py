"""An earlier, unbroken cream lip on the train glass. Preserve the sun,
camera, train, gulls, old fade alpha, text, hand straps and the settled rim.
May be installed on its own or alongside conch30_groyne."""
import moonbow26 as m
from paper import S,sk,C,N,mix,sat,rect4,xywh
from rollingglass import transform
from relay import tint
from softstop26 import e
_mist,_opening,_edge=m.mist,m.opening,m.edge
def size(s):
 a=S(s,.031,.247)*(1.-S(s,.318,.741))
 r=S(s,.025,.264)*(1.-S(s,.341,.763))
 k=1.-.598*S(s,.024,.169)
 # Project slightly more room below the waterline so the wake clears the lip.
 h=1.71*a*(1.-k)*S(s,.166,.428)
 f=a*k
 return 39.*f,4.*f+62.*h,1560.-430.*f,742.+132.*(f+h),85.+336.*r*k
def opening(pl,s):
 if s<=.024 or s>=.763:return _opening(pl,s)
 x,y,w,h,r=size(s)
 path=sk.Path()
 path.addRoundRect(xywh(x,y,w,h),r,r)
 if s>.662:
  add=S(s,.662,.978)
  for j in (-1.,1.):
   path.addRoundRect(xywh((1670.+251.*(1.-add))*j,.0,1560.,742.),85.,85.)
 path.transform(transform(pl['glass']))
 return path
def edge(v,pl,q,s,d):
 if s>=.885:return _edge(v,pl,q,s,d)
 if s<=.157:return
 x,y,w,h,r=size(s)
 mask=S(s,.706,.885)
 early=S(s,.157,.387)
 roll=early*(1.-S(s,.439,.757))
 gain=mask+.82*early*(1.-mask)
 with v.at():
  v.c.concat(transform(pl['bead']))
  v.sq(x,y,w+35.,h+35.,N,r+17.,roll*.216,42.)
  v.sq(x,y,w+35.,h+35.,C,r+17.,gain,3.+roll*7.)
  if mask:
   add=S(s,.662,.978)
   for j in(-1.,1.):v.sq(j*(1670.+251.*(1.-add)),.0,1595.,777.,C,102.,mask,3.)
   v.sq(.0,.0,1582.,767.,0xff6e94c8,97.,.612*d*mask,2.47)
def mist(v,s):
 # Same transparency at every time. Lead the colour of the interior by
 # up to four frames while the glare still holds the viewer.
 if not .069<s<.804:return _mist(v,s)
 k=m.sea.drift((s-.131+.079*e(s,.01,.195,.804))/.685,.27,.276)
 amount=S(s,.069,.346)
 if amount<.001:return
 def color(w):
  base=mix(C,N,w)
  blue=mix(mix(C,0xff73bdfd,w),mix(0xff73bdfd,N,w),w)
  return mix(base,blue,.612)
 uv=[.0,.22,.62,1.]
 cols=[tint(color(sat(k+(.219*d-.16)*4.*k*(1.-k))),amount)for d in uv]
 paint=sk.GradientShader.MakeRadial((1510.-92.*k,251.+97.*k),1777.,cols,uv,sk.TileMode.kClamp)
 v.c.drawRect(rect4(-1.,-1.,1922.,1082.),sk.Paint(Shader=paint))
def install():
 m.mist=mist
 m.room.aperture=opening
 m.room.finish=edge
