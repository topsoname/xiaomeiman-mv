"""A circle of warm light over two profiles recedes into a moon.
Expose the far water before the rail, then return to the same shoulder."""
from paper import *
from sunlace import fade
import harbor as h
import starwell as stars
import pinwhorl as day
from indicate import xy
ZERO=127.861
BEGIN=127.124
END=128.469
def colours(v,t,m):
 a=day.sky(t)
 if m==0:
  v.all(mix(a,D,S(t,127.251,128.133)))
  return
 late=.181 if m==1 else .274
 def key(x):
  s=S(t-x*late,127.128,128.157)
  # Keep a dusk tone close to the last trace of peach.
  mid=0xff5975ad if m==1 else 0xffbc889c if m==2 else 0xffb5819a
  return mix(mix(a,mid,1.-(1.-s)**2),D,s*s)
 p=sk.Paint()
 p.setShader(sk.GradientShader.MakeLinear([(0.,-2.),(0.,1081.)],[key(k/4.) for k in range(5)]))
 v.c.drawPaint(p)
def disk(t,m):
 u=t-ZERO
 nx,ny,nr=stars.moonplace(u)
 x,y=1261.,559.
 r=479.+65.*res(t,day.ZERO,ZERO)
 a=S(t,127.442,128.39)
 s=S(t,127.338,128.323) if m!=2 else S(t,127.271,128.435)
 if m>=3:
  a=S(t,127.307,128.18)
  s=S(t,127.229,128.205)
  b=S(t,127.291,128.182)
  return lerp(x,nx,a),lerp(y,ny,b)-33.3*sin(pi*b)**2,lerp(r,nr,s)
 return lerp(x,nx,a),lerp(y,ny,a)-28.*sin(pi*a)**2,lerp(r,nr,s)
def moon(v,t,m):
 x,y,r=disk(t,m)
 r1=S(t,127.561,128.371)
 v.dot(x,y,r,C)
 v.dot(x,y,r*1.09,C,.37*r1,2.)
 v.dot(x,y,r*1.28,C,.21*r1,2.)
 return x
def transfer(v,m=3):
 t=v.t;u=t-ZERO
 q=stars.Exposure(t)
 pan=ease(u/3.213)
 colours(v,t,m)
 g=1.-S(t,127.296,127.823)
 l=S(t,127.559,128.18)
 if l>.001:
  with fade(v,l):h.stars(v,u,107,412,avoid=((110,160,812,549),(1054,180,1809,608)))
 x=moon(v,t,m)
 a=S(t,127.762,128.258) if m<3 else S(t,127.915,128.274)
 if a>.001:
  with fade(v,a):h.lastboat(v,u,x,611.-6.5*pan)
 if g>.001:
  with fade(v,g):day.lights(v,t)
 away=1.-S(t,127.469,127.943) if m<3 else 1.-S(t,127.395,127.834)
 if away>.001:
  with fade(v,away):
   if m==0 or m==3:day.tenderness(v,t)
   else:
    v.c.translate(1552.,1135.)
    dist=S(t,127.426,128.13)
    s=1.-(.24 if m==1 else .37 if m==2 else .111)*dist
    v.c.scale(s,s)
    v.c.translate(-1552.,-1135.)
    day.tenderness(v,t)
 words=1.-S(t,127.4,127.794)
 if words>.001:
  with fade(v,words):day.labels(v,t)
 level=S(t,127.902,128.359) if m<3 else S(t,127.969,128.305)
 if level>.001:
  with fade(v,level):
   with v.at(0.,921.):h.rail(v,q.x0,pan,.0)
 shot=S(t,127.891,128.378) if m<3 else S(t,127.984,128.347)
 if shot>.001:
  with fade(v,shot):h.lookout(v,u,pan)
 h.words(v,u)
 if level>.001:
  with fade(v,level):stars.beaker(v,q)
