"""Screen-printed ink in the same moving UVs as the hem. Each outline is
split once on the flat pattern, then evaluated on the curved textile before
projection. No raster letter images or repeated blends."""
from paper import *
import hn_linen as line
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Impression:
 ink:float=.86
 bleed:float=.165
 point:float=1.03
 petals:float=.8
 position:int=1
 dashes:float=.75
 rinse:float=.3
 def new(self,**kw):return replace(self,**kw)
A=Impression()
tests=[None,A.new(petals=0,dashes=0,ink=1.,point=1.,bleed=0.),A,
   A.new(petals=.97,ink=.94,position=2),A.new(petals=1.26,position=3),
   A.new(petals=1.04,ink=.73,position=4),A.new(petals=.93,ink=.85,position=5),
   A.new(petals=.94,position=6),
   A.new(petals=.973,ink=.641,position=2,point=1.044,dashes=.802),
   A.new(petals=1.066,ink=.811,position=2,point=1.045,dashes=.802),
   A.new(petals=.991,ink=.391,position=2,point=1.068,dashes=.83)]
preset=[None]
letterpress=Paper.char
def use(q):preset[0]=q
def spline(u,bound):
 j=np.floor(u).astype(np.int32)
 s=u-j
 w=np.stack((-.5*s*(1.-s)**2,1.+s*s*(1.5*s-2.5),
        .5*s*(1.+s*(4.-3.*s)),.5*s*s*(s-1.)),axis=-1)
 return (j[:,None]+np.arange(-1,3)).clip(0,bound-1),w
def project(xyz,uv):
 # A bicubic patch on the moving 3-D threads, camera at (960,540,-2070).
 x,wx=spline(uv[:,0],xyz.shape[1])
 y,wy=spline(uv[:,1],xyz.shape[0])
 patch=xyz[y[:,:,None],x[:,None,:]]
 P=np.einsum('ijkd,ij,ik->id',patch,wy,wx)
 return (P[:,:2]-[960.,540.])*(2070./(2070.+P[:,2:3]))+[960.,540.]
def accord(n,local):
 dx=(n[8,10]-n[8,2])/224
 dy=(n[12,6]-n[4,6])/233.5
 a=atan2(dx[1],dx[0]);b=atan2(-dy[0],dy[1]);h=.74*a+.26*b
 mx=.69+.31*max(.78,min(1.1,hypot(*dx)))
 my=.73+.27*max(.78,min(1.1,hypot(*dy)))
 rot=np.array([[cos(h),sin(h)],[-sin(h),cos(h)]])
 shift=np.array([[mx,0.],[mx*.29*(a-b),my]])
 return .62*n[8,6]+.38*n[9,6]+local@shift@rot
@lru_cache(12)
def thread(letter):
 path,x,y,w=glyph(letter,'m900')
 pts=[]
 cmds=[]
 offsets=[]
 for verb,line in path:
  a=int(verb)
  z=(np.array([tuple(v) for v in line])-[x,y])*(162./256.)
  if a==0:pts.append(z[0]);cmds.append(a)
  elif a in (1,2):
   # Two successive points are at one half and at the end of an arc.
   # Recover the true quadratic handle *after* projecting both to the cloth.
   length=sum(np.linalg.norm(np.diff(z,axis=0),axis=-1))
   count=max(1,ceil(length/21.))
   s=(np.arange(1,count*2+1)/(2.*count))[:,None]
   if a==1:val=z[0]+(z[1]-z[0])*s
   else:val=z[0]*(1.-s)**2+2.*s*(1.-s)*z[1]+z[2]*s**2
   offsets.extend(len(pts)+np.arange(0,count*2,2))
   pts.extend(val)
   cmds.extend([2]*count)
  else:
   assert a==5
   cmds.append(5)
 return np.array(pts),cmds,np.array(offsets),path.getFillType()
def curvepoints(n,xyz,local,test):
 uv=local*(test.point/np.array([28.012,29.18]))+[6.,8.38]
 actual=project(xyz,uv)
 return actual if test.ink==1. else lerp(accord(n,local),actual,test.ink)
def trace(v,n,xyz,i,letter,k,sun,r,test):
 if k<1./162.:return
 pts,verbs,m,fill=thread(letter)
 z=curvepoints(n,xyz,pts*k,test)
 z[m]=2.*z[m]-.5*(z[m-1]+z[m+1])
 path=sk.Path.Make([tuple(p)for p in z],verbs,[],fill,True)
 side=complex(*n[8,6])
 light=S(abs(side-sun)/r,1.7,.44)
 ink=N if i<2 else mix(R,0xffbd201a,light*test.bleed)
 v.path(path,ink,0.,k)
@lru_cache(6)
def florets(direction):
 # The same five-petalled print and two stitches as the folded sail.
 # Round petals overlap at the root so there is no crack across the centre.
 t=np.arange(22)*tau/22.
 pieces=[]
 for j in range(5):
  rot=np.exp(1.j*radians(-27.+direction*41.+j*72.))
  z=(.3475*np.sin(t)-1j*(.48+.53*np.cos(t)))*rot
  pieces.append(z)
 z=.224*np.exp(1.j*t)
 pieces.append(z)
 pieces.append(-direction*(1.594+.134*np.exp(1.j*t)-.061j))
 o=(-1.214-.716j)*direction
 z=np.arange(8)*tau/8.
 pieces.append(o+np.where(np.arange(8)%2,.092,.325)*np.exp(1.j*z))
 seq=np.concatenate(pieces)
 return np.stack([seq.real,seq.imag],axis=1)
def embroider(v,xyz,x,y,size,s,r,side,mode):
 f=florets(side)
 uv=f*(size/np.array([28.,29.18]))+[x,y]
 surf=project(xyz,uv)
 a=complex(*np.mean(surf[:110],axis=0))
 back=S(abs(a-s)/r,1.74,.65)
 depth=xyz[12,5,2]
 hue=mix(0xffef5647,R_ON_SKY,back*.549)
 if mode==6:hue=mix(0xff759fc8,0xffeda055,back)
 sc=sk.Path()
 for i in range(5):
  points=surf[i*22:i*22+22]
  sc.addPoly([tuple(p) for p in points],True)
 v.path(sc,hue)
 v.poly(surf[110:132],mix(C,0xffffddb3,back),close=True)
 v.poly(surf[132:154],hue,close=True)
 v.poly(surf[154:],mix(P,0xffff9142,back),close=True)
def selvage(v,n,xyz,i,s,r,d):
 if d.dashes:
  u=np.linspace(.59,11.01,18)
  uv=np.stack([np.c_[u,u+.316].ravel(),np.full(36,15.528)],axis=-1)
  z=project(xyz,uv)
  path=sk.Path()
  for p,q in z.reshape(-1,2,2):path.moveTo(*p);path.lineTo(*q)
  back=S(abs(complex(*n[-1,6])-s)/r,1.89,.71)
  v.path(path,mix(J,0xfff8a25d,back),2.81,d.dashes)
 if not d.petals:return
 ix=d.position
 x,y=10.02,13.067
 if ix==1 and i!=3:return
 if ix in(2,5,6)and i not in (0,3):return
 if ix==4 and i not in (1,3):return
 if i==0 and ix in(2,6):x=1.98
 if i==0 and ix==5:x,y=1.77,2.76
 if ix==3:x=9.932
 em=23.9*d.petals
 embroider(v,xyz,x,y,em,s,r,1 if x>6. else -1,ix)
def begin(who):
 use(who)
 carry=line.sheet
 def page(v,n,world,i,ch,k,s,r,a):
  d=preset[0]
  if d is None or not(74.586<v.t<77.451):return carry(v,n,world,i,ch,k,s,r,a)
  carry(v,n,world,i,ch,.0,s,r,a)
  selvage(v,n,world,i,s,r,d)
  # Honour the unlettered negative used by the closing photograph.
  if Paper.char is letterpress:trace(v,n,world,i,ch,k,s,r,d)
 line.sheet=page
def install():begin(tests[2])
