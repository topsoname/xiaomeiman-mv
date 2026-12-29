"""The moon on the water. Draw the continuous wet edge of the near fin
before the already photographed drops take over at the tip.
"""
from functools import wraps,lru_cache
from paper import S
import skia as sk
import numpy as np,cv2
from lamplight243 import knots,uv
from voyage_whale import Whale,pathxy
from soundings import Channel
from breakwater import Swell
from fanwater import G
from voyage import swim_pose,noise
from math import sin,hypot
from oa_spray import beads,ref
def sea(f):
 return Swell(Channel(f/60.))
T=np.linspace(.0,1.,49)
def rim(m):return knots(m,-1,T,1.)
def at(edge,u):
 y=min(48.,max(.0,u*48))
 i=min(47,int(y))
 return edge[i]+(y-i)*(edge[i+1]-edge[i])
def origin(s):
 return np.array((s.ch.pan,s.level))
@lru_cache(80)
def start(t,u):
 s=sea(10000+t)
 p=at(rim(swim_pose(None,s.ch.b)),u)
 return p-origin(s)
def spit(t,s,t0=22.6,u=.872,xy=.635,y=.482):
 h=t-t0
 p=start(t0,u)
 v=(start(t0+.04,u)-start(t0-.04,u))/.08
 v=v*np.array((xy,y))+[1.63,1.19]
 return p+origin(s)+[.0,3.48]+h*(v+[.0,.5*G*h/3600.])
@lru_cache(1)
def landing():
 a,b=30.,43.
 for _ in range(25):
  u=.5*(a+b)
  s=sea(10000+u)
  x,y=spit(u,s)
  if s.level_at(x)>y:a=u
  else:b=u
 u=.5*(a+b)
 s=sea(10000+u)
 x,y=spit(u,s)
 return u,x-s.ch.pan
def cells(m,s,t):
 size,wait=.937,1.128
 edge=rim(m)
 # Two wells damp the rolling edge. Each drains along the lower camber.
 # te = first emergence, ts = split of the lifting veil, tip = last wet point.
 segs=((.776,.872,13.6,19.13+.64*wait,22.6,10.1,32.),(.917,.985,16.4,23.38+wait,27.08,12.4,39.))
 # Local scalar field only. Reproject the iso-line onto the original vector plate.
 scale=1.65
 mx,my=at(edge,1.)
 x0,y0=int(mx-168),int(my-69)
 x=np.arange(x0,x0+234,1./scale,dtype=np.float32)[None,:]
 y=np.arange(y0,min(y0+226,1060),1./scale,dtype=np.float32)[:,None]
 crest=np.interp(x,s.x,s.crest).astype(np.float32)
 lower=np.interp(x,*edge.T).astype(np.float32)
 field=np.zeros((len(y),x.shape[1]),np.float32)
 def spread(z):return np.exp(-np.minimum(z,22.))
 def bulb(X,Y,w,h,b,slip=.0):
  field[:]+=b*spread((((x-X)-(y-Y)*slip)/w)**2+((y-Y)/h)**2)
 for i,(ua,ub,te,ts,tip,r,w) in enumerate(segs):
  wet=S(t,te-1.,te+2.1)*(1.-S(t,tip-1.5,tip+2.33))
  load=1.-S(t,te+.5,ts+.83)
  cross=S(t,te-2.,tip+2.)
  u=ua+(ub-ua)*cross
  X,Y=at(edge,u)
  if i:wet=S(t,te-1.,te+2.1)*(1.-S(t,tip-1.26,tip+2.1))
  # The other foot follows the moving crest while the attached part slides
  # with the rotating blade. The slack neck is caught in between.
  base=te+1.
  root=start(base,ua)[0]+s.ch.pan
  if i==1:root+=2.7
  bot=root*.749+X*.251+1.47
  wave=s.level_at(bot)
  arc=max(0.,wave-Y)
  if wet>.00001:
   if i==1:
    X-=3.774*S(t,ts-3.,tip)*(1.-S(t,tip+.71,tip+1.65))
   a=w*(.206+.794*load**.89)*size
   b=r*(.304+.261*load)*size
   field+=wet*1.96*spread(((x-X)/a)**2+((y-lower-1.12)/b)**2)
   bulb(X,Y+1.485,r*size*.755,r*size*.719,1.398*wet)
  foot=S(t,te-1.1,te+2.)*(1.-S(t,ts+.84,ts+5.77))
  if foot>.0001:
   field+=foot*1.754*spread(((x-bot)/((17.+w*.35*load)*size))**2+((y-crest)/((3.5+2.46*load)*size))**2)
   bulb(bot,wave,1.22*r*size,.743*r*size,1.66*foot)
  bind=S(t,te-1.,te+1.7)*(1.-S(t,ts-3.67,ts+2.47))
  if te-1.<t<ts+3.812:
   frac=np.clip((y-Y)/max(4.,arc),.0,1.)
   neck=frac*(1.-frac)
   slant=bot-X
   lee=(1.-frac)*X+frac*bot-19.*neck
   width=r*(.381+1.13*(frac-.49)**2+.784*load)*size
   # As the throat parts, each tip retracts into a bead of its own.
   # Nothing on the receding side is held to the fin.
   power=1.78*bind
   profile=((x-lee)/width)**2+(np.maximum(.0,np.maximum(y-wave,Y-y))/5.78)**2
   field+=power*spread(profile)
   neck=S(t,ts-3.52,ts-.27)*(1.-S(t,ts+.36,ts+3.808))
   if neck>.0001:
    rise=neck**.87
    radius=r*size
    k0=.265*rise
    k1=.319*rise
    bulb(X+k0*(slant-13.),Y+k0*arc,radius*.562,radius*.601,2.21*rise,(slant-9.)/max(24.,arc))
    bulb(bot-k1*(slant+10.),wave-k1*arc,radius*.705,radius*.814,2.41*rise,(slant+5.)/max(36.,arc))
 # Match the old trajectory before it reaches full radius. Neither its
 # light nor its impact on the deeper plane needs a second pass.
 if 25.68<t<31.66:
  d=beads()[5]
  z=d.at(s.t-d.t)+ref(s.t)
  ink=S(t,25.68,27.79)*(1.-S(t,29.37,31.17))
  tipx,tipy=edge[-1]
  roll=S(t,26.17,28.69)
  bulb(tipx-5.89+roll*(z.real-tipx+5.89),tipy+5.23+roll*(z.imag-tipy-5.23),8.446*size,6.547*size,2.18*ink,.21)
 if 20.3<t<42.25:
  X,Y=spit(t,s)
  p=S(t,20.3,22.45)*(1.-S(t,40.77,42.25))
  h=t-22.6
  bulb(X,Y,6.78*size/(1.+.0048*abs(h)),6.723*size+.146*abs(h),2.11*p,-.10)
 # The new small bead enters the closer wave. It flattens into its
 # light rim without adding an extra concentric impact ring.
 if 36.4<t<49.:
  tick,xh=landing()
  d=t-tick
  xh+=s.ch.pan-3.36*(1.-np.exp(-max(.0,d)*.58))
  b=S(d,-1.53,.64)*(1.-S(d,1.04,6.98))
  if b>.0002:
   r=7.51+9.83*S(d,-1.21,6.84)
   h=4.4
   k=1.+.071*d
   field+=2.21*b*spread(((x-xh)/r)**2+((y-crest-.23)/(h/k))**2)
 return x0,y0,scale,field
def silhouettes(data,cut=1.):
 x0,y0,scale,z=data
 path=sk.Path()
 path.setFillType(sk.PathFillType.kEvenOdd)
 if z.max()<=cut:return path
 contours,_=cv2.findContours(np.uint8(z>=cut),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
 y,x=np.gradient(z)
 solve=np.stack((z,x,y),axis=-1)
 # Preserve the tiny protected air cell between the two tethers.
 for c in contours:
  if len(c)<5:continue
  xy=c[:,0].astype(float)
  for _ in range(2):
   v=uv(solve,xy)
   d=(cut-v[:,0])/(.00001+v[:,1]**2+v[:,2]**2)
   xy+=np.clip(d[:,None]*v[:,1:],-.91,.91)
  for _ in range(4):
   xy=(np.roll(xy,1,axis=0)+2.*xy+np.roll(xy,-1,axis=0))*.25
  p=(x0,y0)+xy[::2]/scale
  path.addPath(pathxy(p,True))
 return path
def argent(s,X,Y):
 # The 46th reflection of the moon in voyage.pool is behind the drop.
 a,b,h,z=noise(71,4,816)[45]
 ch=s.ch;u=ch.u;d=b**1.6
 k=.13+.87*(.5+.5*sin(u*(2.2+h*1.6)+a*29))
 x=ch.mx+(a-.5)*(320+413*d)+33*sin(z*25+u*1.8)-(266*ch.f-395*ch.p)*d*.31
 y=ch.horizon+8+768*d+6*d*sin(u*3+h)
 w=(31+68*z+125*d)*k
 return (1.-S(hypot(max(.0,abs(X-x)-.5*w),Y-4.-y),2.,11.))*(.54+.46*k)
def draw(m,f):
 s=sea(f);data=cells(m,s,f-10000.)
 pen=m.v
 t=f-10000.
 a=.954
 path=silhouettes(data)
 if path.isEmpty():return
 end=S(t,36.37,40.54)
 pen.path(path,0xfffffaf0,.0,a*(.886+.114*end))
 with pen.at():
  pen.clipshape(path)
  with pen.at(-2.23,-1.44):pen.path(path,0xff75ace5,.0,.914*a*(1.-end*.847))
  pen.path(silhouettes(data,1.697),0xffa6dbf9,.0,.612*a*(1.-end*.638))
  if 21.7<t<39.5:
   X,Y=spit(t,s)
   glint=argent(s,X,Y)*S(t,21.7,24.45)*(1.-S(t,32.,39.5))
   pen.oval(X-.3,Y-2.36,15.,12.5,0xffffdf9d,glint*.598)
   pen.oval(X+1.33,Y-2.41,4.48,3.17,0xfffff9e4,.816*S(t,21.7,24.4)*(1.-S(t,37.47,39.5)))
def install():
 prev=Whale.fin
 if getattr(prev,'_veil352',False):return
 @wraps(prev)
 def film(m,i):
  f=60.*m.v.t
  if i<0 and type(m) is Whale and 10010.<f<10049.:draw(m,f)
  return prev(m,i)
 film._veil352=True
 Whale.fin=film
