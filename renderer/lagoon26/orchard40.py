"""A single comb seen twice above the water. Offsets in the unwarped
hair cels. Key directions measured in their local coordinates. Blender
is used to bake the rigid parts, while the existing lock supplies the tilt."""
from camellia40 import Form,rx,ry,rz,lenses,ramp,pulse,hermite
from dataclasses import dataclass,replace
from math import sin,cos,radians
import numpy as np
@dataclass(frozen=True)
class Setting(Form):
 role:str='swim'
 @property
 def night(self):return self.role=='swim'
 @property
 def zero(self):return 145.0 if self.night else 169.25
 @property
 def count(self):return 193 if self.night else 172
 @property
 def xy(self):
  return (606.04,161.7) if self.night else (556.83,189.03)
 @property
 def block(self):
  return (541.,93.,673.,218.)if self.night else (507.,138.,612.,241.)
def preset(role,i=0):
 v=[(-19.5,-28.31,-12.64,8.44,.831,1.08,1.25),
    (-21.,-22.5,-13.8,8.4,.83,.98,1.),
    (-15.9,-28.9,-6.7,8.7,.98,1.14,.96),
    (-23.4,-29.3,-10.4,9.14,.956,1.03,1.1),
    (-13.1,-23.8,-12.6,9.72,.856,1.11,1.2),
    (-18.3,-26.2,-8.9,7.97,.91,1.113,1.08),
    (-20.8,-25.5,-11.12,8.31,.913,1.16,1.13)]
 y,p,s,d,a,b,c=v[i]
 return Setting(y,p,s,(42.98 if role=='swim' else 33.12),d,a,b,c,role)
def gust(u,q):
 if q.night:
  return (.82*pulse(u,.024,.854,1.438)-
       .29*pulse(u,1.116,1.567,1.915)+.614*pulse(u,1.632,2.13,2.478)+
       .897*pulse(u,2.371,2.708,3.102))
 return (.619*pulse(u,-.21,.391,.931)+.325*pulse(u,.719,1.042,1.338)
    -.481*pulse(u,1.112,1.389,1.716)+.883*pulse(u,1.394,1.864,2.491))
def angle(u,q):
 reach=pulse(u,1.116,2.372,2.924)if q.night else pulse(u,.217,1.158,1.917)
 return (q.yaw+q.arc*(2.07*gust(u-.064,q)-1.767*reach),
    q.pitch+q.arc*(-1.204*gust(u-.038,q)-1.541*reach),
    q.spin+q.arc*(1.717*gust(u-.046,q)-1.42*reach))
def root(u,q):
 yaw,pitch,turn=angle(u,q)
 mat=ry(yaw)@rx(pitch)@rz(turn)
 return mat,mat[:,2]*.107
def axis(u,q):
 frame,c=root(u,q)
 for j in range(5):
  s=u-(.064,.083,.032,.045,.018)[j]
  gain=(.62,1.04,.88,.31,.28)[j]
  rest=(1.06,.8,.92,1.14,.833)[j]
  # Pliable cup with the leading pair lying on the hair.
  bend=rest*q.fold+gain*(6.54*gust(s,q)-2.15*gust(s-.115,q))
  torsion=(2.85*sin(1.95*j-1.011)+2.542*gain*(gust(s,q)-gust(s-.155,q)))
  arm=frame@rz(-72.*j)@rx(bend)@ry(torsion)
  rad=(.991,1.022,1.,.986,1.003)[j]
  yield c+arm[:,1]*.542*rad,arm,np.asarray([.392,.464*rad,.078])
 yield c+frame[:,2]*.087,frame,np.asarray([.242,.242,.091])
def transform(u,q):
 arr=np.tile(np.eye(4),(6,1,1))
 for j,(p,r,s) in enumerate(axis(u,q)):
  arr[j,:3,:3]=r*s[None,:];arr[j,:3,3]=p
 return arr

def gleam(u,q):
 if q.night:
  return (.209*pulse(u,.196,.792,1.375)+.93*pulse(u,2.131,2.419,2.822))
 return .664*pulse(u,.644,1.187,1.643)
def lamp(u,q):
 # The hand/star offset from the comb, rotated out of the camera roll.
 # The star passes above the head after its brief contact with the finger.
 if q.night:
  theta=hermite(u,((.0,-12.,48.),(.216,-5.5,41.),(.417,2.8,42.),
    (.898,12.4,0.),(1.392,7.2,0.),(2.216,12.8,.5),(2.411,12.46,6.),
    (2.564,23.4,82.),(2.815,50.81,144.),(2.946,73.7,135.),(3.15,86.,0.)))
 else:
  theta=hermite(u,((0.,30.4,-15.),(.5,20.5,-12.),(1.3,15.,0.),
    (1.6,16.1,0.),(2.4,13.5,-2.),(2.85,13.,0.)))
 a=radians(theta)
 k=(.482 if q.night else .342)+.357*gleam(u,q)
 v=np.asarray((-.118-k*cos(a),.279+k*sin(a),1.19))
 return v/np.linalg.norm(v)
def shadow(mat,L,u,q):
 # A directional shadow on an osculating head ellipsoid. The projected
 # edge is computed by tangencies on each petal, even at the foreshortened tip.
 p,n=root(u,q);n=p[:,2]
 D=3.914
 o=-D*n
 poly=[]
 h=np.linspace(.0,np.pi*2,36,endpoint=False)
 for j in range(5):
  A=mat[j,:3,:3]
  z=np.linalg.solve(A,L);z/=np.linalg.norm(z)
  ex=np.cross(z,[1.,0.,0.]);ex/=np.linalg.norm(ex)
  ey=np.cross(z,ex)
  b=mat[j,:3,3]+(np.cos(h)[:,None]*ex+np.sin(h)[:,None]*ey)@A.T
  v=b-o
  dot=v@L
  arm=dot-np.sqrt(np.maximum(0.,D*D+dot*dot-np.sum(v*v,axis=1)))
  poly.append((b-arm[:,None]*L)[:,:2]*np.array((1.,-1.)))
 return np.stack(poly)
