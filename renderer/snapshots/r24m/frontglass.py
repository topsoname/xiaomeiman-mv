"""A virtual image of the moving dancer, reflected at the camera's front element.

The cel coordinates increase downwards. Positive depth is toward the
lens. We observe the convex patch from far away, along its normal.
"""
from paper import *
from stagebody import AX,AY,FOCAL
def mirror(rho,z,radius,distance):
 # r is the radial coordinate of the source. At the corresponding
 # specular point the incident ray is turned through twice the normal
 # angle. Solve for the sine of that angle on the front of the sphere.
 l=np.asarray(rho)/radius
 w=1.+(distance-z)/radius
 s=np.minimum(l/(2.*w-1.),.672)
 for j in range(4):
  co=np.sqrt(1.-s*s)
  twice=1.-2.*s*s
  a=s*(2.*w*co-1.)-l*twice
  b=2.*w*twice/co-1.+4.*s*l
  s-=a/b
 return s*radius
def surface(X,Y,Z,r,d):
 rho=np.sqrt(X*X+Y*Y)
 mr=mirror(rho,Z,r,d)
 zoom=(1.+2.*d/r)
 return (mr*zoom)/np.maximum(rho,1.e-9)
class Specular:
 def __init__(self,figure,amount,radius,distance):
  self.shape=figure
  self.amount=amount
  self.radius=radius
  self.distance=distance
  self.portrait=figure.portrait
 def finish(self):
  v,i=self.shape.finish()
  if not self.amount:return v,i
  X,Y,Z=v[:,0]-AX,v[:,1]-AY,v[:,2]
  f=surface(X,Y,Z,self.radius,self.distance)*(1.-Z/FOCAL)
  # Keep Z for visibility, joints, cloth, the two banks of hair and ink seams.
  w=1.+self.amount*(f-1.)
  v[:,0]=AX+X*w
  v[:,1]=AY+Y*w
  return v,i
def sight(t,amount=1.,radius=852.,distance=1610.):
 from bob import ready,Dance,studio
 q=Dance(t)
 model=Specular(ready(q),amount,radius,distance)
 return q,studio().image(model,4.18)
