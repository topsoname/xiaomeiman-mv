"""Six exposures in a shallow helix. Number seven is still unexposed."""
from paper import *
from voyage_photos import Print
from indicate import keys
from prints import print2d

# Preserve the same print size, margin, numbers and registration marks as
# the inspection and the empty frame. A still has no moving eyelashes.
W=480.
H=W*896./804.
F=1380.
@lru_cache(18)
def negative(n,k):
 s=sk.Surface(1608,1792)
 c=s.getCanvas();c.clear(C)
 c.scale(2.,2.)
 c.translate(402.,448.)
 t=(88.168,88.876,89.615,90.442,91.071,91.445)[n]
 a=Paper(c,t,2.)
 print2d(a,n,.15*sin(5.*(t-87.78)))
 img=s.makeImageSnapshot().withDefaultMipmaps()
 if k>=1608:return img
 return img.resize(k,round(k*896/804),sampler('high')).withDefaultMipmaps()

class Slide(Print):
 def points(self,pad=.0):
  return np.array([self.point(W*x,H*y) for x,y in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))])
 def paint(self,v):
  corners=self.points()
  if (np.max(corners[:,0])<0. or np.min(corners[:,0])>1920. or
      np.max(corners[:,1])<0. or np.min(corners[:,1])>1080.):return
  k=max(201,min(1608,round(66*v.k*self.footprint)*8))
  with self.plane(v):
   v.c.drawImageRect(negative(self.n,k),xywh(0,0,W,H),sampler('high'))

# Ground marks for the body of each frame at the fulcrum of the move.
# #1, #2 are at the top and the numbering runs clockwise.
LAYOUT=(
 (263,207,231,15.,7.,-8., .044),
 (1584,198,248,-12.,6.,11., .012),
 (1700,533,274,-18.,4.,-6., .094),
 (1590,855,237,-11.,-9.,7., .145),
 (321,876,248,18.,-7.,-11., .061),
 (192,536,259,18.,3.,3., .156),
)
# Camera displacement on the film plane, visible in / settle, shift on the
# way out, start drawing away / edge. Each card follows a full 3-D pose.
ROUTES=(
 (-440.,-120.,.068,.441, -53.,-351.,1.241,1.643),
 ( 153.,-404.,.063,.536, 141.,-438.,1.367,1.903),
 ( 416., -35.,.156,.627, 425.,  37.,1.580,2.183),
 ( 182., 405.,.121,.584, 161., 409.,1.348,1.862),
 (-163., 414.,.122,.552,-479., -56.,1.819,2.449),
 (-401.,  64.,.165,.605,-411.,-117.,1.281,1.961))
def outside(x):
 if x<0:return 0.
 if x<1:return x*x*(1.757-.757*x)
 return 1.+.5*(1.-exp(-2.486*(x-1.)))
def pose(n,u):
 x,y,w,pan,dip,roll,lag=LAYOUT[n]
 sign=1. if x>960 else -1.
 ai,bi,start,end,ao,bo,x0,x1=ROUTES[n]
 t=u-.8975
 enter=outside((end-u)/(end-start))
 leave=outside((u-x0)/(x1-x0))
 phase=.062*t+.009*t*t*t
 c,s=cos(phase),sin(phase)
 cx=(x-960)*c-(y-540)*s+ai*enter+ao*leave
 cy=(x-960)*s+(y-540)*c+bi*enter+bo*leave
 z=340.*F/w-39.*t+186.*enter+193.*leave
 az=roll+5.3*t+(6.2*sign*enter+5.4*sign*leave)
 yaw=pan+7.8*sin(t*3.27+2.08*n)-7.7*sign*leave-10.*sign*enter
 pitch=dip+6.7*cos(t*3.45-n*1.56)+7.3*enter-11.*leave
 if n==0:
  cy+=12.
  z+=37.
  az+=1.75
 if n==1:
  cx-=10.
  az-=3.4
 if n==3:cy+=4.
 # Make way for the whale. Let its own photograph linger in the foreground.
 if n==4:
  cx-=53.*S(u,1.265,1.87)
  cy+=16.*S(u,1.264,1.941)
 return Slide(n,cx*z/F,cy*z/F,z,340.,yaw,pitch,az,footprint=1.18)
def cards(u):
 return sorted((pose(i,u) for i in range(6)),key=lambda h:-h.z)
def draw(v,u):
 for q in cards(u):q.paint(v)
