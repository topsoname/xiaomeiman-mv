"""Preserve the first point of light through the turn of the dark tip."""
from paper import *
import pickup
from dataclasses import replace
from score6_wake import Threads
first=pickup.glint
raw_tip=pickup.note

def spacing(t):
 # A constant sweep bracketed by cosine shoulders. Position, speed and
 # acceleration all agree at each join. No hold in front of the first word.
 start=101.143;end=101.731
 head=.138;tail=.137
 if t<=start:return .0
 if t>=end:return 1.
 step=1./(end-start-.5*(head+tail))
 def roll(age,width):
  return .5*step*(age-width/pi*sin(pi*age/width))
 if t<start+head:return roll(t-start,head)
 if t>end-tail:return 1.-roll(end-t,tail)
 return step*(t-start-.5*head)

def glide(m):
 tip,a,b=raw_tip(m)
 t=m.t
 if not 101.143<t<101.766:return tip,a,b
 # Keep the registered spot exactly on the tail. Steer the centre
 # of the existing oval, then hand it back after the printed landing.
 x=lerp(pickup.TX(t),m.note(0).x,spacing(t))
 y0=pickup.TY(t)-73.51*S(t,101.149,101.295)
 y=lerp(y0,m.note(0).y,S(t,101.291,101.737))
 y=lerp(y,tip.y,S(t,101.648,101.766))
 return replace(tip,x=x,y=y),a,b

def point(v,t):
 if t<=101.137:return first(v,t)
 if t>=101.569:return
 m=pickup.Score(t)
 tip,_,_=pickup.note(m)
 u=S(t,101.137,101.199)
 # As the oval turns, the last reflection moves onto its upper side.
 left=S(t,101.169,101.38)
 x=lerp(pickup.TX(t)-6.+10.*S(t,100.98,101.219),tip.x-(.89+9.5*left)*tip.scale,u)
 y=lerp(pickup.TY(t)-2.-8.*S(t,100.98,101.219),tip.y-(7.73-1.9*left)*tip.scale,u)
 r=lerp(17.4*event(t,100.956,.275),10.65-3.08*left,u)*(1.-S(t,101.338,101.569))
 v.star(x,y,r,C,1.,39.*(t-101.09),1.22)

class Opening(Threads):
 def __init__(self,v,tip):
  self.v=v;self.tip=tip
 def poly(self,points,c,w=0,*args,**kwargs):
  t=self.v.t
  if c!=N or w!=4. or not 101.241<t<101.609:
   return super().poly(points,c,w,*args,**kwargs)
  # Leave the small counter clear while the ink fans away.
  k=S(t,101.285,101.342)*(1.-S(t,101.532,101.608))
  a=args[0] if args else 1.
  p=sk.Paint(pm(c,1.,w))
  x=self.tip.x
  z=self.tip.scale
  p.setShader(sk.GradientShader.MakeLinear([(x+51.3*z,.0),(x+76.53*z,.0)],
     [op(c,a*(1.-k)),op(c,a)]))
  self.v.c.drawPath(polygon(points),p)
