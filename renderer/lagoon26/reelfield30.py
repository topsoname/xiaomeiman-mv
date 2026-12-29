"""A perforated ribbon in perspective. Printed frames carry their existing
photographs as UVs. Order and pitch stay exactly in sync with the gate."""
from paper import *
from rp_tint import gradient,field
import kinetograph27 as s
import rp_gate as g
import arching30 as a
import prints
from functools import lru_cache
from dataclasses import dataclass
WIDTH=762.
LO=88.114
HI=91.213
card=a.tests[1]
def displacement(u):return s.film(u)[0]
class Sheet:
 def __init__(self,t):
  self.time=t
  self.frame=a.knobs(t,card,displacement,s.speed)
  self.s=s.film(t)[1]
  self.b=a.press(t)
 def grid(self,x):return a.flat(x,self.frame,card)
 def profile(self,x):return a.stock(x,*self.frame,card)
 def xy(self,x,y):return a.point(x,y,self.frame,card)
 def edge(self,x,y):
  k,l=self.xy(np.asarray(x),y)
  return np.column_stack((k,l))
 def band(self,x0,x1,y0,y1,step=36.):
  x=np.linspace(x0,x1,round(max(2,(x1-x0)/step))+1)
  X,Y,M=self.grid(x)
  out=polygon(np.vstack((np.column_stack((X,Y+y0*M)),np.column_stack((X,Y+y1*M))[::-1])).tolist())
  out.close()
  return out
 def window(self,x):
  # Match the 4-unit radius of the frame line on the pressure plate.
  w=368.5;r=4.;k=r*.55228475
  def go(a,b):return self.xy(x+a,b)
  p=sk.Path()
  p.moveTo(*go(-w+r,-w))
  for i in np.linspace(x-w+r,x+w-r,39)[1:]:p.lineTo(*self.xy(i,-w))
  p.cubicTo(*go(w-r+k,-w),*go(w,-w+r-k),*go(w,-w+r))
  p.lineTo(*go(w,w-r))
  p.cubicTo(*go(w,w-r+k),*go(w-r+k,w),*go(w-r,w))
  for i in np.linspace(x+w-r,x-w+r,39)[1:]:p.lineTo(*self.xy(i,w))
  p.cubicTo(*go(-w+r-k,w),*go(-w,w-r+k),*go(-w,w-r))
  p.lineTo(*go(-w,-w+r))
  p.cubicTo(*go(-w,-w+r-k),*go(-w+r-k,-w),*go(-w+r,-w))
  p.close()
  return p
 def trace(self,v,x0,x1,y,color,w,alpha):
  if alpha<=.002:return
  x=np.linspace(x0,x1,round(max(2.,(x1-x0)/38.))+1)
  v.poly(self.edge(x,y).tolist(),color,w,alpha)
def lightcast(v,f,t):
 k=S(t,91.556,91.24)*S(t,87.967,88.249)
 if k<=.001:return
 x=np.linspace(-2460.,2460.,114)
 X,Y,W=f.grid(x)
 for j in (-1,1):
  amp=(.198 if j<0 else .181)*k
  depth=66.+(37.*card.lip*f.b)*(1.-np.exp(-((abs(x)/807.)**2)))
  core=(Y+j*W*471.)
  a0=P if j<0 else N
  # Straight segments of the back projection. Vertex colours give
  # the line of shade a decreasing density towards the broad penumbra.
  m=0
  for q,w,g0,g1 in ((0.,.18,1.,.66),(.18,.55,.66,.247),(.55,1.,.247,0.)):
   y1=core+j*depth*q;y2=core+j*depth*w
   pos=np.empty((len(X),2,2));pos[:,:,0]=X[:,None]
   pos[:,0,1]=y1;pos[:,1,1]=y2
   colors=[op(a0,g0*amp),op(a0,g1*amp)]*len(X)
   vv=sk.Vertices.MakeCopy(sk.Vertices.kTriangleStrip_VertexMode,list(map(tuple,pos.reshape(-1,2).tolist())),None,colors)
   v.c.drawVertices(vv,pm(WH))
def sprockets(v,f,t,offset):
 h=S(t,91.175,91.584)
 z=1.-h
 k=S(t,87.795,88.053)
 lamp=k*(1.-S(h,.405,.981))
 alpha=1.-S(h,.189,.911)
 rim=alpha*k
 shade=mix(C,g.border(v,t),.36)
 dim=(1.-s.SHADE*(.2+.8*S(s.speed(t),1.,22.))*S(t,87.749,88.021)*S(t,91.474,91.145))
 step=WIDTH/s.RINGS
 v.path(f.band(-2460.,2460.,-472.,472.),mix(N,C,S(t,91.182,91.566)))
 start=floor(offset*s.RINGS-2420./step);end=ceil(offset*s.RINGS+2420./step)
 xs=step*(np.arange(start,end+1)+s.ANCHOR)-WIDTH*offset
 X,Y,W=f.grid(xs)
 ds=1.
 X2,Y2,W2=f.grid(xs+ds)
 for j in (-1,1):
  y=j*(423.-28.*h)
  lip=f.band(-2460.,2460.,y-51.5*z,y+51.5*z)
  v.path(lip,N,0.,alpha)
  if rim>.002:
   gradient(v,(-1008.,y),(1008.,y),[op(J,0.),op(J,rim*.134),op(J,rim*.205),op(J,rim*.033),op(J,0.)],
      [.0,.34,.466,.714,1.],lip)
   f.trace(v,-2440.,2440.,y+j*43.*z,L,3.45,.207*rim)
  for xx,up,mag,d,dy,sc0,xc in zip(X,Y,W,X2-X,Y2-Y,W2-W,xs):
   if abs(xx)*f.s>1050.:continue
   heat=1.-S(abs(xc),268.,1063.);outer=S(abs(xc),337.,1433.)
   intensity=1.-s.EDGE*outer*lamp
   pp=sk.Matrix.MakeAll(d,0.,xx,dy+y*sc0,mag,up+mag*y,.0,.0,1.)
   with v.at():
    v.c.concat(pp)
    if rim>.001:v.sq(0.,1.1,s.WIDTH+2.,34.*z,0xff09122e,5.*z,rim*.899)
    v.sq(0.,.0,s.WIDTH,29.*z,mix(shade,Xshine,.117*heat),4.*z,dim*intensity*(1.-S(h,.517,.924)))
Xshine=X
@lru_cache(16)
def tile(nx,ny):
 # UV coordinates extend beyond the exposed image for edge clamping.
 ux=np.linspace(-367.,367.,nx)
 uy=np.linspace(-367.,367.,ny)
 uv=(np.stack(np.meshgrid(ux,uy,indexing='xy'),axis=-1).reshape(-1,2)+360.)/720.
 indices=[]
 for row in range(ny-1):
  for col in range(nx-1):
   a=nx*row+col;b=a+nx
   indices.extend((a,a+1,b+1,b+1,b,a))
 return ux,uy,uv,indices
@lru_cache(128)
def material(i,w,h):
 image=prints.print_tile(i,w,h)
 shader=image.makeShader(sk.TileMode.kClamp,sk.TileMode.kClamp,sampler('best'))
 paint=sk.Paint(AntiAlias=True)
 paint.setShader(shader)
 return image,paint
@lru_cache(48)
def tcoords(nx,ny,x,y):
 return list(map(tuple,(tile(nx,ny)[2]*[x,y]).tolist()))
def dye(v,f,i,t,x):
 nx,ny=29,11
 ux,uy,uv,idx=tile(nx,ny)
 X,Y,M=f.grid(x+ux)
 xy=np.empty((ny,nx,2));xy[:,:,0]=X[None,:];xy[:,:,1]=Y[None,:]+uy[:,None]*M[None,:]
 edge=f.band(x-360.,x+360.,-360.,360.,23.)
 p=v.c.getTotalMatrix().get9();pitch=720.*1.419*hypot(p[0],p[3])
 def dim(q):return min(1800,max(48,round(pitch*q/12.)*12))
 w,h=dim((X[-1]-X[0])/734.),dim(M.mean())
 img,pnt=material(i%6,w,h)
 mesh=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,list(map(tuple,xy.reshape(-1,2).tolist())),tcoords(nx,ny,w,h),None,idx)
 with v.at():
  v.clipshape(edge)
  v.c.drawVertices(mesh,pnt)
 return edge
def lantern(v,f,i,t,p,x,edge):
 d=abs(i-p)
 k=S(t,87.601,87.904)*(1.-S(t,91.035,91.274))
 if k<=.001:return
 still=S(d,.2,1.14)
 if active>=25:
  still*=1.-getattr(f,'spill',.156)*f.b*S(d,.27,.91)
 with v.at():
  v.clipshape(edge)
  gradient(v,(-1723.,0.),(1723.,0.),[op(N,j*k)for j in(.53,.262,.078,.0,.0,.078,.262,.53)],
        [.0,.216,.367,.392,.608,.633,.784,1.])
  v.all(N,still*.349*k)
  if abs(x)<959.:
   field(v,-209.,-318.,495.,277.,C,.09*k)
   field(v,-196.,322.,436.,100.,P,.09*k)
  if s.speed(t)>3.:
   v.all(N,s.LAMP*S(s.speed(t),3.,29.)*S(t,91.274,91.035))
 r=1.-S(d,.13,.594)
 if r>0.:v.path(f.window(x),C,4.8,k*r*.94*S(t,87.942,88.135))
 if d<.75:
  u=(1.-S(d,.03,.63))*S(t,87.953,88.256)*S(t,91.251,90.964)
  gradient(v,(-341.,0.),(334.,0.),[op(P,0.),op(P,u*s.HINGE),op(C,0.)],[0.,.46,1.],
    f.band(x-365.,x+365.,-370.,-365.))
def show(v,f,t,p,scl):
 for i in range(floor(p-3.72),ceil(p+3.72)+1):
  x=WIDTH*(i-p)
  if abs(x)>2700.:continue
  if abs(f.grid(x-360.*(1. if x>=0. else -1.))[0])*scl>1030.:continue
  if abs(x)<card.rail-374.:
   with v.at(x,.0):
    g.roll.image(v,t,i,.0)
    g.light(v,t,i,p)
  else:
   edge=dye(v,f,i,t,x)
   lantern(v,f,i,t,p,x,edge)
  strength=1.-S(t,90.958,91.229)
  if strength>.001:
   v.poly([f.xy(x+xx,y)for xx,y in [(-342.,376.),(-327.,383.),(-342.,391.)]],R,0.,strength)
   f.trace(v,x-308.,x+312.,383.,C,1.76,.49*strength)
def catches(v,f,t):
 if f.b<.001 or card.gloss==.0:return
 for j in [-1,1]:
  x,y,z=f.grid(j*944.)
  lip=f.band(-2450.,2450.,-474.,474.)
  opacity=card.gloss*f.b
  gradient(v,(x-j*426.,y+79.),(x+j*299.,y-46.),
   [op(C,0.),op(X,.03*opacity),op(C,.14*opacity),op(C,.04*opacity),op(L,.065*opacity),op(L,.0)],
      [.0,.27,.49,.59,.76,1.],lip)
   # The blue stock catches the long striplight along the edge facing it.
  for a0 in (-1,1):
   q=f.band(-2450.,2450.,470.*a0,474.*a0)
   gradient(v,(x-j*399.,0.),(x+j*507.,0.),[op(J,0.),op(L,.547*card.silver*f.b),op(C,.803*card.silver*f.b),op(J,0.)],
     [0.,.289,.519,1.],q)
def daylight(v,f,t):
 if f.b<=.001:return
 # The normal varies only along the length of each unbroken rail.
 # Project the long diffuser onto both shoulders and catch it at the lip.
 # The centre frame and its caption stay clear.
 strength=card.light*(.31+.69*S(s.speed(t),.0,27.))
 shape=f.band(-2455.,2455.,-474.,474.)
 for side in (-1.,1.):
  xs=np.linspace(594.,1555.,65)*side
  X,Z,n,h=f.profile(xs)
  direction=np.arctan2(-n,h)
  eye=np.arctan2(-X,card.focal-Z)
  # Specular locus for two angled softboxes in front of the gate.
  bounce=(2.*direction-eye)*side
  beam=(.649 if side<0 else .787)+(.052 if side<0 else -.061)*sin((t-88.4)*1.262)
  c0=np.interp(beam,bounce,np.abs(xs))
  xx,Y,z=f.grid(c0*side)
  q=(1.-S(abs(xx),1217.,1673.))*f.b
  if q<=.002:continue
  far=abs(xx)
  opacity=q*card.gloss*(.932 if side<0 else .752)*getattr(f,'glass',1.)
  tint=L if side>0 else Xshine
  # Two broad edges of the softbox and a shorter reflected notch.
  gradient(v,(xx-312.,-81.),(xx+384.,95.),[op(C,0.),op(C,.024*opacity),op(C,.076*opacity),
          op(tint,.159*opacity),op(C,.033*opacity),op(L,0.)],[0.,.194,.337,.403,.69,1.],shape)
  gradient(v,(xx-153.,-41.),(xx+174.,46.),[op(C,0.),op(C,.083*opacity),op(C,.024*opacity),op(C,0.)],
          [0.,.277,.308,1.],shape)
  for j in (-1,1):
   lip=j*(473.12 if j<0 else 473.)
   g=card.silver*q*(.88 if side==-j else .59)
   a1=j*(453.-.25*abs(side-1.))
   plate=f.band(-2450.,2450.,j*470.,j*474.)
   gradient(v,(xx-461.,0.),(xx+399.,0.),[op(L,0.),op(L,.341*g),op(C,.894*g),op(L,.731*g),op(L,0.)],
             [0.,.19,.518,.58,1.],plate)
   if j*side>0:continue
   # Blue return reflected by the dark tongue between perforations.
   xp=xx-j*239.
   band=f.band(-2450.,2450.,j*404.,j*471.9)
   gradient(v,(xp-378.,0.),(xp+407.,0.),[op(U,0.),op(J,.061*g),op(J,.216*g),op(U,.116*g),op(U,.0)],
            [0.,.3,.51,.63,1.],band)
 # A warm oblique return from the fixed aperture. It stays outside the picture.
 lamp=strength*f.b
 for j in (-1,1):
  lower=(j==1)
  l=t-88.21
  clip=f.band(-1254.,1254.,464.*j,j*474.)
  speed=s.speed(t)
  c=-211.-126.*j+219.*sin(l*2.56)
  gradient(v,(c-454.,0.),(c+534.,0.),[op(P,.0),op(Xshine,.11*lamp),op(C,.295*lamp),op(P,.137*lamp),op(P,.0)],
        [0.,.282,.492,.731,1.],clip)
def guide(v,f,t):
 opacity=S(t,88.026,88.356)*(1.-S(t,90.914,91.194))
 if opacity<=0:return
 for j in [-1,1]:
  f.trace(v,-2455.,2455.,j*501.,N,3.,opacity)
  r=22.+sum(7.*event(t,t0-.08,.242)for t0 in g.roll.FILM_GATE)
  v.poly([(-r,j*(542.+1.66*r)),(0.,j*541.),(r,j*(542.+1.66*r))],R,0.,opacity)
active=0
def strip(v,t):
 if not active or not LO<t<HI:return g.strip(v,t)
 p,scl,r,y=s.film(t)
 f=construct(t)
 if hasattr(f,'lens'):p,scl,r,y=f.lens
 # Cross only the flat, coincident surfaces as we clear the aperture lip.
 ready=S(t,LO,LO+.031)*S(t,HI,HI-.042)
 if ready<1.:
  g.strip(v,t)
  if ready<=.002:return
  v.c.saveLayer(None,pm(WH,ready))
  g.roll.sky(v,t)
 with v.at(960.,y,scl,r):
  lightcast(v,f,t)
  sprockets(v,f,t,p)
  show(v,f,t,p,scl)
  if active>=17:daylight(v,f,t)
  else:catches(v,f,t)
  if hasattr(f,'shimmer'):f.shimmer(v)
  guide(v,f,t)
 if ready<1.:v.c.restore()
def test(k,base=Sheet):
 global card,active,construct
 active=k;card=a.tests[k]
 construct=base;g.roll.filmgate=strip if k else g.strip
def install():test(1)
