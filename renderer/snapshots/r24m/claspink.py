"""Inked hands for the last line. The arm and five fingers share a
continuous silhouette. The lines between fingers taper into the palm.
"""
from paper import *
from indicate import xy,turn
import hemline as hem
import handfold as hf

INK=0xff162647
SKIN=hem.PALE
def unit(z):return z/max(.00001,abs(z))
def arc(a,b,c):return (*xy(a),*xy(b),*xy(c))

def bridge(A,B,C,D):
 a=unit(B-A)
 b=unit(C-A)
 c=unit(D-B)
 d=unit(D-C)
 h=abs(B-A)
 k=abs(C-B)
 j=abs(D-C)
 return [arc(A+.44*h*a,B-.29*h*b,B),
         arc(B+.33*k*b,C-.36*k*c,C),
         arc(C+.31*j*c,D-.48*j*d,D)]
class Digit:
 def __init__(self,h,i):
  self.h=h
  self.i=i
  a,b,c,d=h.points[i]
  z0,z1,z2,z3=map(unit,(b-a,.397*(b-a)+.603*(c-b),d-b,d-c))
  j=(1.j if h.m else -1.j)
  radii=((18.,16.,12.97,10.2),(15.55,13.86,11.91,10.56),
    (15.41,13.84,12.09,10.28),(14.76,12.72,11.47,9.77),(12.98,11.41,10.08,8.89))[i]
  q=(.97 if h.m else .913)if not i else (.961 if i in(2,3)else 1.)
  A,B,C,D=r=np.array(radii)*q
  u=np.array([z0,z1,z2,z3])*j
  along=np.array([a,b,c,d])
  self.hi=hi=along+u*r
  self.lo=lo=along-u*r*np.array([1.,1.09,1.066,.975])
  if i:
   # Compress the soft edge of the pad under contact.
   if i>1:
    p=h.points[i-1,3]
    hi[3]-=u[-1]*max(0.,(D+10.73-dot(p-d,u[-1]))*.445)
   if i<4:
    p=h.points[i+1,3]
    lo[3]+=u[-1]*max(0.,(D+10.33-dot(d-p,u[-1]))*.445)
  self.hiPath=bridge(*hi)
  self.lowPath=bridge(*lo[::-1])
  tip=d+z3*D*1.062-u[3]*.077*D
  self.end=[arc(hi[3]+z3*D*.683,tip+.44*D*u[3],tip),
    arc(tip-.607*D*u[3],lo[3]+z3*D*.79,lo[3])]
  self.tip=tip
  self.d=d
  self.unit=z3
  self.out=u[-1]
  self.pad=D
 def nail(self,v):
  # A broken sliver. Tip shape communicates rotation without a whole nail.
  h=self.pad
  x=self.unit
  y=self.out
  a=self.tip-.344*h*x+.195*h*y
  b=self.d-1.067*h*x-.377*h*y
  v.curve([xy(a),arc(a-.514*h*y-.229*h*x,b+.482*h*x-.27*h*y,b),
           arc(b+.647*h*x-.085*h*y,a-.217*h*y-.26*h*x,a)],INK,0.,.78)
def dot(x,y):return (x*y.conjugate()).real

class Line:
 def __init__(self,a,b):
  # The between-finger seam is drawn once, from a common web out
  # to the place where the two fingers part. No double contours.
  self.index=b.i
  self.F=a.h.m
  x=a.lo
  y=b.hi
  u=unit(a.unit+b.unit)
  v=u*(1j if self.F else -1j)
  self.u=u
  P,Q=x[3],y[3]
  sl=dot(Q-P,u)
  g=dot(P-Q,v)
  depth=2.4+1.86*max(0.,g-.03*abs(sl))
  pa=max(0.,-sl)+depth
  pb=max(0.,sl)+depth
  z=.5*(P-u*pa+Q-u*pb)
  # Allow for the bend at the distal joints.
  mid=(x[2]+y[2])*.5
  z+=v*dot(mid-z,v)*(.15+.56*S(depth,2.,24.))
  k=unit(lerp(unit(z-(x[1]+y[1])*.5),u,.445))
  self.cusp=z
  self.drop=arc(P-.383*pa*a.unit-v*min(.84,max(.0,-g)*.25),z+.388*pa*k,z)
  self.rise=arc(z+.329*pb*k,Q-.479*pb*b.unit,Q)
  j=(x[0]+y[0])*.5
  n=(x[1]+y[1])*.5
  self.begin=lerp(j,n,(.045,.006,-.098)[b.i-2])
  self.pip=lerp(n,(j+z)*.5,.181)
  self.axis=k
 def draw(self,v):
  a,b,c=self.begin,self.pip,self.cusp
  x=unit(b-a)
  y=unit(c-a)
  z=self.axis
  p=abs(a-b)
  q=abs(c-b)
  m=1.j*2.17*y
  n=1.j*2.29*z
  v.curve([xy(a),arc(a+.45*p*x+1.22j*x,b-.251*p*y+.89*m,b+m),
           arc(b+.32*q*y+1.14*m,c-.35*q*z+n,c+n),xy(c-n),
           arc(c-.35*q*z-n,b+.32*q*y-1.04*m,b-m),
           arc(b-.36*p*y-.98*m,a+.28*p*x-1.39j*x,a)],INK)

def join(digits):
 h=digits[0].h
 w=h.wrist
 e=h.elbow
 u=unit(w-e)
 side=u*(1j if h.m else -1j)
 r=w+side*(51.6 if not h.m else 58.15)
 l=w-side*52.6
 outer=e+side*68.4
 inner=e-side*76.
 a,b,c,d=digits[1].hi
 z,y,x,j=digits[-1].lo
 hand=[xy(outer),arc(outer+123.*u,r-.23*abs(e-w)*u,r),
       arc(r+(65. if not h.m else 81.)*u,b-(119. if not h.m else 116.)*unit(b-a),b),*digits[1].hiPath[1:],*digits[1].end]
 splits=[]
 for i in range(1,4):
  crease=Line(digits[i],digits[i+1])
  splits.append(crease)
  hand.extend((crease.drop,crease.rise,*digits[i+1].end))
 hand.extend([*digits[4].lowPath[:2],arc(y-75.*unit(y-z),l+81.*u,l),
   arc(l-93.*u-7.*side,inner+146.*u,inner),()])
 return shape(*hand),splits
def thumb(v,h):
 d=Digit(h,0)
 u=unit(h.wrist-h.elbow)
 side=u*(1j if h.m else -1j)
 a=h.wrist+32.*side-27.*u
 f=h.wrist-27.*side
 X=d.hi
 Y=d.lo
 b=X[1]
 e=Y[1]
 outline=shape(xy(a),arc(a+(108. if h.m else 96.)*u,b-(45. if h.m else 72.)*unit(X[2]-X[0]),b),*d.hiPath[1:],
           *d.end,*d.lowPath[:2],arc(e-51.*unit(Y[2]-Y[0]),f+40.*u,f),())
 v.path(outline,SKIN)
 v.path(outline,INK,4.21)
 if not h.m:d.nail(v)
def lines(v,h,nail=True,contact=None):
 ds=[Digit(h,i)for i in range(5)]
 p,splits=join(ds)
 if contact is not None:
  t=h.g.t
  press=hf.PRESS(t-.034)
  k=(3.17+2.14*press)*(1.-.31*hf.OPEN(t))
  # Occlusion on the back of her hand follows the other hand. Keep
  # the rim thin and stop it exactly at the outer skin contour.
  with v.at():
   v.clipshape(contact)
   with v.at(*xy(k*turn(87.+4.*press))):v.path(p,INK)
 v.path(p,SKIN)
 with v.at():
  v.clipshape(p)
  for line in splits:line.draw(v)
  if nail:
   for d in ds[1:]:d.nail(v)
 v.path(p,INK,4.37)
 return p
def paint(v,t,motion=1.,nail=True):
 a,b=hf.clasp(t,motion)
 # The left thumb hooks behind the heel of the right hand.
 thumb(v,b)
 thumb(v,a)
 back=lines(v,a,nail)
 lines(v,b,nail,back)
