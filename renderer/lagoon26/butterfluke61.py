"""The cloud on the right turns over. Breathe life into its two points
a little earlier than the opening of the eye; preserve the last shoulder
star, the extent of the type and the grip on the stick.
"""
from paper import *
from copy import copy
import sugarloft as loft
import bluecalf26 as blue
from bluecalf26 import tuft,contour,xy,phase,dorsal,bounded,pathxy,silk,cotton,candy,gleam,coating,blend,beta
from softstop26 import e
from twolobes61 import lobe
from deepfluke61 import patch
pick=41
def two(self,f,k):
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
  glint=0.
  if k>=10:
   p,light=patch(f,i,(k-10)%3)
   glint=light*e(f,2351.4,2361.86,2373.31)
  else:p=lobe(f,i,k)
  coat=mix(self.mid,self.bright,.292*glint) if glint else self.mid
  pt,a1,a2,b,c,s1,s2=cord(p)
  # Make a narrow saddle at the peduncle. The far lobe rounds off
  # before it opens, so the ink continues from the outer contour.
  t1=A+(a1-A)*.738
  outer=beta([A,t1,a2,pt],m)

  inner=beta([pt,b,c,joint],m)
  arc=beta([mid,mid+31.*u,joint-11.*u,joint],m)
  v.path(pathxy(np.r_[outer,inner,arc[::-1],mid[None]-u*3,A[None]-u*5],True),self.bright if i==1 else coat)
  if i==1:
   g,h=s1,s2
   stripe=beta([pt,g,h,mid+u*3.85],m)
   v.path(pathxy(np.r_[stripe,arc,inner[::-1]],True),coat)
   accent=beta([pt,b,c,mid+27.*u],m)
   v.path(pathxy(np.r_[accent,arc[24:],inner[::-1]],True),self.low,0.,.713)
  else:
   g,h=s1,s2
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

def form(t,w,k):
 f=t*60.
 pl,pos,ax=loft.shift(t)
 a=S(t,39.174,39.556)
 A,j=tuft()
 b=pos+np.r_[A[:j+1],A[j:],A[:1]]*ax
 c=contour(w)
 d=lerp(b,c,a)
 guide=k
 if k>=10:k=6
 if k==0:return d,j,a,a,pos,ax
 fo=2348.3 if k!=4 else 2349.51
 finish=2368.55 if k!=4 else 2369.66
 if k>=5:
  fo=(2348.31,2348.73,2348.8,2348.42,2348.77)[k-5]
  finish=(2370.82,2370.66,2369.7,2369.55,2370.06)[k-5]
 advance=S(f,fo,finish)
 if k>=5:
  x=np.clip((f-fo)/(finish-fo),0.,1.)
  weight=.328 if guide<10 else .12 if guide<13 else .0
  advance=(1.-weight)*advance+weight*(x**3*(10.+x*(-15.+6.*x)))
 if guide>=28:guide=16
 if guide>=16:
  m,n,ratio=((3.,2.48,.151),(3.,3.,.153),(2.68,2.68,.158),(3.12,2.75,.165))[(guide-16)//3]
  u=min(1.,max(.0,(f-2347.4)/(2373.36-2347.4)))
  v=m/(m+n)
  advance=a+ratio*(u/v)**m*((1.-u)/(1.-v))**n
 # Retain the tangent at the tip and advance the narrow end. Keep the
 # material centre on its previous track even while the tips separate.
 q=advance
 s=c-b
 hinge=.5*(s[j]+s[j+1])
 x=np.r_[np.linspace(0.,1.,j+1),np.linspace(1.,.0,len(d)-j-1)]
 ext=(.26 if k in (6,7,9)else .295)if k>=5 else .344
 z=np.clip((x-1.+ext)/ext,0.,1.)
 lift=z*z*(3.-2.*z)
 d+=(s-hinge)*lift*(q-a)
 return d,j,a,q,pos,ax

def grin(self,when,model):
 v=self.v
 w=np.clip((self.stations+497)/821,0,1)
 h=np.clip((self.stations+481)/231.,0,1.)
 f=np.sin(np.pi*h)**2
 h=h*h*(3.-2.*h)
 scl=.054
 front=(.0+.293*h+scl*f+.12*np.sin(np.pi*w*1.57)+.08*np.sin(2*np.pi*w)).clip(0,1)
 band=np.clip(front,self.top,self.bottom)
 start=np.searchsorted(self.stations,-443)
 last=np.searchsorted(self.stations,-286.)
 blip=np.clip((self.stations+439.)/(self.stations[last]+439.),.0,1.)
 edges=band-.09-(.141+.048*event(v.t,40.69,.94))*blip**2.6
 simple=self.surface(np.clip(edges,self.top,self.bottom))
 curve=simple[max(self.start,start):last]
 # The left end is a free smile, not a tangent with the side of the
 # head. If the camera looks along the cheek, trim using projected
 # distance to the original contour to keep a little ivory there.
 cheek=np.r_[self.upper[:35],self.lower[:35]]
 dist=np.linalg.norm(curve[:14,None]-cheek[None],axis=2).min(axis=1)
 gap=self.stroke*3.09
 if dist[0]<gap:
  j=next((m for m,r in enumerate(dist)if r>=gap),len(dist)-1)
  k=sat((gap-dist[j-1])/max(dist[j]-dist[j-1],.00001))
  curve=np.r_[lerp(curve[j-1],curve[j],k)[None],curve[j:]]
 if model<37:
  base,hold,fade,level=((2356.8,2362.4,2374.,.71),(2357.6,2364.1,2375.,.81),(2356.15,2361.37,2372.8,.96))[(model-28)//3]
  alpha=level*e(when,base,hold,fade)
 else:
  inc,full,amount,start,end,reach=((2356.46,2365.8,.779,2357.1,2365.66,.43),
     (2356.17,2364.52,.822,2357.39,2364.24,.268),
     (2357.24,2366.2,.875,2357.68,2365.6,.11),
     (2357.04,2365.58,.816,2356.72,2362.31,.60))[(model-37)//3]
  alpha=amount*S(when,inc,full)
  # Give the complete ink back to the ventral cel once its pressure
  # is high enough to hide the end of the earlier stroke.
  alpha*=1.-S(when,2373.47,2375.)
  take=reach*(1.-S(when,start,end))
  if take>.0001:
   seg=np.r_[.0,np.cumsum(np.linalg.norm(np.diff(curve,axis=0),axis=1))]
   last=take*seg[-1]
   p=np.searchsorted(seg,last,side='right')
   origin=np.array([np.interp(last,seg,r) for r in curve.T])
   curve=np.r_[origin[None,:],curve[p:]]
 if alpha>.001:
  v.path(pathxy(curve),self.ink,self.stroke*1.19,alpha)
  if model<37:v.dot(*curve[-1],self.stroke*.67,self.ink,alpha)

def draw(v,t,w):
 f=t*60.
 k=pick
 if not k or not 2347.15<f<2376.997:return blue.drawcalf(v,t,w)
 d,j,a,fan,pos,axis=form(t,w,k)
 tx,ty,tz=39.174,39.556,39.731
 rim=pathxy(np.stack((d.real,d.imag),1),True)
 inks=lerp(abs(axis)*5.13,w.stroke,a)
 fin=S(t,tx+.098,tz-.063)
 me=fin
 g=silk(w,d,j) if (k>=5 and t<ty) else w
 if k>=5:
  fin=fin+(.034 if k==5 else .075 if k in (6,9) or k>=10 else .101)*e(f,2353.82,2363.1,2375.77 if k>=37 else 2376.99)
 if fan>0.:
  x,y=.5*(w.upper[-1]+w.lower[-1])
  joint=.5*(d[j]+d[j+1])
  with v.at(*xy(joint),fan):
   v.c.translate(-x,-y)
   fl=copy(w)
   step=e(f,2348.,2355.3,2368.1)
   fl.bright=mix(w.bright,cotton.FROST,step)
   fl.mid=mix(w.mid,0xffffd5aa,(.467 if k>=5 else .81)*step)
   fl.low=mix(w.low,0xfffcb677,(.42 if k>=5 else .83)*step)
   fl.stroke=w.stroke+min(8.4,.876/max(.01,fan))*step
   if k>=10:
    fl.ink=mix(w.ink,0xff967453,(1.-S(f,2350.,2358.24))*.58)
   if k>=28:blend(v,S(f,2350.9,2355.4),lambda v:two(fl,f,k))
   else:two(fl,f,k)
  if fin>.001:
   with v.at(*g.skin(-121.,.12),fin):
    v.c.translate(*(-w.skin(-121.,.12)))
    w.fin(1)
   q=dorsal(w);pivot=q[0]
   bounded(v,pivot+(q-pivot)*me,w.bright,w.ink,w.stroke*me)
 if t>=ty:v.path(w.outline,w.bright)
 else:v.path(rim,mix(cotton.FROST,C,a))
 if t<ty:
  hold=coating(t)
  lid=1.-S(t,39.239,39.597)
  with v.at():
   v.clipshape(rim)
   with v.at(*xy(pos),abs(axis),degrees(phase(axis))):candy.tuft(v,hold)
   gleam(v,d,a,abs(axis),w.scale,t)
  candy.trim(v,rim,hold*lid)
 if t<tx+.077:
  with v.at(*xy(pos),abs(axis),degrees(phase(axis))):
   v.c.translate(*(-cotton.CENTER))
   cotton.folds(v,1.-S(t,tx-.054,tx+.077))
 show=S(t,39.345,39.585)
 with v.at():
  v.clipshape(rim if t<ty else w.outline)
  if k<5:g=silk(w,d,j)if 39.287<t<ty else w
  if k>=28 and 2356.11<f<2375.:grin(g,f,k)
  blend(v,show,lambda v:g.abdomen())
  gaze=S(t,39.289,39.413)
  if k>=5:
   start=2354.83 if k>=10 else (2353.7,2354.9,2356.2,2353.3,2355.42)[k-5]
   gaze=S(f,start,start+8.73)
  blend(v,gaze,lambda v:g.eye())
 if t<ty:
  arc=np.r_[d[:j+1][::-1],d[j+1:][::-1]]
  v.path(pathxy(np.stack((arc.real,arc.imag),1)),N,inks)
 else:v.path(pathxy(np.r_[w.upper[::-1],w.lower]),N,inks)
 if fin>.001:
  bank=.12
  if k>=10:bank+=.226*(1.-S(f,2358.1,2372.21))
  with v.at(*g.skin(-121.,bank),fin):
   v.c.translate(*(-w.skin(-121.,bank)))
   if k>=5 and f<2371.49:
    arm=copy(w)
    s=1.-S(f,2357.45,2371.49)
    arm.mid=mix(w.mid,0xffffdba7,s)
    arm.bright=mix(w.bright,cotton.FROST,s)
    arm.low=mix(w.low,0xfffcb677,s)
    arm.stroke=w.stroke+min(5.5,1.36/max(.001,fin))*s
    if k>=10:
     w0=1.-S(f,2356.36,2368.18)
     arm.ink=mix(w.ink,0xffb58464,w0*.746)
     arm.stroke=w.stroke+min(3.4,.767/max(.001,fin))*s
     blur=S(f,2356.15,2361.4 if k<13 else 2363.08)
     blend(v,blur,lambda v:arm.fin(-1))
    else:arm.fin(-1)
   else:w.fin(-1)
def install():loft.drawcalf=draw
