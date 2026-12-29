"""A shared facial drawing for two match cuts, on opposite sides of the day.
The day and night scenes keep their independent pressure, lift and colour."""
from paper import *
from dataclasses import dataclass,replace
from relay import pool
import dawneye as pink,eyedream,eyelid as eye,rested

@dataclass(frozen=True)
class Brush:
 shape:int=1
 arc:float=1.
 strength:float=1.
 spread:float=1.
 gain:float=1.
 height:float=1.
 weight:float=1.
 taper:float=1.
 root:float=1.
 curve:float=1.
 sweep:float=1.
 dash:float=1.
 bloom:float=.103
 breakline:float=.0
 lower:float=.76
 press:float=.0
 mirror:bool=False
 def copy(self,**k):return replace(self,**k)

catalog={
 'A':Brush(),
 'B':Brush(shape=2,weight=1.14,root=.72,arc=.723,height=1.076,spread=.874,strength=1.04,bloom=.156,lower=.426,dash=.92),
 'C':Brush(shape=3,weight=.97,root=.878,arc=1.16,height=.893,spread=.94,bloom=.128,lower=.921,dash=1.28,sweep=1.14),
 'D':Brush(shape=4,weight=.872,root=1.17,arc=1.112,height=.866,spread=.816,bloom=.083,lower=.836,dash=1.081,sweep=1.193),
 'E':Brush(weight=.892,height=.948,root=.81,arc=.9,spread=.934,bloom=.061,lower=.876,dash=1.17),
 'F':Brush(weight=.947,height=1.047,root=.516,arc=1.09,spread=1.025,bloom=.056,lower=.769,dash=.997),
 'G':Brush(weight=1.029,height=.966,root=1.035,arc=.78,spread=.945,bloom=.038,lower=.923,dash=1.22),
 'H':Brush(weight=.89,height=1.012,root=.792,arc=.916,spread=.925,bloom=.052,lower=.746,dash=1.09,press=1.55,mirror=True),
 'I':Brush(weight=.918,height=1.025,root=.79,arc=.932,spread=.978,bloom=.043,lower=.817,dash=.993,press=1.1,mirror=True),
 'J':Brush(weight=.918,height=1.025,root=.79,arc=.932,spread=.978,bloom=.043,lower=.817,dash=.993,press=1.1),
}
edition='H'
# Local coordinates retain the exact origin and rotations of the old brow.
def quill(v,path,ink,opacity,b):
 X,Y=path[0];A=path[1];D=path[2]
 h=b.root
 u=b.arc
 dx=b.taper
 # Preserve the two long sweeps, close the inside with a small arc
 # tangent to both edges. An oblique oval end, not a square cut.
 rise=Y+270.
 trim=3.+5.*(1.-h)
 tip=np.array([A[4]+6.*(dx-1.),A[5]])
 top=np.array([X+12.+trim,Y-5.*u])
 down=np.array([D[4]+1.+trim,D[5]-3.8*u])
 direction=np.array([A[0]-4.*dx,A[1]+2.4*u])
 mid=np.array([D[2]+2.*dx,D[3]-5.4*u])
 a=direction-top;c=mid-down
 radius=22.*h
 end=top-a*radius/np.linalg.norm(a)
 start=down-c*radius/np.linalg.norm(c)
 ops=[tuple(top),(*direction,A[2],A[3]+2.*u,*tip),
      (D[0]+7.*dx,D[1]+2.*u,*mid,*down),
      (*start,*end,*top),()]
 v.curve(ops,ink,0.,opacity)

def reed(v,A,B,E,r,ink,opacity,fall=.36):
 q=np.linspace(0.,1.,26)
 w=1.-q
 p=np.c_[w*w,2.*w*q,q*q]@np.asarray([A,B,E])
 d=np.gradient(p,axis=0)
 n=d[:,::-1]*[1.,-1.]/np.maximum(1.e-8,np.linalg.norm(d,axis=-1,keepdims=True))
 y=np.sin(q*pi)**fall*(1.264-.482*q)
 k=(r*y)[:,None]
 v.poly(np.concatenate([p+n*k,(p-n*k)[::-1]]),ink,0.,opacity,True)

def blush(v,i,x,y,ex,ey,alpha,b,ink):
 # Smear of warm light, then 3/4/5 individual strokes. Values at a
 # press use the animation of the cheek, never the rotation of the eye.
 shapes={
  1:{0:(-72,3,-37,61,6.74),2:(1,-7,-42,78,6.82),4:(73,-9,-39,69,6.48)},
  2:{0:(-95,6,-36,61,5.99),1:(-32,-2,-41,74,6.5),3:(34,-6,-43,79,6.7),4:(93,-8,-34,62,5.62)},
  3:{0:(-113,7,-35,57,5.41),1:(-56,-2,-40,76,6.),2:(1,-3,-40,81,6.37),3:(55,-5,-38,72,6.),4:(104,-6,-32,56,5.28)},
  4:{0:(-85,3,-43,73,7.14),2:(1,-5,-47,91,7.33),4:(87,-8,-42,79,6.8)},
 }
 if i not in shapes[b.shape] or alpha<.002:return
 a,w,r,k,g=shapes[b.shape][i]
 scale=sat((ey-y)/64.)
 if i==0:pool(v,225.,304.+y-280.,207.,91.,0xffff9e89,b.bloom*alpha)
 A=(249.+a*b.spread+(x-(141.+54.*i)),284.+w+y-280.)
 E=(A[0]+scale*(r*b.height+.5*(ex-x+43.*scale)),A[1]+scale*k*b.height)
 B=((A[0]+E[0])*.5+b.curve*1.98,(A[1]+E[1])*.5-1.8)
 if b.mirror and v.t>150.:
  offset=A[0]+r*b.height*.5
  A,B,E=[(2.*offset-u,y) for u,y in (A,B,E)]
 reed(v,A,B,E,g*b.weight,ink,min(1.,alpha*.949*b.strength),.246)

class Impression:
 def __init__(self,v):
  self.v=v
 def __getattr__(self,k):return getattr(self.v,k)
 def line(self,x,y,X,Y,c,w=3.,a=1.):
  if c==R and w==11 and 246.<y<294. and 109.<x<395.:
   return blush(self.v,round((x-141.)/54.),x,y,X,Y,a,catalog[edition],c)
  return self.v.line(x,y,X,Y,c,w,a)
 def curve(self,ops,c,sw=0.,a=1.):
  if len(ops)==4 and len(ops[0])==2 and ops[0][0]==-332. and c==N:
   return quill(self.v,ops,c,a,catalog[edition])
  return self.v.curve(ops,c,sw,a)

def underside(v,g,c,ink,b,day=False,co=1.,turn=1.):
 s=np.linspace(0.,1.,155)
 P,D,Nm=g.points(s)
 # Taper before leaving the corner of the half-open eye.
 u=1.-c
 taper=b.lower
 near=S(u,.152,.396)
 if day:
  f=S(u,.29,.491)
  fill=1.-S(c,.791,.975)
  z=1.-S(c,.441,.597)
  offset=.765
  if co<1.:z=(1.-S(c,.535,.82))
  h=(z,z,z)
 else:
  f=S(u,.29,.491)
  fill=1.-S(c,.791,.975)
  t=v.t
  if 155.075<t<155.276:
   f=S(t,155.081,155.178)
   h=tuple(S(t-.006*j,155.15,155.234) for j in range(3))
  else:
   z=1.-S(c,.441,.597)
   h=(z,z,z)
 x=np.clip((.727+.423*f+(1.-f)*.31*taper-s)/.146,0.,1.)
 r=(1.+2.84*np.sin(s*pi)**.56)*fill
 main=x*x*(3.-2.*x)
 end=(1.-taper)+taper*(.771+.229*np.sin(pi*s))
 r*=(1.-turn+turn*main)*end*np.minimum(1.,s/.024)**.621
 r*=1.-b.breakline*np.exp(-((s-.694)/.071)**2)
 if day:r*=eye.brush(s,co)
 if r.max()>.02:eye.tapered(v,P+Nm*r[:,None],P-Nm*r[:,None],ink)
 for j,at in enumerate((.772,.818,.853)):
  q=h[j]*(S(co,.765,1.) if day else 1.)
  if q<.008:continue
  x,d,n=g.points(at)
  A=x-n*(2.8+q*b.press)
  E=A+q*((2.6+3.54*j)*d*b.sweep-(18.,24.,19.6)[j]*n*b.dash)
  B=.5*(A+E)-q*(3.3+.68*j)*d
  reed(v,A,B,E,(2.04,2.69,2.45)[j]*(.61+.39*q),ink,sat(q*2.),.685)

def night():
 if getattr(pink,'_powder39',False):return
 late=eyedream.actor_late
 lashes=pink.lashes
 def prior(v,t,*args):
  return late(Impression(v) if 153.916<t<154.311 else v,t,*args)
 def face(v,t,*args):
  return lashes(Impression(v),t,*args)
 def lower(v,g,c,ink):
  underside(v,g,c,ink,catalog[edition])
 eyedream.actor_late=prior
 pink.lashes=face
 pink.lowerstroke=lower
 pink._powder39=True

def day():
 if getattr(eye,'_powder39',False):return
 old=eye.expression
 new=rested.expression
 def early(v,*args,**kw):
  return old(Impression(v),*args,**kw)
 def small(v,*args,**kw):
  return new(Impression(v),*args,**kw)
 def edge(v,g,c,ink,co=1.):
  return underside(v,g,c,ink,catalog[edition],True,co,0.)
 def late(v,g,c,k):
  return underside(v,g,c,N,catalog[edition],True,1.,k)
 eye.expression=early
 rested.expression=small
 eye.lowerlid=edge
 rested.under=late
 eye._powder39=True
def install():
 night()
 day()
