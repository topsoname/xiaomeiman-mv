"""Let the red flower carry the eye right as the rider relaxes her hand.

Append after midsummer30. The contact solve, flower, collar, face, kitten,
whale and clouds are unchanged. Only the already separated arm is inked.
All points use the aeronaut cel's own model space.
"""
from functools import wraps
from types import SimpleNamespace
import numpy as np
import sylph30 as s, indicate as i
from handstar import fingers, LENGTHS, project, W
from paper import sk,S,event,shape,lerp
from math import sqrt

N=i.INK
C=i.SKIN
zv=s.vec
unit=lambda z:z/abs(z)
turn=i.turn
START=174.980
STOP=176.328
# Last attitude: shoulder, forearm, hand, then the four fingers in
# index-to-pinkie order, palm, and three thumb hinge directions.
RELEASE=(-57.,71.,67.,
         -7.,11.,27.,38., 0.,17.,35.,46., 4.,22.,44.,56., 5.,29.,56.,69.,
         67.,-12., -32.,27.,-17.,17.,-5.,3.)


class Arm:
 def __init__(self,t,p,o):
  # Shoulder drops first. The wrist is still carried by the wind
  # for another half second after the elbow folds.
  ag=.98*S(t,START,175.632)+.02*S(t,175.4,176.25)
  eg=.97*S(t,175.093,175.781)+.03*S(t,175.45,176.25)
  wg=.889*S(t,175.117,175.784)+.111*S(t,175.48,176.35)
  self.k=S(t,174.991,175.339)
  self.roll=S(t,175.054,175.694)
  self.creasing=S(t,175.177,175.441)
  self.a=lerp(p.a,o[0],ag)-1.23*event(t,175.399,.446)
  self.b=lerp(p.b,o[1],eg)+.55*event(t,175.602,.386)
  self.c=lerp(p.c,o[2],wg)
  # X projection decreases as the arm comes towards camera. The
  # forearm, seen in profile by the end, has the opposite change.
  self.elbow=i.A+(i.E-i.A)*turn(self.a)*sqrt(1.-.079*ag)
  self.wrist=self.elbow+(i.W-i.E)*turn(self.b)*sqrt(1.+.325*eg)

def grip(t,p,o):
 # V46 uses the same three-dimensional chain in the preceding tap.
 # Preserve the lens calibration while the distal joints relax in order.
 opt=s.profiles[91]
 a=s.grip(t-173.39,opt)
 b=fingers(np.array([36.,o[19],o[20],1.,*o[3:19],*o[21:]]))
 k=S(t,175.05,175.676)
 state=lerp(a.F[:,0],b.F[:,0],k)
 ell=lerp(a.T[0],b.T[0],k)
 u,w=(np.diff(q.T,axis=0)for q in (a,b))
 u=lerp(u,w,S(t,175.067,175.683))
 u*=(np.array([28.,26.,22.])/np.linalg.norm(u,axis=1))[:,None]
 a.T[0]=ell
 a.T[1:]=ell+np.cumsum(u,axis=0)
 f=np.arange(4)[:,None]
 g=np.arange(3)[None,:]
 z=np.clip((t-174.986-.024*f-.014*g)/.493,0.,1.)
 z=z*z*(3.-2.*z)
 u,w=(np.diff(q.F,axis=1)for q in (a,b))
 u=lerp(u,w,z[:,:,None])
 u*=(LENGTHS/np.linalg.norm(u,axis=2))[:,:,None]
 a.F[:,0]=state
 a.F[:,1:]=a.F[:,0:1]+np.cumsum(u,axis=1)
 scale=s.local(opt)
 frame=s.mat(scale*turn(p.c));centre=zv(p.wrist)
 F=(project(a.F)-W)@frame.T+centre
 T=(project(a.T)-W)@frame.T+centre
 edges=[s.curves(f,j,abs(scale)*opt.slim)for j,f in enumerate(F)]
 thumb=s.curves(T,-1,abs(scale)*opt.slim)
 return SimpleNamespace(F=F,o=centre,p=p,edges=edges,thumb=thumb)


def split(ctrl,t):
 # Split the original two cubics, retaining their initial shapes.
 a,b,c,d=ctrl
 p,q,r=lerp(a,b,t),lerp(b,c,t),lerp(c,d,t)
 l,m=lerp(p,q,t),lerp(q,r,t)
 return (a,p,l,lerp(l,m,t),m,r,d)

def chain(edge):
 coords=[complex(*edge[0])]
 for seg in edge[1:]:
  coords.extend(complex(*q)for q in zip(seg[::2],seg[1::2]))
 return np.array([*split(coords[:4],.775),*split(coords[3:],.212)[1:]])

def base(p):
 a,b=i.sweep(None,p)
 x=complex(*a[0])+turn(p.c)*complex(1.7,-.18)
 y=complex(*b[0])+turn(p.c)*complex(-.67,1.93)
 ray=turn(p.c+38.)
 a[0]=i.xy(x)
 a[1]=i.xy(x+ray*37.)+a[1][2:]
 aim=complex(*b[2][-2:])
 tangent=unit(complex(*b[3][:2])-aim)
 b=[i.xy(y),i.stamp(y+ray*39.,aim-42.*tangent,aim),*b[3:]]
 return chain(a),chain(b)

def bone(p):
 # F and D run wrist to elbow to sleeve. The inside meets at the
 # projected flexion crease. The outside rounds the point of the elbow.
 top,low=base(p)
 E=p.elbow
 F=unit(E-p.wrist)
 D=unit(i.A-E)
 J=unit(F+D)
 m=abs((F+D)/2.)
 K=E-1j*J*(23.4/m+.1)+D*1.9
 L=K-F*(27.+3.4j)
 R=K+D*(28.-8.5j)
 H=K-1j*J*1.55
 cap=i.A+D*16.-D*32.j-11.j*p.roll
 p.crease=lerp(top[6],H,p.k),F
 wr=turn(38.+.13*p.b+.87*p.c)
 top[0]+=wr*3.4j*p.k
 low[0]-=wr*3.8j*p.k
 neck=np.array([
   top[0],top[0]+wr*34.,L-F*(31.+1.6j),L,
   L+F*(11.+.57j),H-9.*F-1.77j*F,H,
   H+D*(7.3-2.7j),R-D*(12.-2.55j),R,
   R+D*(29.-6.2j),cap-D*(51.+7.5j),cap])
 # Leave a hint of bone at the tip, with the triceps returning to the cuff.
 u=min(1.,max(0.,(1.-m)*2.))
 K=E+1j*J*(24.6+2.7*u)+F*4.*u
 L=E+F*(25.57j-23.5)
 R=E+D*(24.9j+30.)
 cap=i.A+D*(16.+34.j)-10.j*u
 tail=np.array([
   low[0],low[0]+wr*42.,L-F*(48.-6.6j),L,
   L+F*(10.+6.*u-1.55j),K-J*(10.+4.5*u),K,
   K+(10.+6.8*u)*J,R-D*(14.+3.95*u+1.34j),R,
   R+D*(33.+3.11j),cap-D*(48.-5.6j),cap])
 return lerp(top,neck,p.k),lerp(low,tail,p.k)


def drawpath(a):
 return [i.xy(a[0])]+[i.stamp(*a[n:n+3])for n in range(1,len(a),3)]

def add(path,pts):
 for j in range(1,len(pts),3):path.cubicTo(*i.stamp(*pts[j:j+3]))

def outline(h,upper,under):
 # Same palm anchors and occlusion order as the original pointing hand.
 a=zv(upper[0]);b=zv(under[0])
 x=h.edges[0][1][-1][-2:]; y=h.edges[3][0][0]
 first=s.norm(h.F[0,1]-h.F[0,0])
 ray=zv(turn(h.p.c+38.+.13*h.p.k*(h.p.b-h.p.c)))
 path=shape(*drawpath(upper));path.lineTo(*i.xy(under[-1]))
 add(path,under[::-1])
 heel=h.thumb[0][1]
 Y=np.array(heel[-2:]);tangent=s.norm(Y-heel[2:4])
 direction=s.norm(b-Y)
 f=s.norm((.826-.17*h.p.k)*ray+(.174+.17*h.p.k)*direction)
 path.cubicTo(*(b-f*(17.3-1.3*h.p.k)),*(Y-tangent*(17.1-2.65*h.p.k)),*Y)
 path.cubicTo(*h.thumb[0][2])
 path.lineTo(*y)
 for j,k in [(3,.64),(2,.693),(1,.726),(0,.24)]:path.lineTo(*lerp(h.F[j,0],h.F[j,1],k))
 path.lineTo(*x)
 path.cubicTo(*(np.asarray(x)-first*29.),*(a-ray*36.),*a)
 path.close()
 for j,(a,b) in enumerate([*h.edges,h.thumb]):
  if j==4:a=[a[1][-2:]]+a[2:];b=b[:-1]
  path=sk.Op(path,shape(*(a+b[1:]+[()])),sk.PathOp.kUnion_PathOp)
 # Once the two knuckles overlap, the original tangent web is fully
 # internal. Drop it before the two tangents can become parallel.
 if h.p.k<.51 and s.pick==91:path=sk.Op(path,s.turnweb(h),sk.PathOp.kUnion_PathOp)
 # Keep the outer contour only, excluding holes between proximal joints.
 return largest(path)


def largest(path):
 # Union can enclose a pinhole when two fingers become nearly edge-on.
 pool=[]
 for op,v in path:
  if op==sk.Path.kMove_Verb:
   out=sk.Path();out.moveTo(v[0])
  elif op==sk.Path.kLine_Verb:out.lineTo(v[-1])
  elif op==sk.Path.kQuad_Verb:out.quadTo(*v[1:])
  elif op==sk.Path.kCubic_Verb:out.cubicTo(*v[1:])
  elif op==sk.Path.kClose_Verb:
   out.close();pool.append(out)
 return max(pool,key=lambda x:x.getBounds().width()*x.getBounds().height())

def shade(v,h,low,path):
 p=h.p
 k=p.k
 with v.at():
  v.clipshape(path)
  if k<1.:
   under=i.sweep(v,p)[1]
   root=zv(turn(p.a)*complex(3.8,-6.1))
   elbow=np.asarray(under[2][-2:])
   wrist=h.o+zv(turn(p.c)*complex(-11.,17.))
   tangent=zv(turn(.5*(p.a+p.b)+46.))
   v.curve([tuple(wrist),s.cubic(wrist+zv(turn(p.c+39.))*53.,elbow+root-tangent*31.,elbow+root),
     s.cubic(elbow+root+tangent*37.,np.asarray(under[3][2:4])+1.7*root,np.asarray(under[3][-2:])+1.9*root),
     (369.,501.),(114.,357.),()],0xffee965d,a=.214*(1.-k))
  # Reflected light in the lower contour follows the elbow.
  if k>.0:
   dc=np.array([.38,.49,.91,1.,1.,1.,1.,1.,1.,1.,1.,1.,1.])*(3.-6.1j)
   shade=shape(*drawpath(low+dc))
   edge=low-dc*.57
   shade.lineTo(*i.xy(edge[-1]))
   add(shade,edge[::-1])
   shade.close()
   v.path(shade,0xffee965d,0,.237*k)
  v.curve([(352.,278.),(389.+18.*k,348.,329.+9.*k,395.+26.*k,311.-3.*k,411.+68.*k),
           (408.,472.+41.*k),(456.,346.),()],0xffd87651,a=.212)
  v.curve([(382.,323.),(401.,349.+12.*k,376.,413.+22.*k,348.,429.+34.*k),
           (416.,469.+12.*k),(449.,365.),()],0xffd38151,a=.284)


def digits(v,h,path):
 k=h.p.k
 for j in (3,2,1,0):
  a,b=h.edges[j]
  v.curve(a+b[1:]+[()],C)
  if j==3:continue
  u=np.asarray(a[0]);q=np.asarray(a[1][-2:])
  if j==0 and k<=0.:continue
  if j==1 and k<1.:
   r=h.thumb[1][0];z=np.array(a[2][-2:]);d=s.norm(z-a[2][2:4]);bdir=s.norm(r-z)
   v.curve([r,s.cubic(np.array(r)-bdir*3.2,z-d*5.,z)]+a[3:]+b[1:3],N,3.03,1.-k)
  if j==1 and k<=0.:continue
  if j==2:s.taper(v,lerp(u,q,.494),a[1][2:4],q,1.49)
  if j==0:
   v.curve([tuple(q)]+a[2:]+b[1:3],N,3.03,k)
  else:
   v.curve([tuple(q)]+a[2:]+b[1:3],N,3.04,1. if j==2 else k)
 a,b=h.thumb
 with v.at():
  v.clipshape(path)
  with v.at(-1.06,3.25):v.curve([a[1][-2:]]+a[2:]+b[1:5]+[()],0xffee8c63,a=.37)
  v.curve(a+b[1:]+[()],C)
 v.curve([a[2][-2:]]+a[3:]+b[1:4],N,3.34)
 s.taper(v,lerp(np.asarray(a[1][2:4]),np.asarray(a[2][-2:]),-.39),a[1][2:4],a[2][-2:],1.6)
 s.taper(v,lerp(np.array(b[5][-2:]),np.array(b[4][-2:]),.319),b[4][:2],b[3][-2:],1.58)
 v.path(path,N,3.99)
 if h.p.creasing>.001:
  H,F=h.p.crease
  k=h.p.creasing
  v.curve([i.xy(H+1.83j*F),i.stamp(H+F*(5.+1.4j),H+F*(13.-1.55j),H+F*(17.2-2.j)),
            i.stamp(H+F*(13.-3.2j),H+F*(4.-1.77j),H-1.83j*F),()],N,a=k)


def aperture():
 # The original matte at the shirt edge. Extend only below the arm,
 # keeping the bent elbow whole as it drops past the sleeve hem.
 return shape((-299,-300),(389,-300),(389,317),
              (392,322,393,326,394,331),(397.5,343,398.3,372,388.6,401),
              (384,418,375,440,372,447),(368,451),(358,655),(-299,655),())


def draw(v,p):
 q=Arm(v.t,p,RELEASE)
 h=grip(v.t,q,RELEASE)
 s.cuff(v)
 if q.k>0.:
  v.curve([(364.,356.),(365.,336.,368.,322.,380.,317.),(390.,315.,398.,337.,397.,355.),(396.,384.,382.,429.,373.,451.),(366.,442.,358.,384.,364.,356.),()],0xff162644,a=q.k)
  v.curve([(362.,363.),(362.,331.,373.,313.,382.,314.),(389.,315.,396.,334.,397.,350.),(391.,337.,382.,338.,377.,342.),(372.,346.,367.,354.,362.,363.),()],0xff334769,a=q.roll*.73)
 with v.at():
  v.clipshape(aperture())
  upper,low=bone(q)
  path=outline(h,upper,low)
  v.path(path,C)
  shade(v,h,low,path)
  digits(v,h,path)
  return path


def install():
 original=i.draw
 if getattr(original,'_release224',False):return

 @wraps(original)
 def release(v,p):
  if START<v.t<STOP:return draw(v,p)
  return original(v,p)

 release._release224=True
 i.draw=release
