"""Draw the water in sheets, in strings, then in separate beads.
Each fingertip of the fan is a succession of ballistics. Catch them
on the same moving wave, including their camera-space displacement."""
from graphics import *
from breakwater import Swell
from soundings import Channel,CUT
from voyage import swim_pose,PALE
from voyage_whale import pathxy
G=1584.

@lru_cache(maxsize=280)
def wave(t):
 return Swell(Channel(t+CUT))

def water(t,x):
 s=wave(t)
 level=s.level_at(x)-s.level if s.live else 0.
 return s.ch.pan,level
def birth(t,side):
 q=swim_pose(None,t)
 X,Y=np.r_[q.upper,q.lower[::-1]].T
 s=wave(t)
 d=Y-np.interp(X,s.x,s.crest)
 j=np.flatnonzero(d[1:]*d[:-1]<=0)
 a=d[j]/(d[j]-d[j+1])
 x=X[j]*(1.-a)+a*X[j+1]
 return float(x.min() if side<0 else x.max())

class Bead:
 def __init__(self,t,x,reach,span,rad,lit=False):
  self.start=t;self.end=t+span
  self.span=span;self.r=rad
  self.x=x
  self.gold=lit
  p,self.h=water(t,x)
  self.org=x-p
  self.target=x+reach
  f,out=water(self.end,self.target)
  self.vx=((self.target-f)-self.org)/span
  self.vy=(out-self.h)/span-.5*G*span
 def locate(self,s):
  t=s.t
  dt=t-self.start
  x=self.org+s.ch.pan
  if dt<=0:return complex(x,s.level_at(x)+2.)
  x+=self.vx*dt
  return complex(x,s.level+self.h+dt*(self.vy+.5*G*dt))
 def draw(self,v,s,k=1.,top=True):
  t=s.t
  if not self.start<t<self.end+.165:return
  if t>=self.end:
   l=(t-self.end)/.16
   x=self.target+s.ch.pan-wave(self.end).ch.pan
   if not (0<=l<1.):return
   y=s.level_at(x)
   r=2.5*self.r
   for j in (-1.,1.):
    v.dot(x+j*r*.5*l,y-r*4*l*(1-l),self.r*.47*sqrt(1.-l),C)
   return
  p=self.locate(s)
  a=(t-self.start)/self.span
  r=self.r*k*S(a,0.,.083)
  if r<=.03:return
  sh=(1.-S(a,.08,.41))*1.13+.79*S(a,.63,1.)
  if self.gold and a>.27:
   glow=event(a,.27,.73)
   v.star(p.real,p.imag,r*2.66*glow,P,1,11+27*a,1.32)
   v.dot(p.real,p.imag,r*.61,C)
  elif self.gold:v.dot(p.real,p.imag,r*lerp(1.,.61,S(a,.08,.27)),C)
  else:
   speed=self.vy+G*(t-self.start)
   with v.at(p.real,p.imag,1.,degrees(atan2(speed,self.vx))):
    v.oval(0.,0.,2*r*(1.+sh*.64),2*r/(1.+sh*.34),C if top else PALE)
    if self.r>6.8:v.oval(.02*r,.27*r,.913*r,.397*r,L,S(self.r,6.8,8.)*S(a,.245,.452))

def taper(v,pts,width,lit,active,direction):
 # Stroke a continuous profile. Join the two lips to the surface along
 # its actual slope, with a wide concave foot at the bottom.
 edge=np.gradient(pts)
 normal=-1j*direction*edge/np.maximum(.005,np.abs(edge))
 if active:
  k=np.clip((pts.imag-pts[-1].imag+31.)/31.,0.,1.)
  r=k*k*(3.-2.*k)
  normal=(1.-r)*normal+r*direction
 def poly(a,b,tone):
  p=pts+normal*a
  q=pts+normal*b
  if active:
   for z in (p,q):
    z.imag[:]=z.imag+r*(np.interp(z.real,active.x,active.crest)-pts[-1].imag)
  if active:
   u=np.linspace(p[-1].real,q[-1].real,45)
   base=u+1j*(np.interp(u,active.x,active.crest)+1.)
   path=np.r_[p,base,q[::-1]]
  else:path=np.r_[p,q[::-1]]
  v.path(pathxy(np.c_[path.real,path.imag],True),tone)
 poly(-width,width,L)
 poly(-width*lit,width,C)

def spine(v,f,s):
 t=s.t
 if t<f.t or t>f.t+.58*f.span:return
 A=f.beads
 time=t-f.t
 q=time/f.span
 decay=1.-S(q,.109,.442)
 fall=.298
 end=4*sat((time/.243)**(1./1.15))
 if end<.008:return
 attach=1.-S(time,.206,fall)
 j=0
 while j<4 and t>A[j+1].start:j+=1
 x=A[j].org+s.ch.pan
 if j<4:x=lerp(x,A[j+1].org+s.ch.pan,end-j)
 else:x+=f.s*28*(time-.243)
 foot=complex(x,s.level_at(x)+.94)
 pts=[a.locate(s) for a in A[:j+1]]
 if j<4 or attach>0.:
  if abs(foot-pts[-1])<.2 and j>0:pts[-1]=foot
  else:pts.append(foot)
 if len(pts)<2:return
 segments=len(pts)-1
 g=np.linspace(0.,float(segments),segments*14+1)
 index=np.minimum(g.astype(int),segments-1)
 r=g-index
 t0=np.r_[2*pts[0]-pts[1],pts,2*pts[-1]-pts[-2]]
 a,b,c,d=(t0[index+z] for z in range(4))
 # Centripetal tangents. A short segment must not reverse an old one.
 ab=np.abs(b-a)
 bc=np.abs(c-b)
 cd=np.abs(d-c)
 T0=(c-a)*bc/np.maximum(.01,bc+ab)
 T1=(d-b)*bc/np.maximum(.01,cd+bc)
 P=b+T0*r+(3*(c-b)-T1-2*T0)*r*r+(2*(b-c)+T1+T0)*r*r*r
 coord=g.copy()
 if j<4:coord=np.minimum(g,j)+(end-j)*np.maximum(0.,g-j)
 hue=(1.-S(q,.116,.34))
 material=np.minimum(coord,4.)*.25
 neck=np.sin(np.pi*coord)**2
 # Divide from the tip down. Join width has zero slope at each bead.
 w0=np.interp(coord,np.arange(5),[a.r for a in A])*.793
 w0=.84*w0+f.w*(.092*material+.42*material**1.65)*decay
 split=np.clip((q-(.145+.034*index))/.166,0.,1.)
 w0*=np.maximum(0.,1.-(.28+1.45*split*split*(3.-2.*split))*neck)
 w0*=np.clip((.305+.034*coord-q)/.079,0.,1.)
 # Contract the little free ends back into the round droplets after separation.
 line=np.clip(1.-np.maximum(q-.216-.034*coord,0.)*12.6,0.,1.)
 w0*=np.clip((.49*line-np.abs(coord-np.rint(coord)))*3.+line**3,0.,1.)
 if j==4 and attach>0.:
  w0*=1.-np.maximum(0.,g-4)*(1.-attach)
 H=abs(pts[0]-foot)
 # The base expands onto the moving surface, never across the skyline.
 if attach>0.:
  base=np.clip(1.-np.abs(P.imag-foot.imag)/(max(11.,min(H*.526,49.))),0.,1.)
  w0+=f.w*2.4*attach*base**3.24
 w0*=S(time,0.,.084)
 if w0.max()>.021:
  taper(v,P,w0,.29-.44*hue,s if attach>0. else None,f.s)

class Finger:
 def __init__(self,stamp,side,length,span,w,offset=0.,index=0):
  self.w=w
  self.bias=offset
  self.t=stamp
  self.s=side
  self.x=x=birth(stamp,side)+offset
  self.beads=[]
  self.glints=[]
  self.span=span
  self.which=index
  for j in range(5):
   u=j/4.
   t=stamp+.243*u**1.15
   init=x+side*(44.*u-19.*sin(pi*u))
   r=self.w*(.32-.11*u+.067*cos(6.6*u))
   self.beads.append(Bead(t,init,length*side*(1.-.51*u),span*(1.-.402*u),r))
  for j in range(4):
   a=cos(index*2.64+j*1.73)
   b=sin(index*1.347+j*1.53)
   t=stamp+.022+.025*j+.036*b
   r=max(3.,w*(.17+.069*b))
   self.glints.append(Bead(t,x+(18*a+21.)*side,length*side*(1.12+.367*a),
                           span*(.962+.19*b),r,j==1 and index%2==0))
 def draw(self,v,s,m=1.):
  t=s.t
  if t<self.t or t>self.t+1.8:return
  spine(v,self,s)
  for bead in self.beads:
   bead.draw(v,s,1.-.091*(1.-S(t-self.t,.145,.31)))
  for bead in self.glints:bead.draw(v,s,.98,True)

@lru_cache(None)
def jets():
 return tuple(Finger(*p,index=i) for i,p in enumerate((
  (.256,-1,367,.963,23.,-8.),(.307,-1,487,.692,17.,-6.),
  (.39,-1,189,.86,15.,-30.),(.282,1,434,1.04,21.,3.),
  (.362,1,526,.79,17.,6.),(.535,1,284,.86,19.,1.),
  (.676,1,216,.64,15.,18.))))
def cast(v,s,index=None):
 if s.t<.23 or not s.live:return
 for j,f in enumerate(jets()):
  if index is None or j in index:f.draw(v,s)
