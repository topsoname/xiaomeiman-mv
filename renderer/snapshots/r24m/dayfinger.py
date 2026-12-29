"""Index finger, first raised clear of the front plate, then settled on
the shutter. Coordinates before the common rigid camera transform."""
import daylight as d
from stagebody import *
from acting_curves import Curve as K
from indicate import xy,turn,stamp
from cmath import phase
from dataclasses import dataclass

# Anchor the last phalanx to the cap when the entire assembly is lifted.
PAD=9.67
CAP=649.18
REST=(local(443.,744.,390.),local(476.,705.,419.),local(515.,708.,447.),local(538.,722.,439.))
DIST=np.linalg.norm(np.diff(REST,axis=0),axis=1)
TIP_X=K(.0,538.,.196,524.5,.331,504.,.426,503.,.636,518.958,.884,537.796,1.,538.24)
TIP_Y=K(.0,722.,.188,690.,.356,649.,.584,627.53,.752,631.18,.944,CAP-PAD-.125,1.,CAP-PAD)
TIP_Z=K(.0,439.,.233,453.,.449,451.,.734,423.,.923,409.,1.,409.)
BASE_X=K(.0,443.,.262,433.88,.427,433.56,.702,443.71,1.,448.)
BASE_Y=K(.0,744.,.332,710.6,.572,701.,.812,709.,1.,711.)
BASE_Z=K(.0,395.,.498,405.,1.,386.)
A=K(.0,29.2,.228,10.37,.347,6.99,.607,6.56,.841,13.23,1.,11.04)
B=K(.0,-17.,.184,3.82,.367,7.29,.66,-1.03,1.,.0)
@dataclass
class Roll:
 palm:np.ndarray
 knuckle:np.ndarray
 joint:np.ndarray
 end:np.ndarray
 slip:float
 def points(self):return np.array((self.palm,self.knuckle,self.joint,self.end))
 def screen(self,stage):
  return [complex(*p)for p in project(stage.box(self.points()))]
def rotate(u,twist=1.,drop=.0):
 base=local(BASE_X(u),BASE_Y(u),BASE_Z(u))
 dest=local(TIP_X(u),TIP_Y(u)+drop,TIP_Z(u))
 a,b=radians(A(u)+.582*drop),radians(B(u))
 tip=vec(cos(a)*cos(b),sin(a)*cos(b),sin(b))
 joint=dest-DIST[2]*tip
 # Fold away from the other fingers, not into the lens, throughout.
 pole=vec(-.17-.69*u,-1.,-.03+.267*twist*u+.872*S(u,.317,.0))
 up,dn,mid,cp,error=bend(*REST[:3],base,joint,pole)
 return Roll(base,mid,cp,dest,error)
