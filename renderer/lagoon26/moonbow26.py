"""Hold the third window's sunlight in the roundel until the cream
lip of its frame comes into focus. Close up onto the carriage."""
from paper import *
import rollingglass as rr,rail,coastline as sea,hushwindow as physical,oceanroom26 as room
from relay import pool,ray,tint
from math import sqrt
from softstop26 import e
def pupil(pl,q,s):
 x,y=pl['register'];w=rr.width(pl['glass'])
 ax,ay,r=sea.sun(q)
 k=sea.drift(s/.669,.468,.503)
 scale0=27.15*8.2/(48.*r)
 mag=lerp(lerp(scale0,1.,k),scale0**(1.-k),.357)
 sx=lerp(x,lerp(1564.,ax,sea.drift((s+.024)/.646,.51,.469)),S(s,.035,.197))
 sy=lerp(y,lerp(210.7,ay,S(s,.071,.612)),S(s,.066,.205))
 return sx,sy,mag,x,y,w
def opening(pl,s):
 a=S(s,.031,.247)*(1.-S(s,.318,.741))
 k=S(s,.025,.264)*(1.-S(s,.341,.763))
 h=371.+66.*a
 w=780.-215.*a
 r=85.+336.*k
 path=sk.Path()
 path.addRoundRect(xywh(39.*a,4.*a,2.*w,2.*h),r,r)
 if s>.662:
  add=S(s,.662,.978)
  for j in (-1,1):path.addRoundRect(xywh((1670.+251.*(1.-add))*j,.0,1560.,742.),85.,85.)
 path.transform(rr.transform(pl['glass']))
 return path
def mist(v,s):
 k=sea.drift((s-.131)/.685,.27,.276)
 amount=S(s,.069,.346)
 if amount<.001:return
 if k>=1.:return v.all(N)
 def color(w):
  color=mix(C,N,w)
  c=mix(mix(C,0xff73bdfd,w),mix(0xff73bdfd,N,w),w)
  return mix(color,c,.612)
 uv=[.0,.22,.62,1.]
 cols=[tint(color(sat(k+(.219*d-.16)*4.*k*(1.-k))),amount)for d in uv]
 r=sk.GradientShader.MakeRadial((1510.-92.*k,251.+97.*k),1777.,cols,uv,sk.TileMode.kClamp)
 v.c.drawRect(rect4(-1.,-1.,1922.,1082.),sk.Paint(Shader=r))
def fade(v,s,start,span):
 if s<.35:rail.express(v,span-.345+sea.catchup(s),span,reflected=False)
 mist(v,s)
 if .026<s<.563:
  glow=e(s,.026,.183,.563)
  d=S(s,.061,.483)
  x=1560.-d*147.;y=216.+d*86.
  pool(v,x,y,162.+558.*d,165.+564.*d,0xfffeeab8,.923*glow)
  pool(v,1561.-d*62.,y,62.+477.*d,94.+528.*d,0xfffef5e1,.732*glow)
def edge(v,pl,q,s,d):
 mask=S(s,.706,.885)
 if mask<.0001:return
 with v.at():
  v.c.concat(rr.transform(pl['bead']))
  v.sq(.0,.0,1595.,777.,C,102.,mask,3.)
  add=S(s,.662,.978)
  for j in (-1.,1.):
   v.sq(j*(1670.+251.*(1.-add)),.0,1595.,777.,C,102.,mask,3.)
  v.sq(.0,.0,1582.,767.,0xff6e94c8,97.,.612*d*mask,2.47)
def install():
 room.install()
 room.aperture=opening
 room.finish=edge
 rr.before=fade
 rr.aperture=pupil
