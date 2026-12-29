"""Continuous lighting in the three photographs that show her turn.
All five hand-inked lobes are matched to the direction of the moving window."""
from paper import *
from carmine26 import read,facet,at
import motion as motor,motion_eyes as lashes,arcface,cut,bluehour as bh
rows=read('TwinLight01-light.json','f1d23f5bb596d3009288698173d72e2d4a9e0766c927bb7f2aa47e184489cef8')
mark=read('PairBearings01.json','4d637189d42a66a497b53e34d98f70ecc8803d62fe47b9d8b2735319eb7be8ec')['mark']
keys=np.array([rows[str(i)]for i in range(11656,12096)])
del rows
A,B=194.267,201.44
clock=0.
def near(v):
 t=clock
 if not A<t<B:return
 with v.at(mark['x']+.5,mark['y']+.5):
  strength=.817+.134*event(t,195.14,.798)
  facet(v,t,at(t,keys,11656),mark['tips'],mark['diam'],strength)
def light(v,r,diam):
 t=clock
 if not A<t<B:return
 with v.at(.0,.0,r/73.):
  tips=[x for j in range(5) for x in (73.,-90.+72.*j)]
  width=diam*73./r
  strength=(.78-.235*S(t,199.3,200.793))*(1.-S(t,201.021,201.431))
  facet(v,t,at(t,keys,11656),tips,(width,width),strength)
def install():
 if getattr(motor,'_twin26',False):return
 motor._twin26=True
 draw=cut.draw
 def moment(v):
  global clock
  previous=clock;clock=v.t
  try:return draw(v)
  finally:clock=previous
 cut.draw=moment
 animation=motor.animate_face
 def press(name,t,x,outside,mirrored=False):
  animation(name,t,x,outside,mirrored)
  if name=='touch' and A<clock<B and not outside(620,105,885,358):
   sf=lashes._surface(x);near(Paper(sf.getCanvas(),t))
 motor.animate_face=press
 front=bh.ink
 def head(v,t):
  front(v,t)
  if A<clock<B:
   with v.at(710.48,372.28,1.,1.13+1.29*sin((t-199.11)*7.7)):
    light(v,93.66,46.4)
 bh.ink=head
 old=arcface.Face.fringe
 def fringe(self):
  old(self)
  with self.v.at(1433.5+.42*self.w,373.+.74*self.w,1.,12.+3.86*self.w-1.68*self.puff):
   light(self.v,96.52,46.36)
 arcface.Face.fringe=fringe
 motor._rig.cache_clear()
