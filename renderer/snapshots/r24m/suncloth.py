"""The scarf on the front model. The lower end drops in front of the blouse
and folds to the side under her forearm. Both ends share the same knot.
Integrate unit tangents along the material, including the turn at its edge."""
from dayblouse import *
from daylight import K
from daywind import WIND
from indicate import xy
def unit(x):return x/np.maximum(1.e-9,np.linalg.norm(x,axis=-1)[...,None])

def returns(v,m):
 # Red returns inside the sailor collar; all the ink unites at the bow.
 m.paint(v,[(488.,795.),(530.,850.,602.,857.,621.,907.),
    (627.,936.),(537.,938.,512.,910.,488.,795.)],RED,4.)
 m.paint(v,[(735.,804.),(695.,856.,641.,862.,621.,907.),
    (621.,927.),(709.,937.,724.,895.,735.,804.)],RED,4.)
 m.mark(v,[(512.,834.),(537.,869.,595.,895.,607.,913.),
    (568.,893.,528.,861.,512.,834.)])
 m.mark(v,[(722.,828.),(702.,864.,661.,892.,630.,913.),
    (653.,890.,701.,856.,722.,828.)])

def bow(v,q):
 m=Plate(q.rib,137.)
 m.paint(v,[(585.,920.),(585.,887.,660.,888.,654.,925.),
       (653.,949.,642.,957.,632.,960.),
       (619.,962.,595.,957.,590.,943.),(586.,934.,585.,929.,585.,920.)],RED,4.1)

LENGTH=(557.,597.)
TIP=(K(.0,4.,.116,6.,.317,-5.,.477,-10.,.605,-21.,.741,-37.,.87,-21.,.94,-14.,1.,10.),
     K(.0,105.,.062,94.,.151,59.,.245,21.,.343,-12.,.505,-10.,.696,-8.,.86,3.,.953,24.,1.,47.))
ELEV=(K(.0,22.,.087,18.,.19,10.,.31,3.8,.473,1.,.626,4.4,.72,-6.,1.,-9.),
      K(.0,5.,.11,2.,.246,9.,.374,14.,.461,6.,.66,-4.,.77,-3.2,1.,3.2))
WIDTH=(K(.0,9.,.05,10.,.152,18.,.328,27.,.476,14.,.566,26.,.725,37.,.858,22.,.939,9.,1.,.0),
       K(.0,13.,.046,25.,.124,43.,.193,43.,.277,35.26,.421,19.,.577,28.,.735,35.,.842,21.,.93,12.,1.,.0))
@lru_cache(16)
def strips(j,n):
 s=np.linspace(0.,1.,n+1)
 x=.5*(s[1:]+s[:-1])
 w=np.array([WIDTH[j](u)for u in s])
 if j:
  # Round the compressed folds close to the knot. Retain the original
  # end point, which should stay as sharp as the other ribbon.
  s1=np.arange(-6,7)
  win=np.exp(-.5*(s1/2.34)**2)
  w=lerp(w,np.convolve(np.pad(w,6,mode='edge'),win/win.sum(),mode='valid'),smooth(s,.47,.253))
 return s,x,np.array([TIP[j](u)for u in x]),np.array([ELEV[j](u)for u in x]),w
def cloth(q,j,n=60,wind=1.):
 s,x,a,z,w=strips(j,n)
 t=q.t-.065*j
 # The trailing end receives the breeze later than the fixed end. An
 # upward change of pressure is followed by a smaller return, not a loop.
 g=np.fromiter((WIND(t-.813*r) for r in x),float)
 lag=np.fromiter((WIND(t-.813*r-.219) for r in x),float)
 dx=wind*smooth(x,.08,.63)
 bend=(lag-g)*9.85+2.47*g*np.sin(5.*x+j)
 if j:dx*=smooth(x,.123,.419)
 a=np.radians(a+dx*(bend-7.46*g)+(1.-x)*q.lift*(1.7+j*1.3))
 z=np.radians(z+dx*(7.*lag-5.*g)+q.lift*(1.-smooth(x,.1,.43))*(5.2-1.71*j))
 tangent=np.column_stack((np.cos(a)*np.cos(z),np.sin(a)*np.cos(z),np.sin(z)))
 axis=np.vstack((np.zeros((1,3)),np.cumsum(tangent*LENGTH[j]/n,axis=0)))
 axis+=q.knot+vec(1.,4.+2.7*j,4.)
 T=unit(np.gradient(axis,axis=0))
 normal=unit(np.column_stack((-T[:,1],T[:,0],np.zeros(len(T)))))
 F=np.cross(T,normal)
 twist=np.radians(8.8*np.cos(7.1*s+j)+(14.2+8.4*g[0])*np.sin(5.*s+j)+6.1*lag[-1]*s)
 side=(np.cos(twist)[:,None]*normal+np.sin(twist)[:,None]*F)*w[:,None]
 return axis,axis-side,axis+side
def sheet(p,Q):
 def rows(x):
  middle=.5*(x[1:]+x[:-1])
  return [tuple(x[0])]+[(*a,*b)for a,b in zip(x[1:-1],middle[1:])]+[tuple(x[-1])]
 return shape(*rows(p),*rows(Q[::-1]),())
def streamer(v,q,i):
 mid,beg,end=cloth(q,i)
 p,a,b=[project(u)for u in (mid,beg,end)]
 sh=sheet(a,b)
 ink(v,sh,RED,3.86)
 if i:
  f=np.linspace(.0,1.,10)
  j=2
  u=lerp(p[j:j+10],a[j:j+10],(.04+.47*f**1.05)[:,None])
  w=(b[j:j+10]-a[j:j+10])*(.128*(1.-f)**1.636)[:,None]
  v.path(sheet(u,u+w),NAVY)
 else:
  d0=21
  d1=36
  u=np.linspace(.0,1.,d1-d0)
  n=lerp(b[d0:d1],p[d0:d1],(.12+.78*u-.41*u*u)[:,None])
  v.path(sheet(n,n+(b[d0:d1]-p[d0:d1])*(.16*(1.-u)**1.52)[:,None]),NAVY)
 return sh
def dress(v,q):
 returns(v,Plate(q.rib,128.))
 sheets=[streamer(v,q,i) for i in (0,1)]
 bow(v,q)
 return sheets
