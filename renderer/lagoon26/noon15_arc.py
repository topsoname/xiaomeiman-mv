"""Near hand of the returning turn, directly after vane_scene.

The pale fingertips sweep across the navy skirt, clear of the pale shirt.
Use only the existing shoulder, elbow and wrist rotations. All four links
keep their lengths. No change to the figure's footing, orbit or exposure.
"""
def install():
 import turning
 if getattr(turning,'_noon15_arc',False):return
 from vane_turn import pulse
 from pivot import Rxyz,vec,Limb
 class Turn(turning.Dance):
  def arm(self,s):
   limb=super().arm(s)
   t=self.t
   if s<0 or not 1.165<t<1.773:return limb
   # Start the arc from the upper arm. Open the palm a few frames later
   # so that the wrist is still trailing when the shoulder faces us.
   def arc(u):return pulse(u,1.22,1.45,1.71)
   A=limb.A@Rxyz(0.,0.,2.45*arc(t+.055))
   B=limb.B@Rxyz(0.,0.,8.*arc(t+.018))
   C=limb.C@Rxyz(0.,0.,3.65*arc(t-.034))@Rxyz(0.,-9.4*arc(t-.063),0.)
   elbow=limb.root+A@vec(0.,212.)
   wrist=elbow+B@vec(0.,198.)
   return Limb(s,limb.root,elbow,wrist,wrist+C@vec(0.,65.),wrist+C@vec(0.,151.),A,B,C)
 turning.Dance=Turn
 turning._noon15_arc=True
