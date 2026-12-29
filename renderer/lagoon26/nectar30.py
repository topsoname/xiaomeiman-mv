"""The light breaks free as the five shamrock-like foils open,
bank on the upward current, then tip towards the waiting hand."""
from floret30 import *
from dataclasses import dataclass
@dataclass(frozen=True)
class Bend:
 bank:float
 nod:float
 give:float
 delay:float=.043
def weight(u):return 1.-ramp(u,1.422,1.626)
def angles(u,c):
 # One rotation through the wind. A second impulse would fight
 # the new direction of travel where the girl enters.
 a=hermite(u,((0.,-.812,1.),(.376,.116,.0),(.979,.957,.0),(1.624,.0,.0)))
 b=hermite(u,((.0,.98,.0),(.441,-.111,.0),(.947,-.378,.0),(1.392,.218,.0),(1.65,.0,.0)))
 return a*c.bank,b*c.nod
def channels(u,h,k,c):
 a,b=angles(u,c)
 w=weight(u)
 basis=rx(b*w)@ry(a*w)@rz(-h)
 for j in range(5):
  dt=c.delay*(.57+.41*cos(j*1.257-.24))
  q=u-dt
  unfolded=ramp(q,-.11,.193)
  fold=-33.*(1.-unfolded)+c.give*pulse(q,.067,.372,.745)
  fold+=c.give*.617*sin(6.25*q+.818*j)*ramp(q,.36,.741)
  twist=5.94*pulse(q,.377,.824,1.457)*cos(1.13*j)
  axis=basis@rz(-j*72.)@rx(w*fold)@ry(w*twist)
  yield axis[:,1]*.48,axis,np.array([.3475,.53,.112])
 yield basis[:,2]*(.116*w),basis,np.array([.224,.224,.116])
def matrices(u,h,k,c):
 m=np.tile(np.eye(4),(6,1,1))
 for j,(pos,axis,scale)in enumerate(channels(u,h,k,c)):
  m[j,:3,:3]=axis*scale[None,:]
  m[j,:3,3]=pos
 return m
def glow(u):
 # Sun beneath, then the moon behind the hand.
 w=ramp(u,.02,1.556)
 l=np.array([.37+.61*w,-.842+.291*w,.719])
 return l/np.linalg.norm(l)
