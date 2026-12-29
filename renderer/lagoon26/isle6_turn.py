"""A band of reflected sky crosses the face of the mirror. It covers
the outgoing drawing before revealing any lines of the new one."""
from paper import *
from relay import tint,pool
from indicate import keys,xy,turn
import vanity
A=113.467
B=114.284
def crossing(t):
 return keys(t,((A,-742.,.0),(113.541,-667.,2029.46),
   (114.186,642.,2029.46),(B,741.,.0)))
def coat(v,d,x,stops,mode=sk.BlendMode.kSrcOver):
 p=sk.Paint(BlendMode=mode)
 a=stops[0][0]
 b=stops[-1][0]
 p.setShader(sk.GradientShader.MakeLinear([xy(d*(x+a)),xy(d*(x+b))],
      [tint(c,alpha)for i,c,alpha in stops],[(i-a)/(b-a)for i,c,alpha in stops]))
 v.c.drawPaint(p)
def split(v,d,x,near):
 u=d*x
 p=d*1024.j
 q=d*(1300. if near else -1300.)
 v.clipshape(shape(xy(u+p),xy(u-p),xy(u-p+q),xy(u+p+q),()))
_orig=vanity.pane
def pane(v,t,out,take):
 if not A<t<114.31:return _orig(v,t,out,take)
 if t>=B:return take()
 x=crossing(t)
 d=turn(26.565051)
 if x<452.:
  with v.at():
   if x>-452.:split(v,d,x,True)
   veil=S(t,113.587,113.881)
   if veil<1.:out()
   v.all(L,veil)
 if x>-452.:
  with v.at():
   if x<452.:split(v,d,x,False)
   take()
 # A cool reflection ahead of the bright streak and a short, warm
 # tail behind it. Only the narrow centre is opaque in the mirror.
 coat(v,d,x,((-213.,L,.0),(-173.,L,.056),(-142.,C,.126),
    (-107.,C,.261),(-68.,C,.539),(-26.,C,.958),(-12.,C,1.),
    (13.,C,1.),(57.,C,.768),(93.,L,.504),(142.,L,.186),
    (219.,L,.047),(281.,L,.0)))
 coat(v,d,x,((-197.,WH,.0),(-173.,C,.239),(-153.,C,.0)))
_original=vanity.joined
def joined(v):
 t=v.t
 if not 113.176<=t<114.31:return _original(v)
 u=t-vanity.ZERO
 o=vanity.MODEL
 q=S(t,113.176,113.965)
 center=lerp(vanity.SITE,o.ctr,q)
 radius=lerp(389.,o.r,q)
 edge=S(t,113.567,114.229)
 v.all(mix(P,R,S(t,113.483,114.199)))
 alpha=1.-S(t,113.469,113.783)
 if alpha>.001:
  with vanity.fade(v,alpha):vanity.glee.bright(v,t-vanity.glee.ZERO)
 if t>114.081:vanity.words(v,u)
 with v.at(*xy(center),radius/o.r):
  k=o.r/389.
  rim=o.r+lerp(10.*k,24.,edge)
  v.dot(.0,.0,o.r+lerp(30.*k,35.,q),C,1.-edge,3.31*k)
  # Start with the same cream rim. An occluded dark backing would
  # still leave a hairline on the antialiased outer edge.
  if edge>0.:v.dot(.0,.0,rim+13.*edge,N,S(edge,.0,.112))
  v.dot(.0,.0,rim,C)
  with v.at():
   v.disc(.0,.0,o.r)
   vanity.inside(v,o,t)
  if not A<t<B:return
  x=crossing(t)
  a=S(t,A,113.681)*(1.-S(t,114.062,B))
  d=turn(26.565051)
  with v.at():
   v.disc(.0,.0,rim+13.*edge)
   v.disc(.0,.0,vanity.MODEL.r+.28,True)
   coat(v,d,x,((-116.,P,.0),(-58.,P,.464*a),
       (-7.,WH,.808*a),(24.,C,.776*a),(108.,P,.0)))
def install():
 if getattr(vanity,'_isle6_veil',False):return
 vanity._isle6_veil=True
 vanity.pane=pane
 vanity.joined=joined
