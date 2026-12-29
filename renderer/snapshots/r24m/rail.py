"""Round the harbour. The car, its two bogies and four axles each
follow a different chord. Rail width and wheel radii are measured normal
to the path. All distances are in screen-space design units.
"""
from props import *
import trolley
from bisect import bisect_left
from typing import NamedTuple
SIZE=.58
WHEEL=24*SIZE
BOGIE=100*SIZE
SPAN=362*SIZE
YOKE=11*SIZE
class Track:
 def __init__(self,entry=1069.,top=293.,taper=.163):
  self.entry=entry
  self.top=top
  self.flat=entry+45.
  # Integrated turning rate. A short easement at each end keeps the axle
  # acceleration continuous where the tangent track meets the curve.
  n=1820
  u=np.arange(n+1)/n
  curvature=np.minimum(1,np.minimum(u,1-u)/taper)
  curvature=curvature**2*(3-2*curvature)
  phi=np.cumsum(np.r_[0,(curvature[1:]+curvature[:-1])*.5])
  phi*=(-pi/2)/phi[-1]
  a=np.cos(phi);b=-np.sin(phi)
  x=np.cumsum(np.r_[0,(a[1:]+a[:-1])*.5])
  y=np.cumsum(np.r_[0,(b[1:]+b[:-1])*.5])
  dx=(1721-entry)/x[-1];dy=(797-top)/y[-1]
  x=entry+x*dx;y=797-y*dy
  length=np.cumsum(np.r_[0,np.hypot(np.diff(x),np.diff(y))])
  angles=np.arctan2(-b*dy,a*dx)
  self.end=self.flat+length[-1];self.full=self.end+top+86
  self.distance=(self.flat+length).tolist()
  self.rows=np.column_stack((x,y,angles)).tolist()
  self.bars=[]
  for i in range(72):
   s=self.full*(i+.25)/72
   x,y,t=self.at(s)
   self.bars.append((s,x,y,degrees(t)+90))
  self.rails=[]
  for k in [-12,12]:
   l=[self.at(0,k)[:2]]+[self.at(x,k)[:2] for x in self.distance[::10]]+[self.at(self.full,k)[:2]]
   self.rails.append(polygon(l))
 def at(self,d,off=0):
  if d<=self.flat:return d-45.,797.+off,0.
  if d>=self.end:return 1721.+off,self.top-(d-self.end),-pi*.5
  i=bisect_left(self.distance,d)
  w=(d-self.distance[i-1])/(self.distance[i]-self.distance[i-1])
  x,y,t=self.rows[i-1]
  a,b,c=self.rows[i]
  t+=w*(c-t)
  return x+w*(a-x)-off*sin(t),y+w*(b-y)+off*cos(t),t
 def travel(self,seconds,span=3.543):
  travel=self.full*.99*res(seconds,-.2,span+.16)**1.45
  # Let the first few sleepers settle before the first wheel enters.
  return travel-81.*(1.-S(seconds,-.072,1.297))
 def draw(self,v,u,*_):
  # Advance the ink along the diagonal of the bay. The same projected
  # coordinate controls the continuous stroke and each cross tie.
  lead,speed,fade=-.305,1.405,.376
  if u<lead:return
  r=.825
  length=1766.+r*883.
  def station(q):
   center=(u-lead-fade*q)*length/speed
   return (-45.+center/(1.+r*r),797.-center*r/(1.+r*r))
  if u>=lead+speed+fade:
   for p in self.rails:v.path(p,N,5.)
  else:
   ink=sk.Paint(pm(C,1.,5.))
   stops=[i/16. for i in range(17)]
   ink.setShader(sk.GradientShader.MakeLinear([station(1.),station(.0)],
                  [mix(N,C,S(i)) for i in stops],stops))
   for path in self.rails:v.c.drawPath(path,ink)
  for s,x,y,a in self.bars:
   d=u-lead-speed*(x+45.+r*(797.-y))/length
   if d<=.118:continue
   # At first sight the sleeper already spans the gauge, never a dot.
   reach=S(d,.143,.386)
   shade=S(d,.118,.475)
   v.bar(x,y,24.+34.*reach,a,N,4.5,shade)
class Dolly(NamedTuple):
 x:float
 y:float
 a:float
 rear:tuple
 nose:tuple

@lru_cache(None)
def route():
 return Track()
def truck(line,s,off,loops=4):
 r=BOGIE*.5
 for q in range(loops):
  x,y,a=line.at(s-r,off)
  X,Y,b=line.at(s+r,off)
  length=hypot(X-x,Y-y)
  if abs(length-BOGIE)<1e-6:break
  r*=BOGIE/length
 angle=atan2(Y-y,X-x)
 return Dolly(.5*(x+X)+YOKE*sin(angle),.5*(y+Y)-YOKE*cos(angle),angle,
            (x,y,a,s-r),(X,Y,b,s+r))
def pose(line,s,off):
 r=.5*SPAN
 for i in range(6):
  b=truck(line,s-r,off)
  f=truck(line,s+r,off)
  d=hypot(f.x-b.x,f.y-b.y)
  if abs(d-SPAN)<1e-6:break
  r*=SPAN/d
 ang=atan2(f.y-b.y,f.x-b.x)
 return Dolly(.5*(b.x+f.x)-SIZE*cos(ang),.5*(b.y+f.y)-SIZE*sin(ang),ang,b,f)
def tip(g):
 x,y,a=g[:3]
 return complex(x,y)+complex(trolley.POLE,trolley.WIRE)*SIZE*complex(cos(a),sin(a))

@lru_cache(4)
def spans(off):
 # The line is fixed on the railway. Its locus is the path of the shoe
 # after the bogie/chord solution, including overhang in both easements.
 rail=route()
 ss=np.r_[-530.,np.arange(rail.flat-246.,rail.end+254.,6.),rail.end+711.]
 samples=np.array([tip(pose(rail,float(s),off)) for s in ss])
 return ss,np.angle(np.gradient(samples,ss)),polygon(np.c_[samples.real,samples.imag])

def wire(v,g,off):
 strength=.745*S(v.t,43.156,43.576)
 if strength<.0001:return .0
 ss,pitch,path=spans(off)
 p=tip(g)
 alpha=[op(N,k*strength) for k in (1.,.917,.402,.0)]
 ink=sk.Paint(pm(N,1.,2.618))
 ink.setShader(sk.GradientShader.MakeRadial((p.real,p.imag),311.,alpha,[.0,.204,.597,1.]))
 v.c.drawPath(path,ink)
 s=.25*sum(w[3] for truck in g[3:] for w in truck[3:])
 return degrees(float(np.interp(s,ss,pitch))-g.a)

def draw_car(v,frame,off,outline=True):
 tilt=wire(v,frame,off)
 if outline:
  with v.at(frame.x,frame.y,SIZE,degrees(frame.a)):
   v.sq(0,-80,580,144,C,21)
  for dolly in frame[3:]:
   with v.at(dolly.x,dolly.y,SIZE,degrees(dolly.a)):
    v.sq(0,0,169,53,C,13)
   for xx,yy,a,s in dolly[3:]:
    v.dot(xx+2.7*sin(a),yy-2.7*cos(a),WHEEL+2.18,C)
 for dolly in frame[3:]:
  x,y,t=dolly[:3]
  with v.at(x,y,SIZE,degrees(t)):
   v.sq(0,-3.2,156,31,N,7)
  for xx,yy,a,s in dolly[3:]:
   # Rolling angle equals arc travelled by the centre divided by its radius.
   angle=(s-off*a)/WHEEL
   v.dot(xx,yy,WHEEL,N)
   v.dot(xx,yy,WHEEL*.49,C)
   v.dot(xx+WHEEL*.233*cos(angle),yy+WHEEL*.233*sin(angle),WHEEL*.168,N)
 train(v,frame.x,frame.y,SIZE,degrees(frame.a),body_only=True,tilt=tilt)
def type_bend(v):
 level=1.-S(v.t,46.379,46.544)
 if level<=0:return
 v.sing('bend',329,283,132,N,'m700',1.17,0,2,how='rise',lead=.175,a=level)
 v.sing('bend',623,503,157,N,'m900',1.15,2,7,how='track',lead=.173,a=level)
 accent=mix(R,R_ON_SKY,.32)
 v.sing('bend',1191,469,194,accent,'m900',1,7,8,how='pop',r=-13,lead=.179,a=level)
 v.sing('bend',1406,322,196,accent,'m900',1,8,9,how='pop',r=-32,lead=.179,a=level)
def glass(frame):
 # Third clear window ahead of the central flower.
 from saltcurve import real,SCALE
 x=frame.x+SIZE*(trolley.SEA*cos(frame.a)+104.*sin(frame.a))
 y=frame.y+SIZE*(trolley.SEA*sin(frame.a)-104.*cos(frame.a))
 return (*real(x,y),90.+degrees(frame.a),SIZE*SCALE)
def express(v,u,d,rail=-12.5,outline=True,reflected=True):
 import saltcurve as sc,upperbay as sky,quay
 from coastline import reflection
 line=route()
 sky.sea(v,u)
 with v.at(sc.OX,sc.OY,sc.SCALE):sky.bank(v,u)
 if u<=-.763:return
 dy,k=sky.trackway(u)
 with v.at(sc.OX+sky.sidestep(k),sc.OY+dy,sc.SCALE*k):
  sc.town(v,u,line)
  sc.shorebreak(v,u,line)
  sc.harbour(v,u)
  line.draw(v,u)
  off=rail-WHEEL
  frame=pose(line,line.travel(u,d),off)
  draw_car(v,frame,off,outline)
  quay.timber(v,u)
  quay.birds(v,u)
 if u>.0:
  with v.at(sc.OX,sc.OY,sc.SCALE):type_bend(v)
 if reflected and v.t>46.083:reflection(v,glass(frame),v.t-46.624)
 return frame
