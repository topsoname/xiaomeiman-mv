"""The upper eyelashes revolve with the rim. Ink the projected silhouette
of a tapered curved lash growing from the front of the eyeball."""
from paper import *
from dataclasses import dataclass,replace
import dawneye as dawn
import eyelid as eye
from functools import lru_cache
@dataclass(frozen=True)
class Wave:
 roots:tuple=(.925,.871,.809,.751)
 height:tuple=(166.,162.,153.,147.)
 sweep:tuple=(-3.5,5.,4.5,9.)
 scale:float=1.
 start:float=-91.
 stop:float=10.
 begin:float=12.
 end:float=79.
 roll:float=1.
 bend:float=1.
 tilt:float=1.
 timing:float=0.
 delay:float=.52
 light:float=0.
 r:float=1.
 flat:float=.66
 width:tuple=(21.5,19.,17.,14.5)
 fade:float=.0
 shoulder:float=.0
 shade:float=.0
 cover:float=.0
 depth:float=1.
 curb:float=.0
 root:float=0.
 lift:float=0.
 glance:float=.591
 fall:float=.127
 yaw:float=.25
 wet:float=.58
 softness:float=.0
 idle:float=.0
 nap:float=.52
 angle:float=0.
 slant:float=0.
 narrow:float=0.
 pressure:float=.0
 stem:float=.0
 arch:float=.0
 flick:tuple=(0.,0.,0.,0.)
 accent:tuple=(0.,0.,0.,0.)
 curl:tuple=(0.,0.,0.,0.)
 def copy(self,**kw):return replace(self,**kw)
model=Wave(begin=96.,end=113.,start=70.,stop=-60.,bend=45.5,delay=.52, roots=(.928,.856,.799,.738),sweep=(5.,-3.,-1.,-8.),flick=(-4.8,7.4,-2.2,-4.5),accent=(2.,-.4,3.,-1.),glance=.313,fall=.989,yaw=.152,arch=4.,angle=.067,narrow=.146,stem=.008,tilt=.976,pressure=.086,wet=.543,width=(24.,20.8,17.56,14.41),shoulder=26.9,root=.044,idle=.147)
F=2280.
AX=np.array([491.,428.,317.])
O=np.array([0.,22.])
def normal(p):
 return p/np.maximum(np.linalg.norm(p,axis=-1,keepdims=True),1.e-11)
def project(x):
 return x[...,:2]/(1.-x[...,2,None]/F)+O
def surface(p):
 a=np.sum(((p-O)/AX[:2])**2,axis=-1)
 c=1./AX[2]**2+a/(F*F)
 s=a/F
 z=(s+np.sqrt(np.maximum(0.,s*s+c*(1.-a))))/c
 return np.concatenate([(p-O)*(1.-z[...,None]/F),z[...,None]],axis=-1)
def tangents(P,axis):
 p=surface(P)
 n=normal(p/(AX*AX))
 t=normal(surface(P+.31*axis)-surface(P-.31*axis))
 h=normal(np.cross(t,n))
 return p,t,h,n
def roll(t,d):
 # The closed eyelid forms from a hammock at the top of the previous cut.
 return S(t,154.501,154.631)*(1.-S(t,155.89,155.972))
def spines(g,c,t,d,W=42):
 # Circular lash arcs, constant rest length. Their tips travel in the
 # small cone centred on the eye. Solve depth on the camera ray, so
 # a disappearing lash still has its full length in profile.
 a=np.arange(4)
 rest=np.array(d.height)
 u=np.array(d.roots)
 P,A,Q=g.points(u)
 open0=1.-c
 k=np.array([S(t-d.delay*(j-1.4)/60.-d.timing,155.043,155.254) for j in range(4)])
 close=1.-k
 droop=np.clip(open0/.265,0.,1.)
 droop=droop*droop*(3.-2.*droop)*close
 b=k*(1.-d.pressure)+d.pressure*open0
 band=eye.width(u,c)
 root=P+Q*((d.root-.174+.719*b)*band)[:,None]
 p,T,B,N=tangents(root,A)
 # Long outside lash, one short tuft inside it. Keep the cool
 # space between their tips from collapsing during the turn.
 half=1.-d.glance*droop
 z=4.*b*(1.-b)
 gap=1.-d.yaw*z
 dx=(d.start*(1.-b)+d.begin*b)*half*gap
 dy=(d.stop*(1.-b)+d.end*b)*half-d.arch*droop
 dx*=(1.+(d.curb-.062)*a)
 dy*=(1.+(d.stem-.084)*a)
 dx+=np.array(d.sweep)*b
 dy+=np.array(d.flick)*b+np.array(d.accent)*close
 tip=P+(dx[:,None]*A+dy[:,None]*Q)*d.scale
 C=np.array([0.,0.,F])
 forward=normal(np.concatenate([tip-O,np.full((4,1),-F)],axis=-1))
 h=np.radians((np.array(d.bend)if isinstance(d.bend,tuple)else d.bend+0.*a)-d.shoulder*close)
 # A shallow curl as the tips turn edge-on. It opens back out on the far side.
 bend,ripple,shade,start,duration=.667,.38,.032,9303.21,9.61
 cross=np.clip((t*60.-start-ripple*(a-1.5))/duration,.0,1.)
 h=h*(1.-bend*np.sin(pi*cross)**2)
 axis=rest*np.sin(h)/h
 q=p-C
 projection=(forward*q).sum(axis=-1)
 d2=(q*q).sum(axis=-1)-projection**2
 clearance=axis**2-d2
 if clearance.min()<1.:raise RuntimeError((round(t*60,3),'reach',clearance.round(1),np.sqrt(d2),axis))
 end=C+(projection-np.sqrt(clearance))[:,None]*forward
 M=normal(end-p)
 V=normal(np.cross(C-p,M))
 Y=normal(np.cross(M,V))
 curl=np.minimum(.9985,d.fall*(1.-b)+(d.tilt+np.array(d.curl))*b)
 curl*=1.-d.angle*z
 sweep=V*curl[:,None]+Y*(np.sqrt(1.-curl*curl)*np.cos(np.pi*close*d.idle))[:,None]
 sweep=normal(sweep)
 # The chord is perpendicular to the bending plane's second axis.
 s=np.linspace(0.,1.,W+1)[None,:,None]
 H=h[:,None,None]
 phase=(2.*s-1.)*H
 r=rest[:,None,None]/(2.*H)
 tracks=p[:,None,:]+r*((np.sin(phase)+np.sin(H))*M[:,None,:]+(np.cos(phase)-np.cos(H))*sweep[:,None,:])
 dirs=np.cos(phase)*M[:,None,:]-np.sin(phase)*sweep[:,None,:]
 # Shape the taper as a hand-drawn fan. It passes edge on as it
 # travels toward the lens. Sweep and length are independent.
 eyeline=normal(C-tracks)
 side=normal(np.cross(eyeline,dirs))
 base=normal(np.cross(dirs,side))
 weight=(1.-s)**.833*(1.-.106*np.sin(pi*s))
 ph=np.clip(s/.276,0.,1.)
 ph=ph*ph*(3.-2.*ph)
 radius=np.array(d.width)*(1.-d.wet*z-d.narrow*close)*(1.+.077*droop)
 s1=np.clip(s/.448,0.,1.)
 s1=s1*s1*(3.-2.*s1)
 f1=.316+.684*ph
 f2=(.451+.549*s1)*(1.-.135*(1.-s)**2+.057*np.sin(pi*s)**1.4)
 width=lerp(f1,f2,.55+.45*open0)*weight*radius[:,None,None]
 width*=1.-(shade*np.sin(pi*cross)**2)[:,None,None]
 U=side*width
 V=base*width*d.flat
 return tracks,U,V,dirs,root,T,B,N

def screen(g,c,t,d,W=42):
 x,u,v,*_=spines(g,c,t,d,W)
 loc=project(x)
 theta=normal(np.gradient(loc,axis=1))[...,::-1]*np.array([1.,-1.])
 A=(project(x+u)-project(x-u))*.5
 B=(project(x+v)-project(x-v))*.5
 a=np.sum(theta*A,axis=-1,keepdims=True)
 b=np.sum(theta*B,axis=-1,keepdims=True)
 inv=1./np.maximum(np.sqrt(a*a+b*b),1.e-7)
 h=(a*u+b*v)*inv
 right=project(x+h)
 left=project(x-h)
 # Bridge the interior of the line with a rounded root, fully under the ink.
 return np.concatenate([right,left[:,::-1,:]],axis=1)
def reference(g,c,n):
 # Start on the exact dry-brush contour that grew from the moon.
 z=np.linspace(0.,1.,n)
 f=1.-z
 B=np.stack([f**3,3*z*f*f,3*z*z*f,z**3],axis=-1)
 pairs=[]
 for i in range(4):
  h=dawn.curve_fan(g,c,i)
  a,b,d=map(np.array,h[:3])
  l=B@np.vstack([a,b.reshape(3,2)])
  r=B@np.vstack([b[-2:],d.reshape(3,2)])
  pairs.append(np.concatenate([l,r],axis=0))
 return np.stack(pairs)
def blade(v,t,g,c,ink,d):
 q=screen(g,c,t,d)
 a=roll(t,d)
 if a<1.:
  c0=reference(g,c,q.shape[1]//2)
  if t<155.:c0=c0[:,::-1]
  q=lerp(c0,q,a)
 for line in q:v.poly(line,ink,close=True)
def install():
 if getattr(dawn,'_willow39',False):return
 original=dawn.seam
 def lashes(v,g,c,ink):
  t=v.t
  if not roll(t,model):return original(v,g,c,ink)
  for_seam(v,t,g,c,ink,model)
 dawn.seam=lashes;dawn._willow39=True
def for_seam(v,t,g,c,ink,d):
 s=np.linspace(0.,1.,133)
 p,_,n=g.points(s)
 w=eye.width(s,c)[:,None]
 edge=p+n*w*(1.-.465*c)
 eye.tapered(v,p-n*(.55+.465*w*c+.61*(1.-c)),edge,ink)
 show=1.-S(c,.206,.592)
 if show>.003:
  a=np.linspace(0.,1.,95)
  s=.421+(.146+.16*show)*(a-.5)*2
  f,_,normal=g.points(s)
  z=eye.width(s,c)*(1.-.465*c)
  mid=f+normal*(z-3.+29.6*show)[:,None]
  delta=normal*(show*(.21+3.12*np.sin(a*pi)**.62))[:,None]
  eye.tapered(v,mid-delta,mid+delta,ink)
 blade(v,t,g,c,ink,d)
