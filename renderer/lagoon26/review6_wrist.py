"""Join the near wrist to its foreshortened red shoulder in the live print.
The sole still follows the original arc over the rail. No held photos move.
"""
import breezy as b
from paper import S,shape
from indicate import xy,turn,stamp

def active(g):
 return .317<g.u<.843 and g.style is b.DAY

def atlas(g):
 # Basis of the inked cuff at this instant, including the changing pressure.
 q,a,p,z=g.foot(1)
 i=-.934*(1.+.042*p)*turn(a)
 j=.934j*(1.-.046*p)*turn(a)
 return lambda x,y:q+i*x+j*y

def support(g):
 # A small elbow turns behind the palm, clipping naturally at the lip.
 p=atlas(g)
 # Follow the same tangent at the wrist and at the visible flank.
 # No new lengths are added to either joint.
 a=p(-81.,-52.)
 body=g.chest.controls(b.BODY)
 e=complex(*body[26][-2:])
 start=p(*b.PAW[0]);r=b.PAW[1]
 h1,h2,h3=[p(x,y)for x,y in zip(r[::2],r[1::2])]
 u=.087;f=1.-u
 root=f**3*start+3.*u*f*f*h1+3.*u*u*f*h2+u**3*h3+.4
 dy=e.imag-root.imag
 if dy<.1:return None
 t=(start-h1)*f*f+2.*u*f*(h1-h2)+u*u*(h2-h3)
 t/=abs(t)
 v=complex(*body[27][:2])-e
 v/=abs(v)
 lower=shape(xy(a),stamp(p(-101.,-26.),root-12.*t,root),
    stamp(root+dy*.41*t,e+dy*.372*v,e),(536.,e.imag),(520.,a.imag+16.),())
 return lower
class Turnover:
 def __init__(self,v,g):
  self.v=v
  self.g=g
  self.first=True
 def __getattr__(self,k):return getattr(self.v,k)
 def poly(self,pts,*args,**kwargs):
  # Smoothed heel where a dark line would cut the wrist into an oval.
  count=len(pts)//2
  assert count==33
  q=self.g.u
  blend=S(q,.350,.403)
  settle=S(q,.597,.842)
  got=[]
  for i in range(len(pts)):
   j=len(pts)-1-i
   u=min(i,j)/(count-1)
   cut=1.-S(u,.105,.26)if self.first else S(u,.58,.740)
   x,y=pts[i];x1,y1=pts[j]
   end=S(u,.15,.88)if self.first else S(1.-u,0.,.458)
   # Decrement just the portion that has not yet rolled onto the rail.
   # The existing, open landing crease therefore appears only once.
   r=.5*blend*cut*(1.-settle)/max(1.e-8,1.-settle+settle*end)
   got.append((x+(x1-x)*r,y+(y1-y)*r))
  if self.first:
   self.first=False
   self.outer=got
   return
  return self.v.poly(got[:count]+self.outer+got[count:],*args,**kwargs)
def union(g,extra):
 body=b.un(g.chest.path(b.BODY),g.upper(1))
 return b.un(body,extra) if extra else body

def rim(g,v):
 p=atlas(g)
 body=union(g,support(g))
 hand=shape(*[sum((xy(p(x,y))for x,y in zip(row[0::2],row[1::2])),())for row in b.PAW])
 joined=b.un(body,hand)
 clip=shape(*[xy(p(x,y))for x,y in ((-114.,-42.),(-80.,-42.),(-78.,37.),(-114.,37.))],())
 with v.at():
  v.clip(515.,609.,188.,236.)
  v.clipshape(clip)
  v.path(joined,g.style.line,7.67)
def install():
 if getattr(b,'_review6_wrist',False):return
 torso=b.Gate.torso
 paw=b.Gate.paw
 star=b.tag
 def brace(g,v):
  torso(g,v)
  if not active(g):return
  extra=support(g)
  if extra is None:return
  body=union(g,extra)
  with v.at():
   v.clip(556.,695.,118.,160.)
   v.path(body,g.style.back)
   v.path(body,g.style.line,8.)
 def fold(g,v,side):
  if not (side and active(g)):return paw(g,v,side)
  paw(g,Turnover(v,g),side)
  if g.u<.670:rim(g,v)
 def swing(u,v,z,c=b.DAY):
  if c is b.DAY and .212<u<.652:
   bend=-10.6*S(u,.212,.411)*(1.-S(u,.417,.652))
   with v.at(*xy(z),1.,bend):return star(u,v,0j,c)
  return star(u,v,z,c)
 b.tag=swing
 b.Gate.torso=brace
 b.Gate.paw=fold
 b._review6_wrist=True
