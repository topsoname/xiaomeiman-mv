"""An impact on the free surface in the day jar. Each new disturbance
runs away from its own point of contact. All lengths in local glass units.
"""
from paper import *
from seawater import INNER,TOP
from functools import lru_cache

WET=0xff76afe9
TINT=0xffb4dffd
HALO=0xffd7eeff
SKY=0xffa2d5ff
GOLD=0xffffcb5b

@lru_cache(32)
def times(n):
 return np.linspace(0.,1.,n)
class Pool:
 def __init__(self,m,t,cues,lanes):
  self.m=m;self.t=t
  self.now=t-cues[0]
  self.depth=max(0.,TOP-m.h)
  self.wave=[]
  self.lanes=lanes
  self.first=lanes[0]
  for i,c in enumerate(cues):
   age=t-c
   if -.012<age<.48:
    amp=(10.,12.,9.,12.,10.,13.)[i]
    r=22.+365.*age
    w=S(age,-.012,.046)*(1.-S(age,.068,.48))
    self.wave.append((i,age,lanes[i],r,amp*w))
  self.amount=S(self.depth,.11,21.)
  # Spread the puddle out from the first flower before it reaches the glass.
  self.grow=1.-(1.-res(self.now,-.009,.089))**2.03
  self.C=cos(m.delta);self.S=sin(m.delta)
  self.liquid=m.fill>.000015 and self.grow>0
 def waveheight(self,x):
  k=np.maximum(0.,1-(x/226.)**2)
  y=np.cos(.021*x+4.1*self.now)*4.9
  for i,age,x0,r,a in self.wave:
   dx=np.abs(x-x0)-r
   y=y-a*np.cos(dx*.072)*np.exp(-(dx/48.)**2)
  return k*y*self.amount
 def elev(self,x):
  # Project a point in the water plane. For the small angles used here
  # evaluate the wave at the local x-coordinate of the plane, not the cup.
  X=(x-self.m.h*self.S)/self.C
  return (self.m.h+self.waveheight(X)-x*self.S)*self.m.cb/self.C
 def section(self):
  if not self.liquid:return []
  slices=self.m.section(wave=self.waveheight)
  if self.grow>.999999:return slices
  g=self.grow
  p=np.array([self.first,self.m.h*self.m.cb])
  return [((back-p)*g+p,(front-p)*g+p) for back,front in slices]
 def body(self,v):
  if not self.liquid:return
  m=self.m
  waves=self.section()
  with v.at():
   v.clipshape(polygon(m.silhouette(INNER)))
   for back,front in waves:
    if self.grow<.999999:
     # The meniscus is free to move but the foot of the pool is level on
     # the flat base. Round the two low corners while the sheet expands.
     a=times(len(front))*2.-1.
     x=front[:,0]
     q=1.-a*a
     floor=(TOP+2.)*m.cb+(229.*self.grow*m.sb)*np.sqrt(np.maximum(0.,q))
     low=back[:,1]+np.maximum(0.,floor-back[:,1])*(1.-np.exp(-17.*q))
     v.poly(np.r_[back,np.c_[x,low][::-1]],WET,close=True)
    else:
     f,g=back[0],back[-1]
     slope=sin(radians(m.lean))
     poly=np.vstack([(-620,f[1]-slope*(620+f[0])),back,
                     (620,g[1]+slope*(620-g[0])),(620,522),(-620,522)])
     v.poly(poly,WET,close=True)
    v.poly(np.r_[back,front[::-1]],TINT,0,.92,True)
    v.poly(front,C,3.9*self.grow,.96)
    v.poly(back,C,2.73*self.grow,.79)
    if self.grow>.12:self.rings(v)
 def rings(self,v):
  for i,age,x0,r,w in self.wave:
   z=event(age,-.007,.329)**.51
   if z<.010:continue
   # Short reflected dashes on the near and far sides of the ring.
   for a,b,size in ((.36,1.38,3.65),(1.60,1.77,3.9),(3.55,4.36,3.1)):
    an=lerp(a,b,times(27))
    x=x0+r*np.cos(an)
    y=self.elev(x)+r*self.m.sb*np.sin(an)
    pts=np.c_[x,y]
    v.poly(pts,C,size*z,.98)
# Two unequal arcs for each small impact. Both beads accelerate together
# and return to the local water level, even while the level is rising.
from dataclasses import dataclass
DURATIONS=((.104,.219),(.189,.128),(.117,.189),(.149,.213),(.206,.134),(.158,.124))
RANGE=((70.,117.),(103.,58.),(83.,81.),(84.,102.),(104.,89.),(92.,64.))
GRAVITY=11600.
@dataclass(frozen=True)
class Launch:
 i:int
 side:int
 t:float
 dt:float
 x0:float
 y0:float
 x1:float
 y1:float
 radius:float
 def xy(self,q):
  return (lerp(self.x0,self.x1,q),
          lerp(self.y0,self.y1,q)-.5*GRAVITY*self.dt**2*q*(1.-q))
 def draw(self,v,pool,mode=1):
  t=pool.t
  q=(t-self.t)/self.dt
  if q<=0. or q>1.44:return
  s=self.side
  X,Y=self.xy(q)
  if q<1.:
   w=self.radius*S(q,0.,.153)
   cx=self.x0-12.*s+.318*(X-self.x0)
   cy=pool.elev(cx)
   start=S(q,.028,.246)
   crest=1.-S(q,.191,.457)
   if mode in (1,3,4) and crest>.002:
    ex,ey=(X-cx)*s,(Y-cy)*crest
    r=1.05*w*crest
    dx=(12.*crest+8.)*S(q,0,.129)
    ex*=1.-.33*(1.-crest)
    with v.at(cx,cy,s,0,1.):
     path=[(-dx,2.),(3.,ey*.04,ex-2.25*r,ey*.86,ex-r*.65,ey-.47*r),
      (ex+r*.04,ey-1.62*r,ex+1.89*r,ey-.82*r,ex+.89*r,ey+.64*r),
      (ex+r*.12,ey*.71,ex-1.72*r,ey*.05,dx+ex,2.2),
      (ex-5.,4.,2.,6.,-dx,2.),()]
     ink=WET if mode in (1,4) else U
     v.curve(path,ink,0,crest)
     v.curve([(ex-.48*r,ey+2),(ex-12.,ey*.59,8.,ey*.3,1.,1.)],TINT,3.75*crest,start*crest)
   # After the separation the bead keeps its projected diameter all the
   # way to the water. Only the vertical dimension flattens on contact.
   if mode:
    h=1.-.89*S(q,.90,1.)
    fade=S(q,.139,.289) if mode in (1,3,4) else 1.
    with v.at(X,Y,1.,0,h):
     v.oval(0,0,w*2.,w*2.21,WET if mode in (1,2,4) else U,fade)
     v.dot(-w*.25,-w*.34,w*.33,C,fade)
  if q>.934:
   k=event(q,.934,.50)**.61
   xx=self.x1+np.cos(times(25)*pi*.94+.09)*(8.+66.*(q-.93))
   yy=pool.elev(xx)+np.sin(times(25)*pi*.94+.09)*4.8
   v.poly(np.c_[xx,yy],C,3.15*k)
def launch(maker,i,j):
 s=2*j-1
 duration=DURATIONS[i][j]
 origin=16.4 if i%2==0 else 9.
 tx=(-.008 if i else -.002)+(.006 if j==i%2 else 0.)
 begin=maker(tx)
 end=maker(tx+duration)
 src=begin.lanes[i]
 x0=src+s*origin
 x1=src+s*RANGE[i][j]
 return Launch(i,s,begin.t,duration,x0,float(begin.elev(x0)),x1,float(end.elev(x1)),5.76+(duration-.127)*39.)
