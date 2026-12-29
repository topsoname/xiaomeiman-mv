"""A watertight receiver and the two articulated flippers from the live scene.
Local units are those of the animation. Pixel y points down; camera is at z -D.
Keep the visible contour exactly on both Bézier arcs, and add a rounded ridge
only between them. Shapes unproject prior to solving the lighting.
"""
import numpy as np,math
from math import sin,cos,pi
def bern(controls,t):
 u=1-t
 return np.stack((u*u*u,3*u*u*t,3*u*t*t,t*t*t),-1)@np.asarray(controls)
def points(m,q):
 x,r,y,z=[np.interp(q,m.stations,arr) for arr in (m.x,m.rad,m.y,m.z)]
 return x,r,y,z
def torso(m,stations,angles,visible=False):
 g=np.atleast_1d(stations).reshape(1,-1)
 a=np.atleast_1d(angles).reshape(-1,1)
 if visible:
  t=np.interp(g,m.stations,m.top)
  a=t+(np.interp(g,m.stations,m.bottom)-t)*a
 x,r,y,z=points(m,g)
 return np.stack([(x+a*0.),y+r*np.sin(a),z-m.k*r*np.cos(a)],axis=-1)@m.rot.T
def finbase(m,i,q):
 x,r,y,z=points(m,-121.)
 base=np.array([x,y+.347*r,z+.778*r*i])
 a=.62+.38*np.sin(m.clock*2.13-.5-.27*np.clip(q[...,1]/270,0,1))+i*.09
 if i<0:a-=m.scull
 sa,ca=np.sin(a),np.cos(a)
 X,Y,Z=q[...,0],q[...,1],q[...,2]
 delta=np.stack((X,.13*X+1.1*sa*Y+ca*Z,i*(.02*X+ca*Y-sa*Z)),axis=-1)
 return (base+delta)@m.rot.T
def fins(m,i,U,V):
 t=np.atleast_1d(U)[...,None]
 v=np.atleast_1d(V)[:,None,None]
 lower=bern([(-21,11,0),(-43,121,63),(260,305,-7),(314,260,-42)],t[:,0])
 upper=bern([(4,-19,-8),(117,-6,-19),(248,217,-11),(314,260,-42)],t[:,0])
 side=bern([(4,-19,-8),(-8,-17,-6),(-18,-11,-8),(-21,11,0)],v[:,0,0])
 setback=(side[:,None]-((1.-v)*upper[0]+v*lower[0]))*(1.-t[None])**3
 q=upper[None]*(1-v)+v*lower[None]+setback
 q[...,2]+=((v*(1.-v))*37.*(1.-t[None]**3))[...,0]
 return finbase(m,i,q)
def coordinates(m,xyz):
 return m.xy+xyz[...,:2]*(m.scale*m.dist/(m.dist+xyz[...,2:3]))
def live(m):
 # Enough hull outside the painted field for all cast shadows.
 return torso(m,m.stations[::2],np.linspace(-pi,pi,49))
def stage(frame):
 from voyage import swim_pose
 import soundings
 tm=frame/60.
 ch=soundings.Channel(tm)
 m=swim_pose(None,ch.b)
 a=np.linspace(.0,1.,49)
 b=np.linspace(.0,1.,21)
 hull=live(m)
 fins_f=fins(m,1,a,b)
 fins_n=fins(m,-1,a,b)
 camera=[m.xy[0],m.xy[1],m.dist*m.scale,m.dist]
 moon=[ch.mx,ch.my,ch.mr,ch.horizon]
 assert m.start<48
 front=torso(m,np.linspace(-285.,314.,145),np.linspace(.21,1.,64),True)
 return dict(hull=hull,far=fins_f,near=fins_n,front=front,camera=camera,moon=moon)
