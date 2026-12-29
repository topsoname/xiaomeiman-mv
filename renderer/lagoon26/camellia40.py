"""Temple hardware. The comb beneath the near curl is the frame of reference.
Five petals are brought up by the passing gust, with independent rest angles."""
from floret30 import rx,ry,rz,pulse,lenses,ramp,hermite
from dataclasses import dataclass
from math import sin,cos,radians
import numpy as np
zero=173.39
@dataclass(frozen=True)
class Form:
 yaw:float
 pitch:float
 spin:float
 size:float
 fold:float
 ink:float
 light:float
 arc:float=1.
forms=[
 Form( -3.,-17.,-7.,38.72, 5.7,.8, .71),
 Form(-21.,-27.,-5.,39.46, 9.5,.94,.97),
 Form( 17.,-26.,-9.,39.04,10.,.9, .88),
 Form(-28.,-32.,-12.,40.57,12.,1.,1.),
 Form( -8.,-33., 5.,39.74,8.,.67,.8),
 Form(-11.,-24.,-10.,39.84,11.,.72,.85),
 Form(-14.,-29.,-21.,40.67,7.6,.76,.89),
 Form( 15.,-21.,-13.,39.54,13.6,.96,.864),
 Form(-19.5,-28.31,-12.64,40.35,8.44,.831,1.08,1.25),
 Form(-18.1,-26.74,-8.1,40.65,7.54,.851,1.06,1.15)]
def breeze(u):
 # A slower lift catches the petals following the bow. The fabric on
 # the shoulder is already stirring when she reaches the free blossom.
 return (.684*pulse(u,-.114,.439,.89)+pulse(u,.874,1.351,1.705)-
   .36*pulse(u,1.39,1.711,2.068)+.513*pulse(u,1.793,2.269,2.831))
def angle(u,q):
 return (q.yaw+q.arc*(3.236*breeze(u-.027)-1.073*pulse(u,1.548,2.156,2.386)),
   q.pitch+q.arc*(-.969*breeze(u-.063)+1.886*pulse(u,.661,.979,1.268)),
   q.spin+q.arc*(1.226*breeze(u-.048)-1.109*pulse(u,1.44,1.864,2.148)))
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
  bend=rest*q.fold+gain*(6.54*breeze(s)-2.15*breeze(s-.115))
  torsion=(2.85*sin(1.95*j-1.011)+2.542*gain*(breeze(s)-breeze(s-.155)))
  arm=frame@rz(-72.*j)@rx(bend)@ry(torsion)
  rad=(.991,1.022,1.,.986,1.003)[j]
  yield c+arm[:,1]*.542*rad,arm,np.asarray([.392,.464*rad,.078])
 yield c+frame[:,2]*.087,frame,np.asarray([.242,.242,.091])
def transform(u,q):
 arr=np.tile(np.eye(4),(6,1,1))
 for j,(p,r,s) in enumerate(axis(u,q)):
  arr[j,:3,:3]=r*s[None,:];arr[j,:3,3]=p
 return arr
def lamp(u,q):
 v=np.array((-.182-.186*pulse(u,.464,1.20,1.765),.412+.176*pulse(u,1.079,1.88,2.58),1.387))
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
