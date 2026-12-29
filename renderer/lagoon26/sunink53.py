"""Find long, directional front faces in the simulated morning bay.
The illustration stays flat ink. No shaded materials are copied into the film."""
import sys,math
from copy import copy
from pathlib import Path
from functools import lru_cache
import numpy as np,cv2
from paper import S,sk,pm
import dawnwater
home=Path(__file__).resolve().parent
import contourpy,hashlib
def ramp(x,a,b):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3.-2.*t)
@lru_cache(1)
def water():
 """Reassemble the 252 simulated surfaces, preserving every float32 value."""
 a=np.empty((252,153,257,3),dtype=np.float32)
 begin=879
 for part in range(4):
  lo=63*part
  path=home/'blender'/f'HazeQuay01-{part}.npz'
  with np.load(path,allow_pickle=False)as z:
   assert np.array_equal(z['F'],np.arange(begin+lo,begin+lo+63))
   a[lo:lo+63]=z['Q']
   if part==0:
    x,y,dx=z['X'],z['Y'],float(z['step'])
   else:
    assert np.array_equal(x,z['X']) and np.array_equal(y,z['Y']) and dx==z['step']
 assert hashlib.sha256(a.data).hexdigest()=='9ea67edabbac86b021a32d778db55fd92a2cce5105c4639e1ca9a88ed64aeccd'
 return a,x[None,:],y[:,None],dx,begin
def field_at(q):
 a,x,y,step,begin=water()
 f=q.t*60.-begin
 j=int(f)
 assert 1<=j<len(a)-2
 # Cardinal interpolation before projection keeps the arc smooth even when
 # the exposure straddles the frame boundary.
 v=f-j
 b,c,d,e=a[j-1],a[j],a[j+1],a[j+2]
 u=c+.5*v*((d-b)+v*((2.*b-5.*c+4.*d-e)+v*(-b+3.*c-3.*d+e)))
 return u,x,y,step,.23077825
def clear(v,x,y,field,level,ink,weight):
 if weight<.001:return
 z=contourpy.contour_generator(x,y,field,quad_as_tri=False,line_type='Separate',corner_mask=False)
 path=sk.Path()
 for pts in z.lines(level):
  if len(pts)<3:continue
  lo=pts.min(axis=0);hi=pts.max(axis=0)
  if hi[0]<=0. or lo[0]>=1920. or lo[1]>=1082.:continue
  path.addPoly(list(map(tuple,pts.tolist())),True)
 v.c.drawPath(path,pm(ink,weight))
def draw(v,q,k):
 m,x,y,dx,amp=field_at(q)
 soft,width,scale,ink,foam,rise=(.713,4.2,.828,.813,.98,.931)
 def blur(a,w):return cv2.GaussianBlur(a,(0,0),w/dx,sigmaY=(w*.542)/dx,borderType=cv2.BORDER_REFLECT_101)
 m=blur(m,soft)
 x0=x+m[:,:,0]*scale
 z0=y+m[:,:,1]*scale
 h=m[:,:,2]*1.
 co,si=math.cos(q.d),math.sin(q.d)
 z=z0*co-x0*si
 x=x0*co+z0*si
 H=q.eye-h*scale
 proj=q.f/(q.c*z-q.s*H)
 xx=960.+x*proj;yy=540.+proj*(q.s*z+q.c*H)
 g,u=np.gradient(h*scale,dx)
 # Deformed normal from the evaluated wave, including horizontal orbital motion.
 zy,zx=np.gradient(z0,dx)
 xy,xx0=np.gradient(x0,dx)
 nx=zx*g-u*zy
 ny=u*xy-xx0*g
 nz=xx0*zy-zx*xy
 norm=1./np.sqrt(nx*nx+ny*ny+nz*nz)
 nx*=norm;ny*=norm;nz*=norm
 face=(h/amp)*.811
 slope=-ny/(amp*.574*scale)
 lip=np.gradient(ny,dx,axis=0)/(amp*.653*scale)
 depth=ramp(y,10.,12.)*ramp(y,37.3,23.5)
 stop=3.924*(1.-depth*ramp(x0,-26.1,-23.3)*ramp(x0,30.1,28.))
 cells=(xx,yy)
 def strip(field,level,pigment,a):
  F=field-stop
  F[0,:]=F[-1,:]=F[:,0]=F[:,-1]=-30.
  clear(v,*cells,F,level,pigment,a*k)
 blue=.71*slope+.381*face+.09*lip
 cool=.77*face-.57*slope+.09*lip
 # Ink bands follow the change in curvature. Thin the far tips of the ridges.
 cap=.72*face+.242*lip-width*(slope-.071)**2-.11*u*u
 strip(blue,.064,0xff0f429c,.19*ink)
 strip(blue,.803,0xff092e82,.185*ink)
 strip(cool,.301,0xff4885ed,.41*ink)
 strip(cool,.849,0xff81ceff,.169*ink)
 strip(cap,.862*rise,0xffc0e3ff,.38*foam)
 strip(cap,1.241*rise,0xfffff6e3,.51*foam)
 # Reflect the actual camera ray in each normal and reproject the sky.
 # The edges of the drawn sun are a soft light source in the ripples.
 dot=nx*(-x0)+ny*(-z0)+nz*H
 rx=2.*dot*nx+x0
 rz=2.*dot*ny+z0
 ry=2.*dot*nz-H
 fwd=co*rz-si*rx
 side=si*rz+co*rx
 fac=q.f/np.maximum(1.,q.c*fwd+q.s*ry)
 ax=(960.+side*fac-q.sx)/q.r
 sy=540.+(q.s*fwd-q.c*ry)*fac
 ay=(sy-q.sy)/q.r
 daylight=ramp(sy,q.h+21.,q.h-13.)
 toward=ramp(abs(xx-q.flare(yy-q.h)),208.,70.)
 lift=ramp(yy-q.h,410.,230.)
 visible=np.minimum(daylight,ramp(ax*ax+ay*ay,1.36,.37))
 show=np.sqrt(visible)*toward*lift
 sun=S((q.h-q.sy)/q.r,-.605,.113)
 glitter=.54*(.411+.589*sun)
 strip(show,.226,0xffffb770,.357*glitter)
 strip(show,.436,0xffffdda2,.512*glitter)
 strip(show,.787,0xfffff9e7,.804*glitter)
 return xx,yy,face,slope,dx,float(x0[0,0]-m[0,0,0]*scale),float(y[0,0])
class SlopeInk:
 # Small brush strokes travel with swells, but the far field is preserved.
 def __init__(self):
  import morningbay
  self.base=morningbay
  self.q=None
  self.strength,self.hide,self.glaze=.936,.231,.44
 def reset(self,q,grid=None,fade=0.):
  self.q=q;self.k=fade
  if grid is None:return
  X,Y,face,slope,self.dx,self.ox,self.oy=grid
  self.raw=np.stack((X,Y,face,slope,np.gradient(X,axis=1),np.gradient(Y,axis=1)),axis=-1)
  self.h,self.w=X.shape
  self.c=math.cos(q.d);self.s=math.sin(q.d)
 def brush(self,kind,v,x,y,w,h,c,a,*args):
  f=getattr(self.base,kind)
  q=self.q
  if q is None or self.k<.001 or abs(q.t-v.t)>1.e-6 or a<.003:return f(v,x,y,w,h,c,a,*args)
  spec=y<598.
  sy=y+q.h if spec else y
  d=sy-q.h
  if d<=155. or d>572.:return f(v,x,y,w,h,c,a,*args)
  # Inverse-project the centre onto the still plane. Convert only that
  # point to the displaced projection, retaining the drawn shape and taper.
  zy=(sy-540.)/q.f
  ray=q.eye/(q.c*zy-q.s)
  row=ray*(q.c+q.s*zy)
  col=(x-960.)*ray/q.f
  u=(col*self.c-row*self.s-self.ox)/self.dx
  r=(row*self.c+col*self.s-self.oy)/self.dx
  j,i=int(u),int(r)
  if not(1<i<self.h-2 and 1<j<self.w-2):return f(v,x,y,w,h,c,a,*args)
  z=self.raw
  du=u-j;dv=r-i
  X,Y,crest,front,bx,by=(z[i,j]*(1.-du)+z[i,j+1]*du)*(1.-dv)+(z[i+1,j]*(1.-du)+z[i+1,j+1]*du)*dv
  tilt=math.degrees(math.atan2(by,bx))
  m=self.k*S(d,165.,275.)*S(r,3.,16.)*S(r,self.h-3.,self.h-24.)*S(u,1.,23.)*S(u,self.w-2.,self.w-23.)
  if m<.000001:return f(v,x,y,w,h,c,a,*args)
  k=m*self.strength*(.799 if spec else 1.)
  x1=x+(X-x)*k
  y1=y+(Y-sy)*k
  drop=(self.glaze if spec else self.hide)
  a*=1.-m*drop
  a*=1.+m*(.23*min(max(.59*crest-.58*front,-1.),1.))
  if a<.004:return
  with v.at(x1,y1,1.,max(-8.2,min(8.2,tilt))*k):
   f(v,.0,.0,w,h,c,a,*args)
 def streak(self,*args):return self.brush('streak',*args)
 def crest(self,*args):return self.brush('crest',*args)
def fade(t):
 return S(t,14.775,15.627)*(1.-S(t,16.987,18.721))
def install():
 if getattr(dawnwater,'_sunink53',False):return
 dawnwater._sunink53=True
 old=dawnwater.bands
 brush=SlopeInk()
 dawnwater.morningbay=brush
 def bands(v,q,e):
  brush.reset(q)
  k=fade(q.t)
  if k<.001:return old(v,q,e)
  view=copy(v)
  def ink(path,c,sw=.0,a=1.):
   if c in (0xff1949ad,0xffb8dbff):
    y=path.getBounds().centerY()-q.h
    a*=1.-k*.94*S(y,158.,255.)
   v.path(path,c,sw,a)
  view.path=ink
  old(view,q,e)
  brush.reset(q,draw(v,q,k),k)
 dawnwater.bands=bands
