"""Ink the projected hand. Fingers share a palm, but the four nail
planes and the sweeping thumb have different depth and timing."""
from suncurve import *
import cv2
SKIN=0xfffff1e0
INK=0xff162646
WARM=0xfff4ceba
def pairwise(x,y,z):return (*xy(x),*xy(y),*xy(z))
def direction(z):return z/max(.00001,abs(z))
def dot(a,b):return (a.conjugate()*b).real
def aim3(x,y,z,w):
 d0=direction(y-x);d1=direction(z-y);d2=direction(w-z)
 return np.array([d0,direction(.43*d0+.57*d1),direction(.476*d1+.524*d2),d2])
def smooth4(a,b,c,d,h=.355):
 u=aim3(a,b,c,d)
 return [pairwise(a+abs(b-a)*h*u[0],b-abs(b-a)*.308*u[1],b),
  pairwise(b+abs(c-b)*.302*u[1],c-abs(c-b)*.381*u[2],c),
  pairwise(c+abs(d-c)*.268*u[2],d-abs(d-c)*.435*u[3],d)]
def wet(v,p,q,r,w,col=INK,a=1.):
 h=direction(r-p)*1.j*w
 u=lerp(p,q,.65);k=lerp(q,r,.35)
 v.curve([xy(p),pairwise(u+.15*h,k+.31*h,r),pairwise(k-.97*h,u-1.17*h,p)],col,0.,a)
def roundhull(q,step=.397):
 pts=np.stack((q.real,q.imag),axis=-1).astype(np.float32)
 v=cv2.convexHull(pts).reshape(-1,2)
 f=sk.Path()
 l=(np.roll(v,1,axis=0)+v)*.5
 f.moveTo(*l[0].tolist())
 for i,x in enumerate(v):
  y=l[i+1] if i+1<len(v)else l[0]
  f.quadTo(*x.tolist(),*y.tolist())
 f.close()
 return f
# Radii across each joint. Near the knuckle a finger disappears into
# the plane of the hand. Its line starts slightly farther along.
sizes=np.array([[19.5,14.42,11.63,9.41],[12.8,10.5,9.55,8.1],[13.,10.8,9.83,8.37],
 [12.36,10.28,9.1,7.93],[11.68,9.1,7.9,6.75]])
PHI=tau*np.arange(20)/20
class Phalanx:
 def __init__(self,pos,i,a):
  self.i=i
  self.arm=a
  self.raw=pos
  q=self.points=camera(pos)
  self.z=z=pos[:,2].mean()
  r=sizes[i]*FOCUS/(FOCUS-pos[:,2])
  self.r=r
  x,y,b,d=q
  nx=aim3(*q)
  side=a.s*1.j*nx
  self.axis=nx
  self.side=side
  # The pad side bulges at the first knuckle. Keep a definite flat
  # plane along the fingernail even in the smallest projected hand.
  A=self.high=q+r*side*np.array([1.,1.,1.,.965])
  B=self.low=q-r*side*np.array([1.,1.042,1.036,1.])
  h=side[-1];n=nx[-1];rad=r[-1]
  tip=self.tip=d+(1.025*n-.067*h)*rad
  self.edgetip=[pairwise(A[-1]+n*.748*rad,tip+.59*rad*h,tip),
                pairwise(tip-.504*h*rad,B[-1]+n*.796*rad,B[-1])]
  self.front=[xy(A[0]),*smooth4(*A),*self.edgetip,*smooth4(*B[::-1]),pairwise(B[0]-.927*r[0]*nx[0],A[0]-.96*r[0]*nx[0],A[0])]
  self.path=shape(*self.front,())
 def lip(self,v):
  q=self.points
  if self.i==0:return
  w=self.arm
  # A line at the turn of the tip, seen only on the dorsal side.
  strength=1.-S(w.palm[2],-.76,-.23)
  strength*=S(abs(q[-1]-q[-2]),6.2,14.9)
  if strength<=.0:return
  n=self.axis[-1];h=self.side[-1];r=self.r[-1]
  anchor=self.tip-.49*r*n+.22*h*r
  end=q[-1]-1.12*n*r-.31*r*h
  wet(v,end,anchor-.063*h*r,anchor,1.07,INK,.63*strength)
 def line(self,v):
  a=self.arm;i=self.i
  A=self.high;B=self.low
  f=S(a.t,205.3,206.18)
  t=(.133+.058*f)if i else .577
  k=lerp(A[0],A[1],t+(.32*f if i==1 else .0))
  j=lerp(B[0],B[1],t)
  p=[xy(k),*smooth4(k,*A[1:]),*self.edgetip,*smooth4(*B[1:][::-1],j)]
  v.path(self.path,SKIN)
  brush=1.19
  v.curve(p,INK,brush*2.)
  # Thin continuation, identical tangent on the inside of each web space.
  for H,root in [(A,k),(B,j)]:
   if i==1 and H is A and f>.756:continue
   r=direction(H[1]-H[0])
   p=root-10.3*r
   v.curve([xy(p),pairwise(p+.39*(root-p),root-4.11*r+brush*r*1.11j,root+1.18j*r),
    xy(root-1.18j*r),pairwise(root-5.46*r-1.21j*r,p+2.3*r,p)],INK)
def palm(a,f):
 u=a.local(a.long);v=a.local(a.rad);n=a.local(a.palm)
 # An arched cross section, not a rectangular paddle. The thumb pad
 # protrudes slightly farther towards the wrist as it curls inwards.
 rings=[]
 for dist,width,height,ym,zm in [(-3.,24.,18.,.0,0.),(16.,30.,17.4,.4,.4),
     (42.,37.,17.,.7,.2),(63.,41.,14.62,.25,1.08),(78.,36.83,13.79,3.3,.62)]:
  xx=a.at(dist,ym,zm)
  ring=xx+np.outer(np.cos(PHI)*width,v)+np.outer(np.sin(PHI)*height,n)
  rings.append(camera(ring))
 for i in range(1,5):
  r=f[i].r
  pts=f[i].points
  root=lerp(pts[0],pts[1],.219 if i in (2,3)else .12)
  rings.append(root+(r[0]*.96)*np.exp(1.j*PHI))
 rings.append(lerp(f[0].points[0],f[0].points[1],.567)+np.exp(1.j*PHI)*f[0].r[1]*1.05)
 return roundhull(np.concatenate(rings))
def web(f):
 thumb,index=f[:2]
 # Inside of the two axes. Do not assume that the thumb stays on
 # one side of the index all the way through a turn of the palm.
 x=lerp(thumb.points[1],thumb.points[2],.74)
 y=lerp(index.points[0],index.points[1],.39)
 t=direction(thumb.points[2]-thumb.points[1])
 n=direction(index.points[1]-index.points[0])
 s=1.j*t
 h=1.j*n
 b=dot(y-x,s)
 j=dot(x-y,h)
 p=x+s*np.clip(b,-11.7,11.7)
 q=y+h*np.clip(j,-10.94,10.94)
 return shape(xy(p),pairwise(p-t*23.3,q-n*27.9,q),
        xy(y),xy(index.points[0]),xy(thumb.points[0]),xy(x),())
def forearm(a):
 E=a.elbow;W=a.wrist
 e=camera(E);w=camera(W)
 u=direction(w-e)
 d=1.j*u*a.s
 # Soft taper at the elbow, strong at the middle, sinuous at the radius.
 q=FOCUS/(FOCUS-E[2]);k=FOCUS/(FOCUS-W[2])
 p0=e+d*37.*q
 p1=w+d*23.71*k
 p2=w-d*24.1*k
 p3=e-d*39.*q
 D=w-e
 g=abs(D)
 M=a.at(17.,.0,.0)
 b=camera(M)
 n=direction(b-w)
 l=lerp(d,n*1.j*a.s,.532)
 # Carry the tangency a little way into the base of the palm.
 x=b+l*21.4*k;y=b-l*22.2*k
 z=e-u*40.2*q
 return shape(xy(p0),pairwise(p0+.338*D+d*11.*q,p1-.263*D+.21*d*k,p1),
        pairwise(p1+.31*(b-w),x-4.8*n,x),xy(y),
        pairwise(y-5.7*n,p2+.37*(b-w),p2),
        pairwise(p2-.49*D-1.1*d*k,p3+.286*D-13.75*d*q,p3),
        pairwise(p3-25.*u*q,z-18.25*d*q,z),pairwise(z+22.6*d*q,p0-23.*u*q,p0),())
def upper(a):
 A,E=map(camera,(a.root,a.elbow))
 q=FOCUS/(FOCUS-a.elbow[2])
 u=direction(E-A)
 d=a.s*u*1j
 e=lerp(A,E,.33)
 r=E+d*39.*q;l=E-d*39.*q;b=E+u*38.3*q
 a0=e+d*55.;a1=e-d*55.
 return shape(xy(a0),pairwise(a0+.34*(E-e)-d*4.6,r-.346*(E-e)+d*1.,r),
        pairwise(r+22.*u*q,b+d*19.83*q,b),pairwise(b-d*20.66*q,l+u*24.*q,l),
        pairwise(l-.38*(E-e)+d*3.,a1+.44*(E-e)+d*2.,a1),())
class Drawing:
 def __init__(self,a):
  self.a=a
  self.d=[Phalanx(p,i,a)for i,p in enumerate(a.fingers())]
  self.back=palm(a,self.d)
  self.fore=forearm(a)
  self.upper=upper(a)
 def interlock(self,v):
  a=self.a
  e=camera(a.elbow)
  w=camera(a.wrist)
  u=direction(w-e)
  d=abs(w-e)
  # Suppress the internal stroke where the two arm cylinders meet.
  # Reveal it as soon as the projected palm passes over the upper arm.
  x=e+u*(min(34.,.27*d))
  t=abs(dot(direction(e-camera(a.root)),u))
  line=1.j*u
  e0=x+643.*line
  with v.at():
   v.clipshape(self.upper)
   v.clipshape(polygon([xy(z)for z in (e0,e0+610.*u,e0+610.*u-1286.*line,e0-1286.*line)]))
   for p in self.pieces:v.path(p,INK,4.84)
   for p in self.pieces:v.path(p,SKIN)
 def outside(self,v):
  self.pieces=[self.fore,self.back,web(self.d),*[d.path for d in self.d]]
  for p in [self.upper,*self.pieces]:v.path(p,INK,4.91)
  for p in [self.upper,*self.pieces]:v.path(p,SKIN)
 def ink(self,v):
  a=self.a
  # At the opening beat the thenar crease lives on the palm, below
  # every tracing of the little finger. It has no crossing at the tip.
  alpha=S(a.t,206.088,206.757)
  if alpha:
   p,q,r=[camera(a.at(*i))for i in ((22.,14.3,7.),(47.,22.,12.),(75.,2.,13.))]
   with v.at():
    v.clipshape(self.back)
    wet(v,p,q,r,2.29,INK,alpha)
  for d in self.d[1:]:
   d.line(v)
   d.lip(v)
 def near(self,v):
  self.outside(v)
  self.interlock(v)
  self.ink(v)
def hands(v,g,c=normal):
 for s in (-1,1):Drawing(Arm(g,s,c)).near(v)
