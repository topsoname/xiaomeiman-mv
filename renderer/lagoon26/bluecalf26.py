"""A curl of spun sugar becomes the white shoulder of a flying calf.
The highlight on the crown uses the same two meridians as the change
of contour. The little star and its reflection live on the skin.
"""
from paper import *
import sugarloft as syrup,wx_candy as candy,kitecalf as air,littlebreath as breath,kitewake as string
from voyage_whale import beta,bounded,pathxy,transverse
from sugarloft import contour,dorsal,tuft,phase,xy,shift,cotton,blend
from softstop26 import e
from relay import pool,ray,tint
from nightquay import wall
import skyport
import numpy as np

def coating(t):return 1.-S(t,39.142,39.431)
def lamp(v):
 if not 38.742<=v.t<39.124:return previous(v)
 angle=cotton.ANGLE(v.t);s=cotton.SQUISH(v.t)
 a=coating(v.t)
 with v.at(1013.5,644.5,1.,angle):
  v.line(-12.16,60.,30.71,-151.5,N,22.7)
  v.line(-12.16,60.,30.71,-151.5,cotton.FROST,14.25)
  v.c.translate(-1013.5,-644.5)
  with v.at(1064.,420.,1.-.014*s,0.,1.+.024*s):
   v.c.translate(-1064.,-420.)
   field=cotton.puff(s)
   v.path(field,cotton.FROST)
   with v.at():
    v.clipshape(field)
    with v.at(*cotton.CENTER):candy.tuft(v,a,s)
   candy.trim(v,field,a)
   v.path(field,N,5.13)
   cotton.folds(v,s=s)

def gleam(v,d,a,k,z,t):
 if t<39.122 or t>44.473:return
 travel=.851*e(t,39.262,39.758,40.506)+e(t,41.459,42.113,42.857)
 s=S(t,39.122,39.337)*(1.-S(t,43.363,44.352))
 if s<=.001:return
 # Work in contour coordinates. Pairs are arcs in the original tuft
 # and identical stations along the forehead of the projected body.
 up=np.asarray(d)
 h=up[:372:2]
 n=np.arange(0.,372.,2.)
 tang=np.gradient(h)
 norm=1j*tang/np.maximum(abs(tang),1.e-6)
 blend1=lerp(k,z,a)
 f=np.sin(pi*np.clip((n-29.)/256.,.0,1.))**.92
 length=lerp(10.5,17.6,a)
 def tintstrip(lo,hi,b,lower,pigment,alpha):
  j=(n>lo)&(n<hi)
  outline=np.r_[h[j]+b[j]*norm[j],(h[j]+lower[j]*norm[j])[::-1]]
  v.path(pathxy(np.stack((outline.real,outline.imag),1),True),pigment,.0,alpha)
 r=blend1*length*f
 delta=(n-138.-35.*sin(2.7*t)+22.*travel)
 band=np.exp(-.5*(delta/63.)**2)
 tintstrip(28.,285.,r*.278,r*1.711,WH,(.79+.17*travel)*s)
 tintstrip(28.,285.,r*1.616,r*(1.616+.548*band),0xffffdb9d,s*(.41+.34*travel))
 x0=h[68]+1.28*r[68]*norm[68]
 pool(v,*xy(x0),103.*blend1,44.*blend1,WH,.48*travel*s)
def drawcalf(v,t,w):
 tx,ty,tz=39.174,39.556,39.731
 placement,pos,axis=shift(t)
 a=S(t,tx,ty)
 A,cut=tuft()
 basis=pos+np.r_[A[:cut+1],A[cut:],A[:1]]*axis
 body=contour(w)
 d=lerp(basis,body,a)
 rim=pathxy(np.stack((d.real,d.imag),1),True)
 inks=lerp(abs(axis)*5.13,w.stroke,a)
 fin=S(t,tx+.098,tz-.063)
 tail=a

 if tail>0.:
  x,y=.5*(w.upper[-1]+w.lower[-1])
  joint=.5*(d[cut]+d[cut+1])
  with v.at(*xy(joint),tail):
   v.c.translate(-x,-y)
   w.tail()
  if fin>.001:
   with v.at(*w.skin(-121.,.12),fin):
    v.c.translate(*(-w.skin(-121.,.12)))
    w.fin(1)
   q=dorsal(w);pivot=q[0]
   bounded(v,pivot+(q-pivot)*fin,w.bright,w.ink,w.stroke*fin)
 if t>=ty:
  v.path(w.outline,w.bright)
 else:v.path(rim,mix(cotton.FROST,C,a))
 if t<ty:
  hold=coating(t)
  lid=1.-S(t,39.239,39.597)
  with v.at():
   v.clipshape(rim)
   with v.at(*xy(pos),abs(axis),degrees(phase(axis))):
    candy.tuft(v,hold)
   gleam(v,d,a,abs(axis),w.scale,t)
  candy.trim(v,rim,hold*lid)
 if t<tx+.077:
  with v.at(*xy(pos),abs(axis),degrees(phase(axis))):
   v.c.translate(*(-cotton.CENTER))
   cotton.folds(v,1.-S(t,tx-.054,tx+.077))
 show=S(t,39.345,39.585)
 with v.at():
  v.clipshape(rim if t<ty else w.outline)
  g=silk(w,d,cut)if 39.287<t<ty else w
  blend(v,show,lambda v:g.abdomen())
  blend(v,S(t,39.289,39.413),lambda v:g.eye())
 if t<ty:
  arc=np.r_[d[:cut+1][::-1],d[cut+1:][::-1]]
  v.path(pathxy(np.stack((arc.real,arc.imag),1)),N,inks)
 else:v.path(pathxy(np.r_[w.upper[::-1],w.lower]),N,inks)
 if fin>.001:
  with v.at(*w.skin(-121.,.12),fin):
   v.c.translate(*(-w.skin(-121.,.12)))
   w.fin(-1)
def underside(w,strength):
 # Project the underside of the pectoral fin onto a swept ellipsoidal
 # body. The cast edge widens as the tip is lifted away from the skin.
 v=w.v
 x,r,y,z=(np.interp(-121.,w.stations,c) for c in (w.x,w.rad,w.y,w.z))
 arm=np.array([x,y+.347*r,z-.778*r])
 b=np.linspace(0.,1.,47)
 section=beta([(314,260,-42),(260,305,-7),(-43,121,63),(-21,11,0)],b)
 sx,sy,sz=section.T
 roll=.53+.38*np.sin(w.clock*2.13-.5-.27*np.clip(sy/270.,.0,1.))-w.scull
 dy=.13*sx+1.10*sy*np.sin(roll)+sz*np.cos(roll)
 dz=-.02*sx-sy*np.cos(roll)+sz*np.sin(roll)
 p=np.stack((sx,dy,dz),1)+arm
 # Short fixed-point solve for the length of the light ray. Only the
 # near side can darken. The enclosing clip tests the actual tangent.
 def depth(q):
  cy,cz,r=(np.interp(q[:,0],w.x,c) for c in (w.y,w.z,w.rad))
  return np.maximum(.0,cz-p[:,2]-w.k*np.sqrt(np.maximum(.0,r*r-(q[:,1]-cy)**2)))
 direction=np.array([.094,.246,1.])
 distance=depth(p)
 for j in range(3):
  distance=depth(p+distance[:,None]*direction)
 cover=w.proj(p)
 for r,s in ((.831,.071),(.667,.133),(.481,.079)):
  cut=w.proj(p+direction*(distance*r)[:,None])
  edge=cover.copy()
  edge[:,1]-=2.7*w.scale
  v.path(pathxy(np.r_[edge,cut[::-1]],True),0xff2d578e,0.,s*strength)

abdomen=air.Calf.abdomen
def pearl(w):
 abdomen(w)
 v=w.v;t=v.t
 a=S(t,39.448,39.81)*(1.-S(t,43.469,44.331))
 if t>=39.556 and t<44.367:gleam(v,contour(w),1.,1.,w.scale,t)
 if a<.0001:return
 underside(w,a)
 # A little returned sky light above the ribs. Preserve the plain back,
 # so that the navy star remains the strongest accent.
 k=e(t,39.534,40.194,40.983)+e(t,41.516,42.243,42.973)
 s=w.stations
 p=.821+.036*np.cos(s/76.-t*1.58)
 q=.051+.027*np.sin(s/109.-t*1.47)
 j=(s<-221.)&(s>-409.)
 u=np.clip((s[j]+410.)/189.,0.,1.)
 cut=p.copy()
 cut[j]+=np.sin(np.pi*u)*q[j]
 v.path(pathxy(np.r_[w.surface(p)[j],w.surface(cut)[j][::-1]],True),0xffeffcff,0.,a*(.371+.288*k))
 x,y=w.skin(-14.,-.31)
 l=e(t,39.479,39.837,40.272)+e(t,41.672,42.041,42.479)
 if l>.001:
  pool(v,x,y,47*w.scale,44*w.scale,P,.312*l)
  ray(v,x,y,21*w.scale,l*.775,11.,1.31)
def eye(w):
 v=w.v;t=v.t
 x,y=w.skin(-257.,.009)
 q=w.skin(-222.,.009)
 z=hypot(*(q-[x,y]))/35.
 f=max(1.-S(t,39.339,39.504),air.close(t,42.439,.074,.053,.160))
 watch=e(t,39.374,39.735,40.591)+e(t,41.416,42.087,42.639)
 # The lash is a standing oval with a rising lower contour; both
 # curves keep a closed edge during the blink.
 with v.at(x,y,z,degrees(atan2(q[1]-y,q[0]-x))):
  a=S(f,.01,.899); r=16.-1.27*a
  h=-19.+28.14*a; b=19.-3.28*a
  d=10.39-7.35*a
  lens=shape((-r,0.),(-r+3.7*a,-d+7.9*a,-8.82,h,.0,h),(8.82,h,r-3.7*a,-d+7.9*a,r,.0),
    (r,d+.4*a,8.82,b,.0,b),(-8.82,b,-r,d+.4*a,-r,.0),())
  v.path(lens,N)
  if a<.99:
   with v.at():
    v.clipshape(lens)
    v.curve([(-13.,1.),(-5.,9.,5.,8.,14.,.0),(12.,21.,-11.,24.,-13.,1.),()],0xff446ca9,0.,.94)
    v.dot(-4.2+1.6*watch,-5.07+1.3*f,5.89,w.bright,1.-a)
    v.dot(5.36,7.,2.47+1.19*watch,C,1.-a)
    v.star(-3.9,-4.72,6.1*watch,C,.944*watch,8.,1.08)
  for j in range(3):
   v.line(14.+10.*j,24.-1.9*f,8.+10.*j,34.-2.*f,w.accent,5.)

def install():
 global previous
 if getattr(air,'_baysugar',False):return
 air._baysugar=True
 previous=cotton.lamp
 cotton.lamp=lamp
 syrup.drawcalf=drawcalf
 air.Calf.abdomen=pearl
 air.Calf.eye=eye
 air.Calf.tail=fluke

def fluke(self):
 x,y,z=self.x[-1],self.y[-1],self.z[-1]
 phase=self.clock*2.13
 flex=-.44*cos(phase+1.74)
 # The broad lobes bank around the last spine segment while the peduncle flexes.
 roll=1.0-.23*cos(phase*.8)
 vec=np.array([1.,self.dy[-1]/(x-self.x[-2])+.06+flex*.2,self.dz[-1]/(x-self.x[-2])])
 vec/=np.linalg.norm(vec)
 side=np.array([0.,-sin(roll),cos(roll)])
 axle=side-np.dot(vec,side)*vec
 axle/=np.linalg.norm(axle)
 norm=np.cross(axle,vec)
 pivot=np.array([x,y,z])-vec*18
 joint=self.proj(pivot+np.array([54.*vec]))[0]
 hi=self.upper[-1]
 lo=self.lower[-1]
 mid=self.surface(np.minimum(np.maximum(self.top,.413),self.bottom))[-1]
 v=self.v;z=self.scale
 ink=self.stroke
 # Bleed a tiny amount of paper under the join, inside the ink.
 v.dot(*mid,max(.2,3.24*z),self.bright)
 u=self.proj(pivot+np.array([vec]))[0]-self.proj(pivot)[0]
 m=np.linspace(.0,1.,53)
 def span(i):
  A=hi if i==1 else lo
  M=np.array([vec,axle*i,norm])
  def cord(points):return self.proj(pivot+np.asarray(points)@M)
  pt,a1,a2=cord([(164.,175.,9.),(35.,71.,-8.),(-3.,94.,-11.)])
  # Make a narrow saddle at the peduncle. The far lobe rounds off
  # before it opens, so the ink continues from the outer contour.
  t1=A+(a1-A)*.738
  outer=beta([A,t1,a2,pt],m)
  b,c=cord([(121.,107.,25.),(117.,54.,15.)])
  inner=beta([pt,b,c,joint],m)
  arc=beta([mid,mid+31.*u,joint-11.*u,joint],m)
  v.path(pathxy(np.r_[outer,inner,arc[::-1],mid[None]-u*3,A[None]-u*5],True),self.bright if i==1 else self.mid)
  if i==1:
   g,h=cord([(88.,131.,19.),(59.,49.,12.)])
   stripe=beta([pt,g,h,mid+u*3.85],m)
   v.path(pathxy(np.r_[stripe,arc,inner[::-1]],True),self.mid)
   accent=beta([pt,b,c,mid+27.*u],m)
   v.path(pathxy(np.r_[accent,arc[24:],inner[::-1]],True),self.low,0.,.713)
  else:
   g,h=cord([(88.,117.,17.),(46.,33.,14.)])
   stripe=beta([pt,g,h,mid+u*5.2],m)
   v.path(pathxy(np.r_[stripe,arc,inner[::-1]],True),self.bright)
   accent=beta([pt,.947*a2+.053*c,.84*t1+.16*joint,lo],m)
   v.path(pathxy(np.r_[accent,outer],True),self.low,0.,.763)
   taper=(np.linspace(.0,1.,len(arc))**1.147)[:,None]
   width=ink*.49*np.array([-u[1],u[0]])/max(.01,np.linalg.norm(u))
   v.path(pathxy(np.r_[arc+taper*width,(arc-taper*width)[::-1]],True),self.ink)
  v.path(pathxy(np.r_[outer,inner]),self.ink,ink*.877)
 span(1)
 span(-1)

def silk(w,d,cut):
 # The body is still rounding out of the sugar. At each meridian,
 # resolve both contour coordinates, then place all ink between them.
 # The mouth, pupil and belly lines now arrive with the skin, instead
 # of cutting through the silhouette at the end of the morph.
 from copy import copy
 g=copy(w)
 first=w.start
 def adjust(uv,curve):
  distance=np.r_[.0,np.cumsum(np.linalg.norm(np.diff(uv,axis=0),axis=1))]
  at=np.interp(distance,np.linspace(.0,distance[-1],len(curve)),curve)
  return np.stack((at.real,at.imag),axis=1)
 g.upper=adjust(w.upper,d[:cut+1]); g.lower=adjust(w.lower,d[cut+1:][::-1])
 a,b=w.upper,w.lower
 du=g.upper-w.upper; dv=g.lower-w.lower
 diff=b-a
 divisor=np.maximum(.0001,(diff**2).sum(axis=1))
 def field(theta):
  p=w.surface(theta)
  fraction=((p[first:]-a)*diff).sum(axis=1)/divisor
  p[first:]+=du+fraction[:,None]*(dv-du)
  return p
 def skin(x,angle):
  X=w.stations[first:]
  p=w.skin(x,angle)
  def at(q):return np.array([np.interp(x,X,k)for k in q.T])
  cut0=at(diff)
  fraction=np.dot(p-at(a),cut0)/max(.0001,np.dot(cut0,cut0))
  return p+lerp(at(du),at(dv),fraction)
 g.surface=field
 g.skin=skin
 return g
