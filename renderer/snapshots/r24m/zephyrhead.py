"""The wind arrives at the face before it lifts the outer locks."""
from stagebody import *
from acting_curves import Curve as K
from indicate import xy,turn,keys
from breezy import breath

INK=0xff142546
CHEEK=0xfffcead8
PIN=728.+243.j

def croon(v,k,open_,elong=1.):
 # Fixed lip at the front. The corner turns up towards the lifted cheek.
 # Mouth in tangent coordinates of the profile, no lipstick outline.
 g=open_
 w=(28.1+14.2*k+1.34*g)*elong
 h=20.5*g
 with v.at(372.,370.1,1.,16.6):
  y=-2.24-5.24*k
  high=2.24-1.77*g
  edge=shape((-.52,-1.2),
      (.36*w,high,.8*w,y+4.,w,y-1.48),
      (w+.3,y+2.,.58*w,y+1.7*h+4.,6.,h+2.1),
      (3.,h+1.68,1.6,.43*h+1.4,-.52,-1.2),())
  v.path(edge,INK)
  # Taper the seam at both corners with the same stroke weight as her lashes.
  v.curve([(-1.86,-1.4),(.22*w,.16+high,.82*w,y+3.5,w+.71,y-1.74),
       (.9*w,y+2.6,.42*w,4.8+high,-.42,1.08),()],INK)
  if h>.78:
   with v.at():
    v.clipshape(edge)
    # Inset along the jaw side preserves a dark line where the mouth meets the chin.
    v.curve([(6.3,high+2.16),
     (.49*w,high+2.74,.72*w,y+4.8,w-5.83,y+4.13),
     (w-7.29,y+3.68,.58*w-1.38,y+1.70*h-.32,7.92,h-.04),
     (5.1,h-1.24,4.24,h*.39+2.94,6.3,high+2.16),()],0xfffa543b,0,S(h,2.,8.))

@lru_cache(1)
def original():return imagefile('maris')
@lru_cache(8)
def portrait(k,g,elong=1.):
 if g<0:return original()
 def layer(v,im):
  v.c.drawImage(im,.0,.0)
  v.curve([(367.2,365.3),(388.,363.7,414.,373.,416.,383.9),
     (413.,398.,382.,396.,368.3,390.),(365.,383.,366.7,373.,367.2,365.3),()],CHEEK)
  croon(v,k,g,elong)
 return matte(original(),layer)

# Two gusts interrupted by the quiet syllable "zai". Values are in absolute song time.
RAISE=K(63.83,-3.93,64.312,-3.53,64.755,-1.08,65.211,1.486,
    65.432,1.53,65.945,1.163,66.26,.624,66.821,-.73,67.316,-1.23)
INHALE=K(63.9,.0,64.275,.16,64.811,.855,65.264,1.,65.524,.944,
    65.956,.48,66.62,.027,67.21,.0)
SMILE=K(64.14,.12,64.633,.194,65.063,.337,65.264,.31,65.451,.335,
    65.921,.794,66.232,.867,66.64,.73,67.3,.62)
SOFT=K(64.06,.0,64.676,.0,65.179,.095,65.42,.07,65.711,.49,
    66.045,.759,66.277,.705,66.638,.059,66.766,.0,67.27,.0)
WIND=K(63.46,.19,63.86,.095,64.143,.266,64.496,.804,64.688,.858,
   64.977,.489,65.416,.062,65.743,.338,65.973,.829,66.192,.794,
   66.822,.024,67.322,.113)
DT=1./480.
@lru_cache(8)
def impulses(rhythm=1.):
 # The head provides the moving frame. Locks further from their root
 # have more inertia and lower natural frequencies.
 w=np.array((25.2,19.6,15.48,12.81,10.15,8.76,6.77))*rhythm
 loss=np.array((.76,.714,.68,.63,.601,.588,.547))
 u=w*0.;vel=u.copy()
 m=63.29
 out=[]
 for i in range(2203):
  t=m+i*DT
  drive=-.194*RAISE(t)-.048*INHALE(t)
  dest=drive+1.06*WIND(t)
  if not i:u[:]=dest
  vel+=DT*(w*w*(dest-u)-2.*loss*w*vel)
  u+=vel*DT
  out.append(u.copy()-drive)
 return m,np.array(out)
def breeze(t,rhythm=1.):
 start,w=impulses(rhythm)
 h=(t-start)/DT
 j=max(0,min(int(h),len(w)-2))
 return lerp(w[j],w[j+1],sat(h-j))
class Pose:
 def __init__(self,t,rhythm=1.,intensity=1.):
  self.t=t;lift=INHALE(t)
  self.wind=breeze(t,rhythm)*intensity
  self.smile=SMILE(t)
  self.lips=SOFT(t)
  sternum=local(568.,1020.,-28.)
  self.rib=Bone(sternum,Rxyz(.727*lift,-1.3*lift,.32*lift-.19),
        sternum+vec(-1.63,-4.33,1.81)*lift)
  self.head=self.rib.joint(local(591.,534.,1.),Rxyz(.245-.554*lift,1.18*lift-.76,RAISE(t)))

class Gust:
 def __init__(self,x,y):
  self.x=x;self.y=y
  r=((x-562.)/229.)**2+((y-294.)/253.)**2
  head=120.*np.maximum(1.-r,.0)**.816
  tip=31.*np.exp(-.5*(((x-395.)/69.)**2+((y-350.)/112.)**2))
  loose=smooth(np.hypot(x-PIN.real,y-PIN.imag),68.,168.)
  mask=smooth(y,607.,453.)*loose
  self.top=smooth(y,204.,9.)*loose
  self.left=smooth(x,565.,360.)*smooth(y,308.,227.)*loose
  self.right=smooth(x,761.,1237.)*mask
  self.low=smooth(y,406.,544.)*smooth(x,659.,833.)*smooth(y,601.,557.)
  self.ring=smooth(x,917.,1125.)*smooth(y,362.,249.)*smooth(y,88.,189.)
  self.wave=smooth(y,328.,440.)*smooth(x,950.,1116.)
  self.cheek=smooth(abs(x-504.),106.,35.)*smooth(y,288.,332.)*smooth(y,421.,363.)
  self.eyelid=smooth(abs(x-504.),83.,39.)*smooth(y,248.,283.)*smooth(y,363.,306.)
  self.brow=smooth(abs(x-512.),79.,39.)*smooth(y,155.,198.)*smooth(y,280.,233.)
  self.jaw=smooth(x,543.,427.)*smooth(y,365.,434.)*smooth(y,540.,469.)
  self.neck=smooth(y,464.,622.)
  self.collar=smooth(x,761.,989.)*smooth(y,926.,788.)*smooth(y,574.,684.)
  self.cloth=smooth(x,591.,386.)*smooth(y,854.,1008.)
  self.chest=smooth(y,569.,710.)*smooth(y,992.,740.)
  z=32.+head+tip+45.*(1.-loose)-49.*self.left-94.*self.top
  z-=128.*self.right+65.*self.low+57.*self.ring
  shoulder=128.*np.exp(-.5*(((x-717.)/128.)**2+((y-783.)/216.)**2))
  z=lerp(z,69.+shoulder-144.*self.collar-119.*self.cloth,self.neck)
  self.rest=local(x,y,z)
 def place(self,q):
  p=self.rest.copy();a,b,c,d,e,f,g=q.wind
  m=q.smile
  p[...,0]+=3.22*a*self.top+5.14*b*self.left+12.87*d*self.right+6.1*c*self.low
  p[...,1]-=3.15*a*self.top+6.24*b*self.left+41.71*e*self.right+13.5*c*self.low
  p[...,2]+=6.28*a*self.top-11.73*b*self.left-18.76*e*self.right-5.5*d*self.low
  p[...,0]+=self.ring*(6.32*f-2.473*d)+self.wave*(5.36*e-1.914*d)
  p[...,1]-=self.ring*(22.81*g-9.27*d)+self.wave*(25.931*f-17.31*d)
  p[...,2]+=self.ring*(17.46*f-2.56*e)-self.wave*10.7*g
  p[...,0]+=self.eyelid*1.09*m-.96*self.jaw*q.lips
  p[...,1]+=self.jaw*3.78*q.lips-self.cheek*2.69*m-self.eyelid*1.27*m-2.96*self.brow*INHALE(q.t)
  p[...,2]+=self.cheek*2.713*m
  p[...,0]+=.317*self.collar*d-(.94-4.716*f)*self.cloth-1.433*self.chest*INHALE(q.t)
  p[...,1]-=self.collar*18.33*f+self.cloth*1.84*d+self.chest*3.4*INHALE(q.t)
  p[...,2]+=self.collar*10.43*d+14.28*self.cloth*e+self.chest*4.1*INHALE(q.t)
  return lerp3(q.head(p),q.rib(p),self.neck)

class Surface(Material,Gust):
 def __init__(self,step=6.31):
  Material.__init__(self,original(),(282,0,1298,1024),step)
  Gust.__init__(self,self.x,self.y)
 def act(self,v,q):
  self.draw(v.c,self.place(q),portrait(q.smile,q.lips),pm(C),sampler('linear'))
@lru_cache(3)
def player(step=6.31):return Surface(step)
@lru_cache(100)
def site(z):return Gust(z.real,z.imag)
def trace(q,z):return complex(*project(site(z).place(q)))
