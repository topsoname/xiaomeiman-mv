"""A paper light and its lucky star. The upper part carries the shade
and the charm is a second, free pendulum with its own angle."""
from paper import *
class Pair:
 def __init__(self,L=1.,H=0.,R=0.,T=1.,m=1.,g=1.):
  # Mass m hangs on a light cord under the bottom ring. The upper
  # body's radius of gyration R is defined about the center of mass.
  self.L=L;self.H=H;self.T=T
  self.m=m;self.g=g
  self.I=L*L+R*R+m*(L+H)**2
  self.J=m*T*T
  self.Q=m*T*(L+H)
  self.A=(L+m*(L+H))*g
  self.B=m*T*g
 def solve(self,x,dt,h=1/480.,drag=(0.,0.),wind=lambda t:(0.,0.)):
  def rhs(t,state):
   a,b,u,v=state
   i,j=self.I,self.J
   c=self.Q*cos(a-b)
   s=self.Q*sin(a-b)
   gust,flick=wind(t)
   ra=-self.A*sin(a)-s*v*v-i*drag[0]*u+i*gust
   rb=-self.B*sin(b)+s*u*u-j*drag[1]*v+j*flick
   den=i*j-c*c
   return np.array([u,v,(j*ra-c*rb)/den,(i*rb-c*ra)/den])
  x=np.array(x,float)
  a=np.empty((ceil(dt/h)+1,4))
  a[0]=x
  for k in range(1,len(a)):
   t=(k-1)*h
   b=rhs(t,x)
   c=rhs(t+h/2.,x+b*(h/2.))
   d=rhs(t+h/2.,x+c*(h/2.))
   e=rhs(t+h,x+h*d)
   x+=h/6.*(b+2.*c+2.*d+e)
   a[k]=x
  return a
 def energy(self,r):
  a,b,u,v=r.T
  return .5*(self.I*u*u+self.J*v*v)+self.Q*u*v*np.cos(a-b)+self.A*2.*np.sin(.5*a)**2+self.B*2.*np.sin(.5*b)**2

def gravity(l,h,r,tail,m):
 # Set the slow normal frequency to one complete swing in four beats.
 p=Pair(l,h,r,tail,m,1.)
 u=(tau/(4.*B))**2
 # det(g K - u M) = 0. Take the larger positive root.
 a=p.A*p.B
 b=p.A*p.J+p.B*p.I
 c=p.I*p.J-p.Q*p.Q
 return u*(b+sqrt(b*b-4.*a*c))/(2.*a)
O=(160.25,161.8)
H=1./480.
START=-.621
def unit(x):return complex(sin(x),cos(x))
def vector(x):return complex(cos(x),-sin(x))
def bob(j,tail=0.,mass=.052,drop=584.):
 l=drop
 h=217.
 r=197.
 t=tail or (90.5,66.5)[j]
 return Pair(l,h,r,t,mass,gravity(l,h,r,t,mass))
def initial(j):return (.080,.363,-.016,-.13) if not j else (-.078,-.30,.015,.06)
def response(p,j,start=None,t=START):
 drag=(.183,.923)
 # Integrate backwards from the first beat to find the preceding pose.
 x=initial(j) if start is None else start
 q=p.solve([*x[:2],-x[2],-x[3]],-t,H,(-drag[0],-drag[1]))
 pre=q[::-1].copy()
 pre[:,2:]*=-1.
 after=p.solve(x,4.160,H,drag)
 return np.concatenate([pre[:-1],after]),(1-len(pre))*H
@lru_cache(2)
def record(j):return response(bob(j),j)
def angles(j,u):
 a,t=record(j)
 h=min(len(a)-1.0001,max(0.,(u-t)/H))
 k=int(h)
 out=lerp(a[k],a[k+1],h-k)
 return out[0],out[1]
