"""A tiny sunrise mirrored on the curved surface in front of the iris.
The pupil and the mirror have different centers of rotation.
"""
from night import *
from math import asin
from coastline import ferry

class Bay:
 def __init__(self,t,d,r=463.,mode=1):
  self.t=t
  self.d=d
  self.r=r
  self.s=2./r
  self.mode=mode
  # Unit depth to the iris pole. The mirror center is a fraction of
  # the way along that axis. Work in coordinates local to the pupil.
  self.track=.264
  self.x=(self.track-1.)*d.x
  self.y=(self.track-1.)*d.y
  self.dip=2.*asin(88./r)
  self.C=cos(self.dip)
  self.S=sin(self.dip)
 def normal(self,x,y):
  # Linear diagram coordinates measure angles along a celestial sphere.
  a=x*self.s
  e=y*self.s
  ce=cos(e)
  if self.mode==2:
   lat=e+self.dip
   rx=sin(a)*cos(lat)
   ry=sin(lat)
   rz=cos(lat)*cos(a)
  else:
   rx=sin(a)*ce
   ry=cos(a)*ce*self.S+sin(e)*self.C
   rz=cos(a)*ce*self.C-sin(e)*self.S
  f=1./sqrt(max(1.e-12,2.+2.*rz))
  return rx*f,ry*f,(1.+rz)*f
 def point(self,x,y):
  a,b,_=self.normal(x,y)
  return self.x+self.r*a,self.y+self.r*b
 def azimuth(self,x,y):
  x0,y0=self.point(x-.2,y)
  x1,y1=self.point(x+.2,y)
  return degrees(atan2(y1-y0,x1-x0))
 def sun(self):
  # Its rim clears the horizon on the opening of the eye.
  return 57.,75.-111.*S(self.t,155.048,155.374),60.5
 def ship(self):
  q=self.t-154.31
  return -116.+35.*q,58.+2.8*sin(4.3*q+.2)
 def contour(self,y,l=-282.,r=282.,steps=100):
  return [self.point(l+(r-l)*i/steps,y)for i in range(steps+1)]
 def disc(self,x,y,r):
  # Directions at a fixed angular distance about the center of the sun.
  a=x*self.s
  e=y*self.s
  rr=r*self.s
  points=[]
  for j in range(111):
   t=tau*j/110.
   lat=asin(sin(e)*cos(rr)+cos(e)*sin(rr)*cos(t))
   az=a+atan2(sin(t)*sin(rr)*cos(e),cos(rr)-sin(e)*sin(lat))
   points.append(self.point(az/self.s,lat/self.s))
  return points
 def shipmark(self,v):
  class City:
   ferry=(0.,0.)
   u=self.t-154.18
  x,y=self.ship()
  angle=self.azimuth(x,y)
  with v.at(*self.point(x,y),.367,angle):
   ferry(v,City)
 def light(self,v):
  v.poly(self.disc(*self.sun()),P,close=True)
 def water(self,v):
  top=self.contour(0.)
  v.poly([*top,(283,251),(-283,251)],U,close=True)
  v.poly(top,L,2.3,.9)
  self.stripes(v)
  self.shipmark(v)
 def stripes(self,v):
  t=self.t-154.11
  for j in range(27):
   amp=.54+.46*sin(2.69*t+3.749*j)
   a=j/27.
   xx=187.*sin((j+.187)*2.39996+.127*t)+8.*sin(3.36*t+.237*j)
   yy=7.+134.*a
   size=6.+amp*(14.+17.*a)
   v.poly(self.contour(yy,xx-size,xx+size,9),L,2.1+1.64*a,.59+.235*amp)
  u=S(self.t,155.077,155.354)
  for i in range(10):
   x=57.+(13.+2.24*i)*cos(i*3.916+t*1.14)
   y=5.5+10.2*i+1.4*cos(i*1.87+t*2.561)
   w=19.-.73*i+8.1*sin(5.65*t+.93*i)
   v.poly(self.contour(y,x-w,x+w,12),P if i%3==1 else C,2.67+1.2*i/10.,u)
 def shine(self,v):
  t=self.t
  u=S(t,155.148,155.31)
  a=event(t,155.353,.447)
  v.star(*self.point(119.,-149.),u*(32.+10.*a),C,1.,7.+31.*(1.-u),1.18)
  v.dot(*self.point(155.,-81.),12.*u,C)
  x,y=self.point(-105.,-173.)
  v.dot(x,y+(1.-u)*61.,51.*u,C)
  v.dot(x+69*u,y-48.*u,16.2*u,C)
  for i in range(2):
   b=event(t,155.435+i*.273,.544)
   v.star(*self.point(48.+36.*i,73.-29.*i),13.*b,C,1.,-5.+11*b)
 def face(self,v,t,d):
  with v.at(d.x,d.y):
   v.dot(0.,0.,207.5,N)
   with v.at():
    v.disc(0.,0.,205.)
    v.all(D)
    v.dot(-6,122,177,U)
    v.dot(0,-16,d.pupil,N)
    self.light(v)
    self.water(v)
    self.shine(v)
   v.dot(0.,0.,207.5,N,1.,11.)
