"""A pearl of daylight comes through the seventh print.

The glossy stock shares the portrait's projection until the narrow edge.
The little sea and the hull then resume on separate layers, in that order."""
import numpy as np
from math import sin,cos,radians
from functools import wraps
import straightsea as room
from paper import sk,S,op,pm,WH
def grad(v,p0,p1,lights):
 ps=sk.Paint(pm(WH))
 ps.setShader(sk.GradientShader.MakeLinear([p0,p1],
     [op(c,x)for t,c,x in lights],[t for t,c,x in lights]))
 v.c.drawRect(sk.Rect.MakeLTRB(-318.4,-315.4,318.4,350.4),ps)
def film(v,o,amp,angle,lean,blur,clr):
 # A band of light reflected in coated paper, in the card's own space.
 a=radians(angle)
 d=np.array([cos(a),lean,-sin(a)])
 u=o.O-o.normal*2.92
 r=d-2.*np.dot(d,o.normal)*o.normal
 y=r@o.faces[:,:2]
 if y@y<.001:return
 # The signed coordinate on the panel is dot(reflect(camera),d).
 p=float(u@r);size=blur*np.linalg.norm(u)
 if abs(p)>size*1.2+428.*np.linalg.norm(y):return
 A=tuple(y*((-p-size)/(y@y)))
 B=tuple(y*((size-p)/(y@y)))
 levels=[(0.,.0),(.174,.05),(.335,.225),(.471,.4),(.6,.52),(.693,.75),
          (.711,.89),(.768,.929),(.79,.33),(.841,.27),(.89,.058),(1.,.0)]
 grad(v,A,B,[(s,clr,amp*k)for s,k in levels])
def radial(v,x,y,r,col,alpha):
 ps=sk.Paint(pm(WH))
 ps.setBlendMode(sk.BlendMode.kScreen)
 ps.setShader(sk.GradientShader.MakeRadial((x,y),r,[op(c,a*alpha)for t,c,a in col],[t for t,c,a in col]))
 v.c.drawCircle(x,y,r,ps)
def sheen(v,t,o,b,a,tilt,lead,width):
 # A sliver of window light as the portrait starts to leave the light.
 # Screen-space panel projected along its normal in the plane of the stock.
 f=t*60.
 yaw=S(o.yaw,.21,45.)
 drift=S(f,11446.5,11466.5)
 origin=lead+70.*drift+102.*yaw
 slope=tilt-.057*yaw
 w=width*(1.-.37*yaw)
 gloss=b*(1.-S(f,11463.4,11472.78))
 if gloss<=.001 and not a:return
 # No discontinuities when the margin is foreshortened.
 d=1.+slope*slope
 r=(origin-w)/d;h=(origin+w)/d
 coeffs=[(.0,.0),(.15,.103),(.22,.274),(.43,.42),(.57,.77),
          (.598,.95),(.639,.95),(.665,.39),(.76,.164),(.845,.0),(1.,0.)]
 grad(v,(r,slope*r),(h,slope*h),[(q,0xffe5f5ff if q<.585 else 0xfffff6de,gloss*k)for q,k in coeffs])
 if a:
  # Through the stock, mirror the location of the sun on the other side.
  x=52.-8.1*(t-191.076)
  y=-78.-12.*(t-191.076)
  e=S(f,11458.,11469.)*(1.-S(f,11470.,11474.))
  radial(v,x,y,214.,[(.0,0xffb3d2ff,.179),(.411,0xffffe8bf,.53),(.558,0xffffe8bd,.84),
                   (.625,0xffffedd1,.939),(.726,0xfffdc16c,.219),(1.,0xffffb385,0.)],a*e)
def surface(v,t,o):
 f=t*60.
 if not 11446.5<f<11497. or o.oblique<.015:return
 shadow,gain,roomlight=.151,.399,.208
 u=S(f,11446.5,11457.5)*(1.-S(f,11482.,11497.))
 c=o.oblique
 p=(1.-c)**5
 k=S(c,.987,.37)
 back=o.inside
 with o.plane(v,-2.92):
  a=u*shadow*k*(1.-p)*(.57 if back else 1.)
  if a>.002:
   s=-1. if back else 1.
   grad(v,(-321.*s,-152.),(321.*s,155.),[(0.,0xff334879,a*1.31),(.62,0xff638ed2,a*.52),(1.,0xff96cafe,a*.05)])
  if not back:
   sheen(v,t,o,.202*u,.086,.34,102.,143.)
  a=u*gain*(.512*k+.702*p)
  if a>.002:
   sl=1. if back else -1.
   grad(v,(295.*sl,-255.),(-270.*sl,284.),[(0.,0xfffff0c1,a),(.46,0xfffef5d8,a*.506),(.72,0xffacccee,a*.156),(1.,0xffd6e8ff,0.)])
  if back and roomlight and f>11475.:
   b=roomlight*u*S(f,11476.,11482.)
   if b>.0003:film(v,o,b,3.04,.375,.144,0xfffff4d6)
def install():
 old=getattr(room.views,'_before398',room.views)
 if old is not room.views:return
 @wraps(old)
 def views(v,t):
  ret=old(v,t)
  if 11446.5<t*60.<11497.:surface(v,t,room.left(t))
  return ret
 views._before398=old
 room.views=views
