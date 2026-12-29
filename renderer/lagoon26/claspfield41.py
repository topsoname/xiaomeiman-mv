"""Citrine. Tangent-plane hinge on a dancing temple, in the original lens.
Lengths are measured in 60 reference cel units. Y points upwards here.
The same plate is used for the second long take through the viewfinder."""
import numpy as np
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from math import sin,cos,pi
from floret30 import rx,ry,rz,pulse,ramp
zero=7.
scale=60.
D=np.diag([1.,-1.,1.])
base=np.array([385.60565,240.4226,49.])
cam=np.array([500.,698.,3540.])
eye=D@(cam-base)/scale
focus=3540./scale
def screen(p):
 v=eye-p
 return cam[:2]-3540.*v[...,:2]*[1.,-1.]/v[...,2,None]
@dataclass(frozen=True)
class Dress:
 yaw:float=-21.
 pitch:float=-22.
 tw:float=-5.
 height:float=60.3
 peak:float=9.
 light:float=1.
 bias:float=1.
 spring:float=1.
 lock:float=1.
 spacing:float=0.
 enamel:float=0.
forms=[
 Dress(-5.,-7.,-4.5,59.7,6.,.74,.50,.57,0.),
 Dress(-22.,-18.,-6.,60.5,8.5,.87,.95,.85,.6),
 Dress(-27.,-21.,-11.,61.5,10.5,1.,1.,1.21,.76),
 Dress(-32.,-24.,-16.,62.,12.5,.85,1.,1.1,.92),
 Dress(-14.,-26.,-8.,61.2,8.,1.,.85,.93,.4),
 Dress(-25.,-12.,3.8,61.1,11.4,.77,.87,.78,1.),
 Dress(-32.,-17.,1.5,62.1,8.,1.11,.84,.89,1.3),
 Dress(-23.,-24.,-1.6,61.3,8.,.88,.77,1.,1.2),
 Dress(-20.,-18.,-15.,61.3,9.,1.,1.,.9,1.1),
 Dress(-15.,-17.,-11.,59.1,6.48,.87,.84,.81,1.,.7,1.),
 Dress(-20.,-14.,-5.2,59.8,8.14,.85,.97,.92,2.,1.1,1.),
 Dress(-22.,-17.,-6.,60.,7.42,.88,.81,1.,3.,1.4,1.),
 Dress(-18.,-17.,-9.3,60.,7.34,.93,.84,.89,4.,1.27,1.),
 Dress(-21.,-21.,-2.9,60.4,6.8,.96,.81,1.,5.,.97,1.),
 Dress(-19.,-18.,-1.5,60.2,9.5,.85,.91,.89,6.,1.2,1.),
 Dress(-24.,-13.,-8.1,60.37,6.1,.96,.76,.73,7.,1.24,1.),
 Dress(-15.,-22.,-10.,59.45,8.87,.79,.96,.89,8.,.93,1.),
 Dress(-19.,-20.,-.4,60.3,8.2,.98,.82,.95,9.,1.38,1.),
 Dress(-21.4,-18.1,-4.5,60.4,7.84,.88,.84,.98,1.,.94,2.),
 Dress(-16.5,-18.8,-5.9,60.1,8.21,.86,.76,.87,2.,1.,2.),
 Dress(-21.4,-18.1,-4.5,60.4,7.84,.88,.82,.98,3.,1.,2.),
 Dress(-22.5,-17.2,-6.,59.9,7.61,.96,.76,.95,4.,.91,2.),
 Dress(-18.,-15.,-8.,60.,8.37,.91,.88,.86,5.,1.22,2.),
 Dress(-19.45,-18.33,-9.,60.4,7.29,.93,.72,.82,6.,.96,2.),
 Dress(-14.,-19.,-1.8,59.6,8.9,.92,.72,.91,7.,1.01,2.),
 Dress(-18.,-17.,-7.,60.5,8.27,.94,.93,.86,0.,1.06,2.)]
@lru_cache(None)
def frames():return np.load(Path(__file__).resolve().parent/'blender/CitrineRoot41.npy')
def sample(t):
 raw=frames()
 f=min(len(raw)-1,max(0.,(t-raw[0,0])*240.))
 j=min(int(f),len(raw)-2)
 return (1.-(f-j))*raw[j]+(f-j)*raw[j+1]
def anchor(t):
 d=sample(t)
 return D@(d[1:4]-base)/scale,D@d[4:13].reshape(3,3)@D
def air(t):
 a,b,c,d,e,f=sample(t)[-6:]
 # Resistance at the hairline; do not borrow the free ends' full travel.
 return (.48*a+.38*b+.14*c-.12)*1.04
def mount(t,f):
 p,r=anchor(t)
 yaw=f.yaw+f.spring*(2.3*air(t-.055)-.91*air(t-.192))
 pitch=f.pitch+f.spring*(-1.84*air(t-.073)+.87*air(t-.23))
 roll=f.tw+f.spring*(1.85*air(t-.032)-.74*air(t-.138))
 return p,r@ry(yaw)@rx(pitch)@rz(roll)
def pose(t,f):
 p,r=mount(t,f)
 s=f.height/scale
 c=p+.087*s*r[:,2]
 mat=np.tile(np.eye(4),(6,1,1))
 for j in range(5):
  g=(.85,.98,.67,.5,.46)[j]*f.spring
  reach=(1.,1.025,1.,.987,1.)[j]
  a=t-(.037,.06,.019,.042,.011)[j]
  angle=(1.04,.87,.92,1.14,.83)[j]*f.peak+g*(5.226*air(a)-2.209*air(a-.113))
  twist=2.37*sin(j*2.-1.016)+g*2.78*(air(a)-air(a-.158))
  u=r@rz(-72.*j)@rx(angle)@ry(twist)
  mat[j,:3,3]=c+u[:,1]*(.542+.049*f.spacing)*reach*s
  mat[j,:3,:3]=u*np.array([.392-.012*f.spacing,(.464-.036*f.spacing)*reach,.078])*s
 mat[5,:3,3]=c+.089*s*r[:,2]
 mat[5,:3,:3]=r*np.array([.242,.242,.091])*s
 return mat
def lamp(t,f):
 # Softbox along the top of the east-facing window, and the glint
 # from the shutter rising from waist to eye level. One coherent key.
 x=-.33-.095*pulse(t,7.17,8.37,10.12)+.14*ramp(t,12.19,13.94)
 y=.575+.072*pulse(t,8.95,10.8,12.74)-.147*ramp(t,12.24,13.7)
 light=np.array([x,y,1.337])
 return light/np.linalg.norm(light)
def silhouette(mat):
 # Perspective conic in cel space. Dual quadric via the 3x4 pinhole map.
 # relative to optical centre, X=+f*(px-eyeX)/(eyeZ-pz)
 T=np.diag([3540.,-3540.,-1.])
 B=T@mat[:,:3,:3]
 z=(mat[:,:3,3]-eye)@T.T
 C=B@B.transpose(0,2,1)-z[:,:,None]*z[:,None,:]
 centre=C[:,:2,2]/C[:,2,None,2]
 Q=centre[:,:,None]*centre[:,None,:]-C[:,:2,:2]/C[:,2,None,None,2]
 s=np.sqrt(np.linalg.det(Q))
 axes=(Q+s[:,None,None]*np.eye(2))/np.sqrt(Q[:,0,0]+Q[:,1,1]+2*s)[:,None,None]
 return cam[:2]+centre,axes
h=np.arange(52)*np.pi/26.
def shade(mat,L,p,n):
 # Tangents to each petal along L meet a spherical patch beneath it.
 # Keep all cast shadows behind the petals in the drawing.
 D=4.18
 o=p-D*n
 A=mat[:5,:3,:3]
 z=np.linalg.solve(A,np.broadcast_to(L,(5,3))[:,:,None])[:,:,0]
 z/=np.linalg.norm(z,axis=1)[:,None]
 ex=np.cross(z,[1.,0.,0.])
 ex/=np.linalg.norm(ex,axis=1)[:,None]
 ey=np.cross(z,ex)
 b=mat[:5,None,:3,3]+(np.cos(h)[None,:,None]*ex[:,None]+np.sin(h)[None,:,None]*ey[:,None])@A.transpose(0,2,1)
 v=b-o
 dot=v@L
 arm=dot-np.sqrt(np.maximum(0.,D*D+dot*dot-np.sum(v*v,axis=2)))
 return screen(b-arm[:,:,None]*L)
def model(t,f):
 m=pose(t,f)
 l=lamp(t,f)
 p,r=mount(t,f)
 return m,l,shade(m,l,p,r[:,2])
