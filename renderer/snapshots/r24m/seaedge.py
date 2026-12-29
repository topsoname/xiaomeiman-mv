"""Two wind-caught tails of the knot. A transported frame remains
defined through an inflection. Roll of each piece is then independent."""
from paper import *
from indicate import xy
from stagebody import project,local,vec,smooth as scurve
from acting_curves import Curve as K
from dataclasses import dataclass
import softair as sa
import hemline as hem

def unit(M):
 return M/np.maximum(1.e-12,np.linalg.norm(M,axis=-1,keepdims=True))
def bishop(u,n):
 # The minimum rotation maps each chord onto the next. Remove the
 # tangent component once at the clamped end.
 h=n-u[0]*np.dot(n,u[0])
 h=h/np.linalg.norm(h)
 out=np.empty_like(u)
 out[0]=h
 v=(u[:-1]+u[1:])/(1.+np.sum(u[:-1]*u[1:],axis=1))[:,None]
 for i in range(1,len(u)):
  h-=v[i-1]*np.dot(h,u[i])
  out[i]=h
 return out

LENGTH=(665.,668.)
MEAN=(K(0.,12.,.17,8.,.29,-18.,.393,-13.,.48,-29.,.625,-43.,
        .749,-27.,.854,-9.,.952,11.,1.,27.),
      K(0.,62.,.041,57.,.107,37.,.227,16.,.317,-4.,.515,5.,.593,-13.,.73,-24.,.88,6.,1.,41.))
AZ=(K(0.,3.,.171,-9.,.38,8.,.61,-4.,.74,-17.,1.,6.),
    K(0.,3.,.134,11.,.23,8.,.45,-8.,.736,8.,1.,13.))
W=(K(0.,9.8,.063,19.2,.17,28.,.27,35.4,.43,20.8,.619,37.9,.796,26.5,.917,11.,1.,.0),
   K(0.,13.,.064,34.,.135,47.,.204,38.,.355,24.,.503,36.,.679,39.,.819,23.,.938,11.,1.,.0))
@lru_cache(8)
def cuts(i,n):
 s=np.linspace(.0,1.,n+1)
 x=(s[:-1]+s[1:])*.5
 return s,x,np.array([MEAN[i](a)for a in x]),np.array([AZ[i](a)for a in x]),np.array([W[i](a)for a in s])
def root(g):
 return g.rib(local(593.,1006.,116.+21.*g.chest))
@dataclass
class Rib:
 axis:np.ndarray
 side:np.ndarray
 width:np.ndarray
 tip:np.ndarray
 @property
 def upper(self):return self.axis-self.width[:,None]*self.side
 @property
 def lower(self):return self.axis+self.width[:,None]*self.side
 def screen(self):
  return tuple(project(p)for p in(self.upper,self.axis,self.lower))
def sweep(g,i,n=53,wind=1.,lag=1.,phi=0.,trim=(-6.,1.,.064)):
 s,x,mu,d,b=cuts(i,n)
 age=g.t-202.32
 beat=age-trim[2]*i
 w=wind*(1.-.411*sa.HEART(g.t))
 # The two strips share the gust and the support, but carry it at
 # different speeds. Their centre lines have constant arc lengths.
 wave=4.57*beat-(5.49+.43*i)*lag*x
 high=7.89*beat-(7.13+.91*i)*lag*x+1.3
 z=wave*.883+phi
 lift=-g.press*1.36-3.4*event(g.t,205.248,.626)
 a=mu+lift*(1.-.46*x)+w*((6.19+5.27*x)*np.sin(wave)+4.12*np.cos(high))
 a+=trim[i]*(np.exp(-.5*((x-.173)/.16)**2)-.41*np.exp(-.5*((x-.728)/.184)**2))
 f=d+w*(4.2*np.cos(z-.38)+2.53*np.sin(high))
 if i:
  a=mu+(a-mu)*(.14+.86*scurve(x,.02,.303))
 a=np.radians(a)
 f=np.radians(f)
 direction=np.stack((np.cos(a)*np.cos(f),np.sin(a)*np.cos(f),np.sin(f)),axis=1)
 p=np.vstack([np.zeros((1,3)),np.cumsum(direction*LENGTH[i]/n,axis=0)])+root(g)
 u=unit(np.gradient(p,axis=0))
 N=bishop(u,vec(-u[0,1],u[0,0],.01))
 B=np.cross(u,N)
 shift=-.34+i*.963
 tw=np.radians((8.7+14.6*s)*np.sin(5.87*s+shift)
            +w*(11.23*np.cos(wave[0]-s*5.06+1.3)+4.68*np.sin(high[0]-s*7.92)))
 e=N*np.cos(tw)[:,None]+B*np.sin(tw)[:,None]
 return Rib(p,e,b,u)
def contour(a,b):
 # A closed outline, with quadratic joins at the chord midpoints.
 def smooth(x):
  middle=.5*(x[1:]+x[:-1])
  return [tuple(x[0])]+[(*v,*w)for v,w in zip(x[1:-1],middle[1:])]+[tuple(x[-1])]
 return shape(*smooth(a),*smooth(b[::-1]),())
def paint(v,rib,i):
 u,c,d=rib.screen()
 path=contour(u,d)
 v.path(path,hem.SCARLET)
 v.path(path,hem.B,4.22)
 if i:
  k=int(.187*len(c))
  w=np.linspace(.0,1.,k)
  ctr=lerp(c[:k],u[:k],(.16+.54*w**1.43)[:,None])
  v.path(contour(ctr,ctr+(d[:k]-u[:k])*(.123*(1.-w)**1.23)[:,None]),hem.B)
 else:
  # The return lines grow out of the top edge, turn toward the centre
  # and taper into one stroke within the moving band.
  j=int(len(c)*.383)
  stop=int(len(c)*.541)
  f=np.linspace(0.,1.,stop-j)
  blend=.084+.169*f+.241*np.sin(pi*f*.5)
  l=lerp(u[j:stop],c[j:stop],blend[:,None])
  h=.118*(1.-f)**1.26
  v.path(contour(l,l+(u[j:stop]-c[j:stop])*h[:,None]),hem.B)
def draw(v,g):
 for i in (0,1):paint(v,sweep(g,i),i)
 p=complex(*project(root(g)))
 with v.at(*xy(p),1.+g.chest*.008,g.lean*.74+g.press*.53):
  with v.at(-593.,-1006.):hem.knot(v)
