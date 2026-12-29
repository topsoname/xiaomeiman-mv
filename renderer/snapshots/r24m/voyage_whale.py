"""A flexible whale model, resolved as projected cel-ink paths at any resolution.

The mesh is an ordered set of elliptical cross-sections along a spine. Its visible
silhouette is solved at the two eye tangents to each section (including dR/ds),
so the flat planes remain continuous as the camera moves around it.
"""
from graphics import *

def rotation(yaw=0,pitch=0,roll=0):
 a,b,c=map(radians,(yaw,pitch,roll));ca,cb,cc=cos(a),cos(b),cos(c);sa,sb,sc=sin(a),sin(b),sin(c)
 return np.array([[ca*cc+sa*sb*sc,-sc*cb,-sa*cc+ca*sb*sc],
                  [ca*sc-sa*sb*cc,cc*cb,-sa*sc-ca*sb*cc],
                  [sa*cb,sb,ca*cb]])
def bez(a,b,c,d,t):
 u=1-t
 return (a*u+3*b*t)*u*u + (3*c*u+d*t)*t*t
def beta(P,T):
 t=T[:,None]
 p=np.array(P)
 return bez(*p,t)
@lru_cache(1)
def body_arrays():
 front=np.linspace(0,1,84,endpoint=False); back=np.linspace(0,1,94)
 x=np.r_[bez(-497,-497,-351,-176,front),bez(-176,16,226,416,back)]
 radii=np.r_[bez(0,119,156,156,front),bez(156,155,6,14,back)]
 return x,radii,np.gradient(x),np.gradient(radii),np.clip((x+67)/483,0,1)
def pathxy(a,close=False):
    p=sk.Path();p.addPoly(list(map(tuple,a.tolist())),close);return p
def bounded(v,a,fill,col=N,th=2):
 p=pathxy(a,True)
 v.path(p,fill)
 if th>0:v.path(p,col,th)
def transverse(a,b,k):return a+(b-a)*k

class Whale:
 # Positive z recedes from the viewer. Local +x is the direction to the tail.
 k=.965
 sections=staticmethod(body_arrays)
 def __init__(self,v,x,y,scale,clock,yaw=0,pitch=0,roll=0,distance=1730,palette=(C,L,J,N,R),strength=1,scull=0.):
  self.scull=scull
  self.v=v;self.xy=np.array([x,y]);self.scale=scale
  self.dist=distance
  self.rot=rotation(yaw,pitch,roll)
  self.bright,self.mid,self.low,self.ink,self.accent=palette
  self.clock=t=clock
  self.stroke=max(.8,3.2*scale)
  self.amp=strength
  self.stations,self.rad,dx,dr,w=self.sections()
  self.look_angle=yaw
  phi=t*2.13
  # Drive the posterior at successively later phases. Preserve each segment's
  # length as it folds. Without this solve the tail grows during an upstroke.
  x=self.stations
  yy=9*np.sin(x*.007-phi)+w*w*(-87+104*strength*np.sin(phi+1.74+.92*(1-w)))
  zz=12*np.sin(.002*x-phi*.72)+w*w*(50*strength*np.cos(phi*.74+2.31+.64*(1-w)))
  delta=np.diff(np.stack((x,yy,zz),1),axis=0)
  rest=np.diff(x)*np.sqrt(1+(.181*(w[1:]+w[:-1]))**2)
  delta*= (rest/np.linalg.norm(delta,axis=1))[:,None]
  xyz=np.vstack([np.zeros((1,3)),np.cumsum(delta,axis=0)])+[x[0],yy[0],zz[0]]
  self.x,self.y,self.z=xyz.T
  dx=np.gradient(self.x)
  self.dy=dy=np.gradient(self.y); self.dz=dz=np.gradient(self.z)
  X,Y,Z=-self.rot[2]*self.dist
  f=dz*(X-self.x)-dx*(Z-self.z)
  g=self.k*(-dy*(X-self.x)+dx*(Y-self.y))
  h=self.k*(dr*(X-self.x)+dx*self.rad)
  ang=np.arctan2(g,f);extent=np.arccos(np.clip(h/np.hypot(f,g),-1.,1.))
  self.top,self.bottom=ang-extent,ang+extent
  self.start=max(0,np.argmax((extent>0)&(extent<pi))-1)
  self.upper=self.surface(self.top)[self.start:]
  self.lower=self.surface(self.bottom)[self.start:]
  self.outline=pathxy(np.r_[self.upper,self.lower[::-1]], True)
 def crown(self,x):
  # Return the exact projected tangent and its slope, for props on the back.
  P=self.surface(self.top)
  idx=np.clip(np.searchsorted(self.stations,x),1,len(self.x)-2)
  px,py=(np.interp(x,self.stations,a) for a in P.T)
  dx,dy=P[idx+1]-P[idx-1]
  return px,py,degrees(atan2(dy,dx))
 def proj(self,xyz):
  q=np.asarray(xyz).reshape(-1,3)@self.rot.T
  return self.xy+q[:,:2]*((self.scale*self.dist)/(self.dist+q[:,2:3]))
 def one(self,x,y,z):
  return self.proj([x,y,z])[0]
 def skin(self,x,theta):
  x,r,y,z=[np.interp(x,self.stations,arr) for arr in (self.x,self.rad,self.y,self.z)]
  return self.one(x,y+r*sin(theta),z-self.k*r*cos(theta))
 def surface(self,theta):
  return self.proj(np.stack((self.x,self.y+self.rad*np.sin(theta),self.z-self.k*self.rad*np.cos(theta)),1))
 def fin(self,i):
  v=self.v;f=self.clock;th=self.stroke
  # Articulated scapula. Both fins pivot about the same shoulder.
  # Root fixed to its own moving body section. The tip continues to move
  # through the reversal rather than being a stiff paddle on a hinge.
  x,r,y,z=[np.interp(-121,self.stations,arr) for arr in (self.x,self.rad,self.y,self.z)]
  joint=np.array([x,y+.347*r,z+.778*r*i])
  def draw(p):
   span=np.clip(p[:,1]/270,0,1)
   turn=.62+.38*np.sin(f*2.13-.5-.27*span)+i*.09
   if i<0:turn-=self.scull
   sa,ca=np.sin(turn),np.cos(turn)
   delta=np.stack((p[:,0],.13*p[:,0]+1.1*sa*p[:,1]+ca*p[:,2],
                   i*(.02*p[:,0]+ca*p[:,1]-sa*p[:,2])),1)
   return self.proj(joint+delta)
  upper=beta([(4,-19,-8),(117,-6,-19),(248,217,-11),(314,260,-42)],np.linspace(0,1,49))
  lower=beta([(314,260,-42),(260,305,-7),(-43,121,63),(-21,11,0)],np.linspace(0,1,49))
  side=beta([(-21,11,0),(-18,-11,-8),(-8,-17,-6),(4,-19,-8)],np.linspace(0,1,13))
  finp=pathxy(draw(np.r_[upper,lower,side]),True)
  v.path(finp,self.bright if i<0 else self.low)
  if i<0:
   with v.at():
    v.clipshape(finp)
    inner=beta([(310,259,-40),(191,234,3),(60,96,6),(-16,15,-2)],np.linspace(0,1,49))
    v.path(pathxy(draw(np.r_[inner,lower[::-1]]),True),self.mid)
    v.path(pathxy(draw(inner[4:-7])),self.low,th*.48)
    # Humpbacks have ridged leading edges. The accents recede toward the tip.
    for j in range(4):
     pos=upper[10+j*5]+[-5,10,2]
     v.dot(*draw(pos[None])[0],(5.3-j*.65)*self.scale,self.mid)
  v.path(finp,self.ink,th)
 def tail(self):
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
  for i in (1,-1):
   m=np.array([vec,axle*i,norm])
   def draw(p):return self.proj(pivot+p@m)
   outer=beta([(0,0,0),(28,55,-8),(-8,90,-11),(164,175,9)],np.linspace(0,1,45))
   inner=beta([(164,175,9),(121,107,25),(117,54,15),(58,-2,0)],np.linspace(0,1,45))
   edge=beta([(58,-2,0),(25,-5,2),(0,-12,0),(0,0,0)],np.linspace(0,1,10))
   bound=pathxy(draw(np.r_[outer,inner,edge]),True)
   self.v.path(bound,self.bright if i<0 else self.mid)
   with self.v.at():
    self.v.clipshape(bound)
    rib=beta([(164,175,9),(83,103,11),(86,66,19),(10,-5,0)],np.linspace(0,1,44))
    self.v.path(pathxy(draw(np.r_[rib,inner[::-1]]),True),self.mid if i<0 else self.low)
   self.v.path(bound,self.ink,self.stroke*.87)
 def abdomen(self):
  v=self.v
  w=np.clip((self.stations+497)/821,0,1)
  front=(.20+.30*np.sin(np.pi*w*1.3)+.10*np.sin(np.pi*w*2)).clip(0,1)
  band=np.clip(front,self.top,self.bottom)
  low=(self.bottom*2+band)/3
  under=self.surface(band)
  deep=self.surface(low)
  bottom=self.lower[::-1]
  v.path(pathxy(np.r_[under[self.start:],bottom],True),self.mid)
  v.path(pathxy(np.r_[deep[self.start:],bottom],True),self.low,0,.45)
  # Long grooves contour the light underbelly.
  for i in range(6):
   start=self.start+6+3*i; stop=112-i
   g=(i+1)/7
   theta=transverse(band,self.bottom,g)
   ribs=self.surface(theta)[start:stop]
   v.path(pathxy(ribs),self.ink,self.stroke*.55,.76)
  lip=under[self.start:69]
  if self.look_angle>13:
   # The near-side lip turns around the nose to the far side of the rostrum.
   section=np.linspace(.20,np.pi/1.92,36)
   x=self.x[self.start]
   r=self.rad[self.start];y=self.y[self.start];z=self.z[self.start]
   curve=self.proj(np.stack([np.full_like(section,x),y+r*np.sin(section),z-r*self.k*np.cos(section)],1))
   # Keep the arc short at the exact front tangent.
   u=1+.25*S(self.look_angle,13,25)
   curve=curve[:int(len(curve)*(u-1))]
   if len(curve):lip=np.r_[curve[::-1],lip]
  v.path(pathxy(lip),self.ink,self.stroke*.94)
  v.path(pathxy(under[68:119]),self.ink,self.stroke*.55)
  # Small hand-drawn star markings on the back.
  for x,a,r in [(-365,-.53,5),(-314,-.57,3),(-53,-.20,4),(-14,-.217,10),(13,-.42,3),(22,-.27,5),(156,.06,3.6),(215,-.14,5.8),(252,-.07,3)]:
   if np.interp(x,self.stations,self.top)+.08<a<np.interp(x,self.stations,self.bottom)-.05:
    if r>5:v.star(*self.skin(x,a),r*self.scale,self.low,1,11,1.35)
    else:v.dot(*self.skin(x,a),r*self.scale,self.low)
 def eye(self):
  x,y=self.skin(-251,.19)
  coor=self.skin(-222,.19)
  k=hypot(*(coor-[x,y]))/29
  blink=event(self.clock,.67,.23)
  with self.v.at(x,y,k,degrees(atan2(coor[1]-y,coor[0]-x))):
   v=self.v
   lid=S(blink,.49,.95)
   if lid<1:
    v.oval(0,0,22,24*(1-blink),self.ink,1-lid)
    v.dot(-3,-3*(1-blink),3.9*(1-blink),self.bright,1-lid)
   if lid>0:v.curve([(-10,1),(0,1+10*lid,11,1)],self.ink,4,lid)
   for j in range(3):v.line(13+j*7,16,9+j*7,23,self.accent,3.8)
 def draw(self):
  v=self.v
  self.fin(1);self.tail()
  # Dorsal fin overlaps the rear contour and is underpainted before the body.
  with v.at():
   t=np.linspace(0,1,30)
   # Keep both fin roots attached to the spine during the kick.
   def landmark(x,h):
    x,r,y,z=[np.interp(x,self.stations,arr) for arr in (self.x,self.rad,self.y,self.z)]
    return [x,y-r*h,z]
   tip=landmark(164,2.17)
   dorsal=self.proj(np.r_[beta([landmark(64,.73),landmark(109,1.10),landmark(126,1.72),tip],t),
                       beta([tip,landmark(141,1.54),landmark(132,1.10),landmark(206,.65)],t)])
   bounded(v,dorsal,self.bright,self.ink,self.stroke)
  v.path(self.outline,self.bright)
  with v.at():
   v.clipshape(self.outline)
   self.abdomen();self.eye()
  v.path(pathxy(np.r_[self.upper[::-1],self.lower]),self.ink,self.stroke)
  self.fin(-1)
  return self
