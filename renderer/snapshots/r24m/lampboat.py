"""A single ferry, folded over a moving ribbon of water."""
from paper import *
from indicate import turn,xy,keys
from math import copysign
def arch(z,n):
 return copysign(abs(z)**n,z)
@lru_cache(30)
def ring(x,y,w,d,profile=.68,hog=0.):
 # Finer entry toward the stem. Rounded flat transom under the funnel.
 res=[]
 for j in range(84):
  u=tau*j/84.
  k=arch(cos(u),profile)
  g=arch(sin(u),profile)
  res.append((x+w*k,y+hog*(max(0,k)**4+.34*max(0,-k)**4),d*g*(1.-.63*max(0,k)**2)))
 return tuple(res)
def waveflag(t):
 # Conserve the length of both edges. Wind propagates from the mast.
 x,y,z=24.,0.,0.
 row=[(x,y,z)]
 for j in range(16):
  u=(j+.5)/16.
  a=u*6.414-t*13.62
  b=radians((3.6+14.*u)*sin(a+.17)+7.9*sin(2.3*u-7.61*t)*u+5.2*u)
  d=radians((9.4+12.*u)*cos(a*.89+1.32))
  x-=2.91*cos(b)*cos(d)
  y+=2.91*sin(b)
  z+=2.91*cos(b)*sin(d)
  row.append((x,y,z))
 return row
class Board:
 def __init__(self,t,yaw,tilt):
  self.t=t
  self.roll=tilt
  self.yaw=yaw
  a=radians(yaw)
  b=radians(tilt)
  c,u=cos(a),sin(a)
  d,w=cos(b),sin(b)
  self.A=((c,0.,-u),(w*u,d,w*c),(d*u,-w,d*c))
  self.D=1727.
 def pt(self,x,y,z):
  ((c,_,s),(wu,d,wc),(du,w,dc))=self.A
  g=self.D/(self.D-du*x-w*y-dc*z)
  return (c*x+s*z)*g,(wu*x+d*y+wc*z)*g
 def plane(self,z):
  x,y,r=self.A
  return sk.Matrix.MakeAll(x[0],x[1],x[2]*z,
      y[0],y[1],y[2]*z,-r[0]/self.D,-r[1]/self.D,1.-r[2]*z/self.D)
 def skin(self,v,pts,c,stroke=0.):
  p=polygon([self.pt(*a)for a in pts])
  p.close()
  v.path(p,c)
  if stroke:v.path(p,N,stroke)
 def stripe(self,v,a,b,color):
  # Front envelope of adjacent waterlines, portside is positive Z.
  def arc(layer):
   rim=[self.pt(*p) for p in layer]
   i=min(range(len(rim)),key=lambda j:rim[j][0])
   k=max(range(len(rim)),key=lambda j:rim[j][0])
   if k>=i:i+=len(rim)
   return [rim[n%len(rim)] for n in range(k,i+1)]
  a,b=arc(a),arc(b)
  v.poly([*a,*b[::-1]],color,close=True)
  return a,b
 def box(self,v,x0,x1,y0,y1,d):
  # Screen-facing wall, the narrow far end, and the visible roof.
  sx=x1 if self.yaw>0 else x0
  if not x0<=self.D*self.A[2][0]<=x1:
   self.skin(v,[(sx,y0,-d),(sx,y0,d),(sx,y1,d),(sx,y1,-d)],L,2.27)
  self.skin(v,[(x0,y0,-d),(x1,y0,-d),(x1,y0,d),(x0,y0,d)],C,2.37)
  self.skin(v,[(x0,y0,d),(x1,y0,d),(x1,y1,d),(x0,y1,d)],C,2.46)
 def cabin(self,v):
  self.box(v,-69.,58.,-56.,-31.,18.)
  self.stack(v)
  self.box(v,-31.,44.,-78.,-56.,14.)
  for row,n,x,y,z in ((0,8,-58.5,-44.,18.),(1,4,-16.2,-66.,14.)):
   with v.at():
    v.c.concat(self.plane(z))
    for j in range(n):
     u=S(self.t,192.543+.061*(n-j)-.026*row,192.682+.061*(n-j)-.026*row)
     x0=x+(15.1 if not row else 15.5)*j
     v.sq(x0,y,10.6,11.6,N,2.4)
     if u>.002:
      v.sq(x0,y,8.3,8.95,mix(N,P,u),1.59)
    x0,x1=(-71.4,61.) if not row else (-35.4,49.)
    v.sq((x0+x1)*.5,y-11.6,x1-x0,3.8,N,1.7)
 def stack(self,v):
  a=ring(-48.,-94.5,10.,8.,1.)
  b=ring(-48.,-55.,10.,8.,1.)
  rim,base=self.stripe(v,a,b,R)
  v.poly([*rim,*base[::-1]],N,2.46,close=True)
  self.stripe(v,a,ring(-48.,-88.,10.,8.,1.),N)
  self.skin(v,a,N,2.)
 def pennant(self,v):
  lamp=S(self.t,192.449,192.716)
  if lamp>0.:v.line(*self.pt(24.,-84.,0.),*self.pt(24.,-121.,0.),C,5.85,lamp)
  v.line(*self.pt(24.,-79.,0.),*self.pt(24.,-122.,0.),N,3.05)
  row=waveflag(self.t)
  u=[(x,y-120.,z)for x,y,z in row]
  tip=row[13]
  p=(tip[0],tip[1]-112.,tip[2])
  l=[(x,y-104.,z)for x,y,z in row[::-1]]
  self.skin(v,u+[p]+l,R)
  v.dot(*self.pt(24.,-123.,0.),2.37+1.14*lamp,mix(N,P,lamp))
 def draw(self,v):
  top=ring(1.,-32.,97.,23.,.77,-4.)
  hot=ring(.75,-23.,92.,21.8,.81,-3.)
  white=ring(.36,-17.,88.,20.,.83,-2.3)
  lower=ring(-3.,4.,74.,16.,.81,-.5)
  rail=ring(-2.,-.46,77.,17.,.80,-.5)
  self.skin(v,top,C,2.5)
  self.cabin(v)
  self.pennant(v)
  upper,base=self.stripe(v,top,lower,C)
  self.stripe(v,hot,white,R)
  self.stripe(v,rail,lower,N)
  v.poly([*upper,*base[::-1]],N,2.53,close=True)
