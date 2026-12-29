"""A clearer silhouette across the profile in the one-turn portrait.
The floor foot, weighting, existing head-spot, orbit and cut stay fixed.
"""
import pivot as body,turning
from pivot import Rxyz,vec,S,Limb
BEGIN=179.52
END=181.666
def pulse(t,start,peak,stop):
 return S(t,start,peak)*(1.-S(t,peak,stop))
class Turn(body.Dance):
 def leg(self,s):
  old=super().leg(s)
  if s>0 or not .59<self.t<1.91:return old
  # Open the lifted ankle a little before the bent knee crosses the
  # standing leg. The toes follow by a fraction of a beat.
  t=self.t
  def trail(u):return pulse(u,1.085,1.369,1.761)
  relax=4.34*trail(t+.016)
  point=9.89*trail(t-.037)+8.21*pulse(t,.626,.983,1.292)
  B=old.B@Rxyz(relax)
  C=old.C@Rxyz(relax+point)
  ankle=old.joint+B@vec(0.,299.)
  heel=ankle+C@vec(0.,76.,-32.)
  toe=ankle+C@vec(0.,75.,137.)
  return Limb(s,old.root,old.joint,ankle,heel,toe,old.A,B,C)
 def arm(self,s):
  l=super().arm(s)
  t=self.t
  if not .651<t<1.975:return l
  if s>0:
   # The hand arcs just below the chest, with more flexion at the
   # wrist than at the elbow. Keep a little open palm in the profile.
   def arc(t):return pulse(t,1.205,1.471,1.841)
   arm=-3.85*arc(t+.052)
   fore=-15.44*arc(t+.032)
   hand=-19.75*arc(t-.019)
  else:
   def arc(t):return pulse(t,1.093,1.389,1.697)
   arm=-1.11*arc(t)
   fore=-2.69*arc(t-.03)
   hand=-4.74*arc(t-.063)
  A=l.A@Rxyz(0.,0.,-s*arm)
  B=l.B@Rxyz(0.,0.,-s*fore)
  twist=-14.47*pulse(t,1.298,1.471,1.746) if s>0 else 0.
  if s<0:
   trace=pulse(t,.664,.959,1.142)
   B=Rxyz(0.,-6.11*trace)@B
   twist=-22.13*pulse(t,.706,.986,1.139)
   lead=Rxyz(0.,-8.63*trace)
  else:lead=Rxyz()
  C=lead@l.C@Rxyz(0.,0.,-s*hand)@Rxyz(0.,twist,0.)
  elbow=l.root+A@vec(0.,212.)
  wrist=elbow+B@vec(0.,198.)
  return Limb(s,l.root,elbow,wrist,wrist+C@vec(0.,65.),wrist+C@vec(0.,151.),A,B,C)
def install():
 if getattr(turning,'_vane_spin',False):return
 turning._vane_spin=True
 turning.Dance=Turn
