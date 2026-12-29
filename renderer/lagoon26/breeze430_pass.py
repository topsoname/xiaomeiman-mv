"""Sea breeze on the hand of the whale rider.

Install after release224_pass. Keep the touch itself exactly where the
flower is attached. Ease out the wrist after the petals have cleared it.
All poses use the actor's local coordinates and the existing 3D fingers.
"""
import numpy as np
from paper import S

# Fold of shoulder and elbow, hand roll, four phalangeal chains from
# index to little finger, palm bearing, three thumb hinge pairs.
OPEN=(-57.,71.3,54.7,
      -9.,6.,16.,25.,   -3.5,20.5,36.,46.,
       1.,17.3,35.5,45., 4.,15.,35.,49.,
       68.6,-10.4, -37.,33.,-22.8,25.,-9.,6.)

def ease(f,a,b):
 u=min(1.,max(0.,(f-a)/(b-a)))
 return u*u*u*(10.+u*(-15.+6.*u))

def dip(f,a,b,c):
 return ease(f,a,b)*(1.-ease(f,b,c))

def relax(f,o):
 # Release the middle two fingers as a pair. The little finger opens
 # last. Keep the thumb pad on the near side as the palm rolls away.
 q=list(o)
 a=dip(f,10505.,10530.,10550.)
 settle=ease(f,10529.,10562.)
 q[19]-=.49*a
 q[21]-=1.1*a
 q[22]-=.53*1.1*a
 q[24]-=a
 q[25]-=.37*a
 for j,r in enumerate((.61,1.,1.,1.26)):
  k=settle+.47*dip(f,10504.+.9*j,10531.+1.7*j,10549.+1.1*j)
  for i,d in enumerate((5.1,8.1,10.2)):
   q[4+4*j+i]+=k*r*d
 return tuple(q)

def install():
 import release224_pass as rig
 if getattr(rig,'_breeze430',False):return
 if not getattr(rig.i.draw,'_release224',False):
  raise RuntimeError('breeze430 requires release224_pass')
 oldarm=rig.Arm
 oldgrip=rig.grip
 oldbone=rig.bone
 class Drift(oldarm):
  def __init__(self,t,p,o):
   super().__init__(t,p,o)
   f=t*60.
   self.a+=.54*ease(f,10507.,10543.)
   self.b+=4.49*ease(f,10514.,10553.)
   ag=.98*S(t,rig.START,175.632)+.02*S(t,175.4,176.25)
   eg=.97*S(t,175.093,175.781)+.03*S(t,175.45,176.25)
   self.elbow=rig.i.A+(rig.i.E-rig.i.A)*rig.turn(self.a)*np.sqrt(1.-.079*ag)
   self.wrist=self.elbow+(rig.i.W-rig.i.E)*rig.turn(self.b)*np.sqrt(1.+(.325-.058)*eg)
   self.c+=-2.91*dip(f,10506.,10526.,10547.)-5.18*ease(f,10534.,10565.)
   self.c-=1.83*dip(f,10530.,10547.,10568.)
 def grip(t,p,o):
  h=oldgrip(t,p,relax(t*60.,o))
  p.thumb=complex(*h.thumb[0][1][-2:])
  return h
 def bone(p):
  a,b=oldbone(p)
  axis=rig.turn(p.c+38.+.13*(p.b-p.c))
  forearm=rig.unit(p.elbow-p.wrist)
  w=p.k*p.roll**.63
  for j,r in enumerate((a,b)):
   # Keep the same tangent on both sides of the wrist. The point along
   # the radius is firmer than the arc dipping under the thumb muscle.
   root=r[0]-p.wrist
   r[0]=p.wrist+root*rig.turn(.37*w*(p.b-p.c))
   u=rig.unit(axis)if not j else rig.unit(axis*(.826-.17*p.k)+(.174+.17*p.k)*rig.unit(r[0]-p.thumb))
   r[1]=rig.lerp(r[1],r[0]+u*((25.5 if j else 18.)-.27*13.),w)
   r[2]+=w*forearm*(5.-4.*.27)
   r[2]+=w*forearm*(3.5 if j else -1.5)
  return a,b
 rig.RELEASE=OPEN
 rig.Arm=Drift
 rig.grip=grip
 rig.bone=bone
 rig._breeze430=True
