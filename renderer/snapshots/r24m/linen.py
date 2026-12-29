"""A breeze sends the same crest through four words and two embroidered corners."""
from night import *
class Bolt:
 W=1576.
 H=669.
 def __init__(self,t,*,count=1400,slack=1.):
  self.t=t
  beta,pitch,ampl,wave=-31.,.571,.664,1.112
  # Material is cut diagonally across a traveling wave profile; at each
  # instant we can lay it flat again without stretching any thread.
  a=radians(beta)
  self.ca,self.sa=cos(a),sin(a)
  roll=radians(-6.+4.6*ease(t/1.5))
  tilt=pitch+.018*sin(3.4*t)
  yaw=.054*sin(3.77*t+1.89)+.085*sin(2.9*t-.52)
  self.pose=np.array([[cos(roll),-sin(roll),0],[sin(roll),cos(roll),0],[0,0,1.]])@np.array([[cos(yaw),0,sin(yaw)],[0,1,0],[-sin(yaw),0,cos(yaw)]])@np.array([[1,0,0],[0,cos(tilt),sin(tilt)],[0,-sin(tilt),cos(tilt)]])
  self.center=np.array([957.+12.*sin(3.5*t),524.+12.*cos(3.7*t-.7),0.])
  l=2*.70*self.W
  step=l/count
  self.base=np.linspace(-l/2,l/2,count+1)
  s=(self.base[:-1]+.5*step)/self.W
  # By the third syllable the wind presses in a second time, then eases.
  follow=.043*(exp(-((t-.518)/.165)**2)-exp(-((t-.793)/.179)**2))
  p=(t+follow-.063)*.224/.390-.336
  u=tau*wave*(s-self.ca*p)
  angle=ampl*(np.sin(u)+.135*np.sin(2*u+.35)+.063*np.cos(3*u-.83))
  r=np.clip((abs(s)-.304)*5.9,0.,1.)
  mid=u-.74
  theta=r*(.48*np.sin(mid*2.02+2.75*s-1.1)-.096)-.061*r*r
  # The little crease at the leading corner runs outwards.
  theta+=.23*r**1.5*np.cos(29.7*s-6.15*t+.74)
  angle=(angle+theta)*slack
  self.psi=angle
  X=np.r_[0,np.cumsum(np.exp(1j*angle))*step]
  # Remove arbitrary offsets of the guide curve. Do not drag the center.
  sel=(abs(self.base)<.50*self.W)
  self.xyz=X-X[sel].mean()
 def grid(self,x,y):
  x,y=np.broadcast_arrays(x,y)
  l=x*self.ca+y*self.sa
  k=-x*self.sa+y*self.ca
  r=np.interp(l,self.base,self.xyz)
  x=self.ca*r.real-self.sa*k
  y=self.sa*r.real+self.ca*k
  return np.stack([x,y,r.imag],axis=-1)@self.pose.T+self.center
 def map(self,f,k):
  return self.grid((np.asarray(f)-.5)*self.W,.5*self.H*np.asarray(k))[...,:2]
 def point(self,f,k):
  return complex(*self.map(f,k))
 def edges(self):
  f=np.linspace(0,1,130)
  k=np.linspace(-1.,1.,39)
  return [*self.map(f,-1.),*self.map(1.,k),*self.map(f[::-1],1.),*self.map(0.,k[::-1])]
F=np.linspace(0,1,131)
K=np.linspace(-1,1,64)
def typeface(v,A,t,fold=0.):
 for i in range(4):
  f=.164+i*.224
  dx,dy=A.map(f+.041,0.)-A.map(f-.041,0.)
  z=degrees(atan2(dy,dx))
  ink=N if i<2 else 0xffed4834
  start=(1.278,1.377,1.445,1.625)[i]
  lift=S(t,start,start+(.118 if i==0 else .153))
  if lift>.999:continue
  with v.at(*A.map(f,0),1.-.114*lift,.791*z,1.-.76*lift):
   v.sing('dsheet',0,0,209,ink,'m900',1.,i,i+1,how='flip',lead=[.131,.166,.158,.173][i],a=1.-lift)
def hem(v,A,strength=1.):
 if strength<.001:return
 # One unbroken thread, then a lighter hand stitch along the outside.
 rims=np.linspace(.056,.931,32)
 dash=np.array([rims,rims+.012]).T
 edge=np.linspace(-.78,.721,13)
 vertical=np.array([edge,edge+.059]).T
 for b in (-1.,1.):
  k=.862*b
  f=.5+.47*b
  v.poly(A.map(f,.862*K),L,4.77,strength)
  v.poly(A.map(.5+.47*K,k),L,5.44,strength)
  path=sk.Path()
  for p,q in A.map(dash,k+.047*b):path.moveTo(*p);path.lineTo(*q)
  for p,q in A.map(f+.009*b,vertical):path.moveTo(*p);path.lineTo(*q)
  v.path(path,J,3.39,strength)
  for j in (-1.,1.):v.star(*A.map(f,.862*j),10.,SB,strength)
def berry(A,b):
 x,y=A.map(.5+b*.42,.623*b)
 dx,dy=A.map(.5+b*.42+.016,.623*b)-A.map(.5+b*.42-.016,.623*b)
 return x,y,34.,degrees(atan2(dy,dx))
def flower(v,A,b,strength=1.):
 x,y,r,a=berry(A,b)
 with v.at(x,y,1.,a):
  v.star(-45*b,-25*b,10.,P,strength)
  v.dot(-55*b,2*b,4.6,R,strength)
  v.flower(0.,0.,r,R,C,-27.+b*41,strength)
def patch(v,A,r=1.):
 v.poly(A.edges(),C)
 hem(v,A,r)
 for j in (-1.,1.):flower(v,A,j,r)
 typeface(v,A,A.t)
