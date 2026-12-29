"""Re-project foot contacts on the planks as the viewing angle changes.
The ivory glass surround sits slightly lower and closer than the body.
"""
import surf6_quay as deck
import puma29 as dolly
from surf6_glass import MARK
from math import sin,cos,pi,degrees
from cmath import phase
from paper import sk,S
import catchlight
def contact(f):
 # Find the lowest point of the inner lens cylinder in screen space.
 s=f.setup
 def project(a):return s.world(f.vec(205.*cos(a),16.+205.*sin(a),63.))
 a,b=.29*pi,.71*pi
 for i in range(26):
  u,v=(2.*a+b)/3.,(2.*b+a)/3.
  if project(u).imag<project(v).imag:a=u
  else:b=v
 return project((a+b)*.5)
class Shadow:
 def __init__(self,v):
  self.v=v
  self.f=catchlight.Finder(catchlight.rig(v.t-MARK))
  self.eye=contact(self.f)
  self.blend=S(v.t,184.016,184.123)
 def __getattr__(self,k):return getattr(self.v,k)
 def world(self,x,y,z=.0):
  return self.f.setup.world(self.f.vec(x,y,z))
 def oval(self,x,y,w,h,c,a=1.,sw=0.):
  if w not in (866.,316.,133.):return self.v.oval(x,y,w,h,c,a,sw)
  inv=sk.Matrix()
  self.v.c.getTotalMatrix().invert(inv)
  def feet(p):
   u=inv.mapXY(p.real*self.v.k,p.imag*self.v.k)
   return complex(u.x(),u.y())
  roll=.0
  if w==866.:
   l=feet(self.world(-289.,197.));r=feet(self.world(289.,197.))
   mid=(r+l)*.5
   p=mid+complex(-2.,.79)
   roll=degrees(phase(r-l))
   width=w*abs(r-l)/(578.*1.27)
  else:
   p=feet(self.eye)
   if w==133.:p-=1j
   width=w*abs(feet(self.world(-85.,16.,63.))-feet(self.world(85.,16.,63.)))/(170.*1.27)
  start=complex(x,y)
  p=start+(p-start)*self.blend
  with self.v.at(p.real,p.imag,1.,roll*self.blend):
   self.v.oval(.0,.0,w+(width-w)*self.blend,h,c,a,sw)
def shot(v,u,r):
 if not 184.015<v.t<184.614:return land(v,u,r)
 return land(Shadow(v),u,r)
def setup(p):
 global land
 dolly.setup(p)
 if not globals().get('land'):
  land=deck.deck
  deck.deck=shot
base=dolly.Angles(when=(184.021,184.879,.195,.193),curve=-.115,bias=.043,
  earlier=.064,lift=6.73,side=2.4,ease=.086,depth=.84,light=.276,
  stream=.326,gap=31.8,ink=.16,bloom=15.,pause=.149,peak=.354)
def install():setup(base)
