"""Open the index over the *near* shoulder of the camera.

Both portraits use the same joint clock. The shutter, the grip and
each pad at full travel keep their original pressure curves.
"""
from math import sin,cos,radians
import numpy as np
from acting_curves import Curve as K
from paper import S,lerp,sk
import sunhands as hand
import dayfinger as df

from functools import wraps
import noon14_tip as nail

def bend(q,f):
 u=q.finger
 if not .09<u<.944:return
 dx,jx,jy,bow,turn,pole,dz,fold=(496.48,440.37,712.14,-1.1,13.12,.938,2.19,49.64)
 a=S(u,.09,.236)*S(u,.944,.716)
 tx=K(.0,538.,.14,528.21,.269,dx+5.01,.348,dx,.476,dx+5.78,.691,525.86,.757,530.018,.883,537.74,.95,538.19)(u)
 ty=K(.0,722.,.182,690.1,.319,656.74,.474,633.71,.599,627.41+bow,.746,630.9,.894,638.6,.947,639.36)(u)
 tz=K(.0,439.,.258,466.7,.348,469.58,.455,464.9,.74,422.8,.94,409.)(u)
 tip=lerp(f.end,df.local(tx,ty,tz),a)
 x=K(.0,443.,.16,440.,.317,jx,.432,jx+.29,.678,448.26,.926,447.48)(u)
 y=K(.0,744.,.146,734.,.351,jy,.562,jy-5.4,.794,709.,.923,710.39)(u)
 z=K(.0,395.,.188,398.,.427,404.+dz,.604,404.5+dz,.908,388.41)(u)
 base=lerp(f.palm,df.local(x,y,z),a)
 ang=K(.0,29.2,.12,25.4,.251,21.,.423,turn,.652,turn-3.32,.842,13.36,.963,11.4)(u)
 yaw=K(.0,-17.,.114,-.63,.27,fold*.89,.376,fold,.501,fold*.83,.638,fold*.365,.776,4.,.883,-.1)(u)
 aim=df.vec(cos(radians(ang))*cos(radians(yaw)),sin(radians(ang))*cos(radians(yaw)),sin(radians(yaw)))
 ray=lerp((f.end-f.joint)/df.DIST[2],aim,a)
 last=tip-(df.DIST[2]/np.linalg.norm(ray))*ray
 pz=K(.0,.842,.118,.447,.307,pole*.81,.434,pole,.577,pole*.91,.693,pole*.489,.788,.34,.95,.218)(u)
 pole=df.vec(-.17-.69*u,-1.,lerp(-.03+.267*u+.872*S(u,.317,.0),pz,a))
 _,_,mid,cp,err=df.bend(*df.REST[:3],base,last,pole)
 f.palm,f.knuckle,f.joint,f.end,f.slip=base,mid,cp,tip,err

def soften(k,a,q,m,v,y):
 u=q.finger
 w=S(u,.115,.224)*S(u,.777,.51)
 if w<.0001:return
 p0,p1=a[10][-1],a[10][0]
 end=m(474.7,742.8)
 gleam=S(u,.206,.335)
 d=hand.unit(p0-p1)
 # Two tangent cubics tuck under the proximal joint. Match the edge
 # of the middle finger inside the hand so there is no interior loop.
 x0,b,c,ys=(454.74,.372,.246,.14)
 fall=S(u,.239,.419)*S(u,.72,.47)
 r=m(x0+4.6*S(u,.365,.642),lerp(711.,683.,gleam)+ys)
 r+=(10.12*v-.88*y)*S(u,.284,.217)
 g=abs(p0-r)
 n=hand.unit(lerp(.084,.13,gleam)*v+y)
 p=p0+d*b*g
 s1=r-g*n*c
 def cubic(z0,z1,z2,z3):return (z0+z1*3.+z2*3.+z3)*.125
 mid=cubic(p0,p,s1,r)
 h=abs(end-r)
 target=[[(p0+p)*.5,(p0+2.*p+s1)*.25,mid],
         [(p+2.*s1+r)*.25,(s1+r)*.5,r],
         [r+n*h*.32,lerp(r,end,.493)-1.42*v,lerp(r,end,.686)],
         [lerp(r,end,.879)+1.42*v, end+.7*v-y*5., end]]
 for idx in (11,12):
  pz=k[idx]
  if pz==sk.Path.kCubic_Verb:continue
  a0=a[idx-1][-1];z=a[idx]
  if pz==sk.Path.kQuad_Verb:a[idx]=[(a0+2.*z[0])/3.,(2.*z[0]+z[1])/3.,z[1]]
  if pz==sk.Path.kLine_Verb:a[idx]=[lerp(a0,z[0],1./3.),lerp(a0,z[0],2./3.),z[0]]
  k[idx]=sk.Path.kCubic_Verb
 for idx in range(11,15):
  for n,p in enumerate(target[idx-11]):a[idx][n]=lerp(a[idx][n],p,w)
 a[3][0]+=v*2.4*fall
 a[2][0]+=v*2.33*fall
 a[1][1]+=v*1.72*w

def form(path,q,f):
 m=hand.Plate(q.box,431.)
 w=S(q.finger,.096,.27)*S(q.t*60.,781.,751.)
 if w<.00008:return path
 web,taper,roll=(9.2,-2.65,8.54)
 v=m(471.,718.)-m(470.,718.)
 y=m(470.,719.)-m(470.,718.)
 a,b,c,e=f.screen(q)
 d0=hand.unit(b-a);d1=hand.unit(c-b);d2=hand.unit(e-c)
 pts=list(path)
 assert len(pts)==18
 data=[[complex(z.x(),z.y())for z in p[(0 if i==0 else 1):]] for i,(_,p)in enumerate(pts)]
 l=lambda x:(x.real,x.imag)
 # Lead the upper contour with the palm, follow the bent knuckle.
 # Draw the last turn quite round. No bevel at the base of the nail.
 u=w*S(q.finger,.975,.423)
 for k,dis in ((1,-taper*v),(2,-1.16*v+d0*.58),(3,-.12*v)):
  if k==1:
   data[k][0]+=dis*u*.27;data[k][1]+=dis*u
  data[k][-1]+=dis*u
 data[2][0]-=d0*.173*roll*w
 data[3][-1]+=d1*.212*roll*w
 data[4][0]-=roll*.72*w*d1
 data[5][-1]+=roll*.36*w*d2
 data[6][0]+=roll*.126*w*d2
 # As the web unfolds, it takes up some of the space at the root.
 # Keep the fingertip and its pad exactly where the bones put them.
 shift=w*web
 free=S(q.finger,.086,.253)*S(q.finger,.738,.484)
 # Keep a tangent at the flexion fold, across the web from either side.
 r=shift*lerp(1.06,.78,free)
 data[13][0]+=r*(.22*v-.185*y)
 data[13][1]+=r*(.83*v-.681*y)
 data[13][2]+=r*(v-.381*y)
 data[14][0]+=r*(1.18*v-.08*y)
 data[14][1]+=r*(.879*v-.093*y)
 t=hand.unit(data[14][0]-data[13][1])
 foot=data[13][-1]
 data[13][1]=lerp(data[13][1],foot-t*abs(foot-data[13][1]),w*.976)
 data[14][0]=lerp(data[14][0],foot+t*abs(foot-data[14][0]),w*.976)
 kinds=[r[0]for r in pts]
 soften(kinds,data,q,m,v,y)
 out=sk.Path()
 for i,verb in enumerate(kinds):
  if i==2:
   h=data[2][0];k=data[1][-1]
   n=abs(k-h)*.33333
   t=hand.unit(h-k)
   s=hand.unit(k-data[1][1])
   end=hand.unit(data[3][0]-h)
   out.cubicTo(*l(k+lerp(t,s,.91*w)*n),*l(h-lerp(t,end,.82*w)*n),*l(h))
  elif i==4:
   h=data[4][0];k=data[3][-1]
   d=abs(h-k)*.33333
   t=hand.unit(h-k)
   u=hand.unit(k-data[3][0]);b=hand.unit(data[5][0]-h)
   out.cubicTo(*l(k+lerp(t,u,w)*d),*l(h-lerp(t,b,w)*d),*l(h))
  elif verb==sk.Path.kClose_Verb:out.close()
  else:
   call={sk.Path.kMove_Verb:out.moveTo,sk.Path.kLine_Verb:out.lineTo,sk.Path.kQuad_Verb:out.quadTo,sk.Path.kCubic_Verb:out.cubicTo}[verb]
   call(*[v for z in data[i] for v in l(z)])
 return out

def early(v,m,q,j,f):
 if not j and abs(v.t-q.t)<.1:
  a=S(q.finger,.131,.358)*S(q.t*60.,783.,753.)
  if a>.003:
   nail.pad(v,q,f,.492*a*(1.-nail.amount(v.t)))

def install():
 if getattr(hand.Arm,'_pearlgrip460',False):return
 previous=hand.index
 old_ink=hand.detail
 class Arm(hand.Arm):
  _pearlgrip460=True
  def __init__(self,q,j):
   super().__init__(q,j)
   if not j and self.f is not None and .09<q.finger<.944:
    bend(q,self.f)
 @wraps(previous)
 def index(f,q,*args,**kw):
  src=previous(f,q,*args,**kw)
  if 716.<q.t*60.<781. and not args and not kw:
   return form(src,q,f)
  return src
 @wraps(old_ink)
 def detail(v,m,q,j,f):
  old_ink(v,m,q,j,f)
  if not j and 716.<60.*q.t<783.:
   early(v,m,q,j,f)
 hand.Arm=Arm
 hand.index=index
 hand.detail=detail
