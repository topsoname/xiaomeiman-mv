"""Through the window and into her eye. The left clouds keep their silhouettes
until the iris arrives, and then each lobe rounds off into a catchlight."""
import copy
from functools import wraps
from math import tan,atan2,cos,sin,radians,pi
import reflection as vista
import eyelid as lid
import coastline as bay
from paper import C,S,lerp
import numpy as np

def xy(p):return (p.real,p.imag)
def v2(t):return complex(cos(t),sin(t))
def arc(a,b):
 x,y=v2(a),v2(b)
 u=4.j/3*tan((b-a)/4.)
 return x,x+u*x,y-u*y,y
def halves(t):
 a,b,c,d=t
 x,y,z=(a+b)/2,(b+c)/2,(c+d)/2
 m,n=(x+y)*.5,(y+z)*.5
 p=(m+n)*.5
 return (a,x,m,p),(p,n,z,d)
def profile():
 # Each lip of the cloud has an arc on the oval. Split the long seam too.
 knots=[-198+66j,-271+66j,-266-35j,-196-43j,
        -184-118j,-94-129j,-53-100j,-1-214j,162-175j,
        163-58j,270-70j,282+65j,196+66j]
 a,b=knots[-1],knots[0]
 knots.extend([lerp(a,b,1./3.),lerp(a,b,2./3.),b])
 p=[(p+47j)/250. for p in knots]
 angles=(2.603,3.208,4.247,6.071,6.792,2.603+2.*pi)
 lines=[]
 for j in range(5):
  a,b=angles[j:j+2]
  for u,v in enumerate(halves(p[3*j:3*j+4])):
   lines.append((v,arc(lerp(a,b,u*.5),lerp(a,b,.5+u*.5))))
 return tuple(lines)
EDGE=profile()
def interpolate(v,w,angle,rz,ry,amt):
 if amt>.999999:
  v.oval(w.real,w.imag,2*rz,2*ry,C)
  return
 def point(u,t):
  return xy(w+lerp(u*angle*rz,complex(t.real*rz,t.imag*ry),amt))
 path=[point(EDGE[0][0][0],EDGE[0][1][0])]
 for pp,rr in EDGE:
  path.append(tuple(a for x,y in zip(pp[1:],rr[1:])for a in point(x,y)))
 v.curve(path+[()],C)
def where(d,s):
 q=d.q;u=q.u
 k=1.-d.trip
 twist=v2(radians(q.cant*k))
 center=960.+472j
 mov=complex(q.drift,q.bounce)*k
 X,Y,W=(929.-24*u,304.,81.) if s else (733.-21*u,287.,232.)
 base=complex(X-bay.slide(q.m,1360.),Y-47.*W/500.)
 from_disc=base-complex(*q.disc[:2])
 pt=complex(d.sunx,d.suny)+from_disc*d.combo
 return (pt-center)*twist+center+mov,d.combo*W*.5,twist
def image(d,s,f):
 # Use the real tilt at either end, without shrinking the cloud to the
 # first infinitesimal reflected point.
 z=1.-S(d.closed,.045,.539)
 g=1.-(1.-d.bright)*S(f,2994.3,2999.6)
 x,y=-78.*(1.-z),-88.*(1.-z)+270.*d.closed
 X,Y,R=(-29.,-136.,18.) if s else (-99.,-88.,55.)
 adj=(-94.-91j)*(1.-g)+g*complex(x+X*z,y+Y*z**1.21)
 zf=d.rad/207.5
 return complex(d.cx,d.cy)+adj*zf,R*zf*g*z,R*zf*g*z**1.21
def anchor(f,bias):
 # Elastic return into the edge of the upper lid. Position and tangents
 # are registered in the two projection spaces in design pixels.
 length=24.65
 h=(f-2974.)/length
 a=1.-h
 src=567.19037748+309.15146946j
 v0=-10.17996963+9.34678695j
 dst=463.3907705+422.06680668j
 v1=.84364158+2.85668223j
 u=lerp(src,dst,S(h))+length*a*h*(a*v0-h*v1)
 return u+bias*(a*h*4.)**2
def radius(f,amount):
 dt=24.65
 b=(f-2974.)/dt;a=1.-b
 return lerp(105.9997784,70.7638529,S(b))+dt*a*b*(-1.96227443*a+.93433641*b)-amount*(4.*a*b)**2
def action(d,f):
 a,ra,alpha=where(d,False)
 b,rb,_=where(d,True)
 u,ru,tu=image(d,False,f)
 v,rv,tv=image(d,True,f)
 t0=atan2((b-a).imag,(b-a).real)
 t1=atan2((v-u).imag,(v-u).real)
 r=abs((b-a)/ra);l=abs((v-u)/ru)
 # Bring both lights together at a constant apparent spacing, so the
 # little light goes above the large instead of vanishing into the lid.

 # Start by swinging the small cloud up while it is still soft. Its
 # edge rounds off before the larger shape. The last 1.3 frames are
 # projected exactly in the space of the pupil.
 wheel=S(f,2972.3,2997.6)
 h=S(f,2979.35,2993.65)
 j=S(f,2976.2,2990.1)
 if f>=2998.65:return (u,ru,tu,1.),(v,rv,tv,1.),alpha
 if f>2974.:
  reach=radius(f,8.1)
  origin=anchor(f,14.25j)
 else:origin=a;reach=ra
 aspect=lerp(1.,tu/ru,h)
 echo=reach*lerp(rb/ra,rv/ru,j)
 diff=reach*lerp(r,l,wheel)*v2(lerp(t0,t1,wheel))
 return (origin,reach,reach*aspect,h),(origin+diff,echo,echo*aspect,j),alpha
def paint(d,v,f):
 x,y,angle=action(d,f)
 for pt,rx,ry,phase in (x,y):
  interpolate(v,pt,angle,rx,ry,phase)
def install():
 original=vista.Lens.land
 cloud,glint=bay.cloud,lid.glint
 if getattr(original,'_cloud456',False):return
 outline()
 @wraps(cloud)
 def keep(v,x,y,w,*args,**kwargs):
  if w in(232.,81.) and getattr(v,'_from_train456',None) is not None:return
  return cloud(v,x,y,w,*args,**kwargs)
 @wraps(glint)
 def pair(v,*args,**kwargs):
  if getattr(v,'_from_train456',None) is not None:return
  return glint(v,*args,**kwargs)
 @wraps(original)
 def land(d,v):
  f=60.*d.t
  if f<=2972. or f>=2999.62:return original(d,v)
  tagged=copy.copy(v)
  tagged._from_train456=d
  val=original(d,tagged)
  paint(d,v,f)
  return val
 land._cloud456=True
 vista.Lens.land,bay.cloud,lid.glint=land,keep,pair

def stroke(t,co,r):
 # Draw the rail into a broad taper before the lashes appear.
 h=S(co,.037,.493)
 center=.465-.067*(1.-h)
 arc=np.maximum(0.,1.-((t-center)/.44)**2)**1.57
 return lerp(arc*h,r,S(co,.308,.597))

def outline():
 line=lid.upperlid
 @wraps(line)
 def upper(v,g,c,col,co=1.):
  if co>=.605 or not isinstance(g,vista.Local):return line(v,g,c,col,co)
  t=np.linspace(0.,1.,131)
  p,_,n=g.points(t)
  q=stroke(t[:,None],co,lid.brush(t[:,None],co))
  w=lid.width(t,c)[:,None]*q
  lid.tapered(v,p-n*(.55*q+.465*w*c),p+n*(w*(1.-.465*c)),col)
  show=(1.-S(c,.24,.736))*S(co,.39,.853)
  if show>.003:
   a=np.linspace(0.,1.,85)
   s=.402+(.006+.302*show)*(a-.5)*2
   f,_,normal=g.points(s)
   z=lid.width(s,c)*(1.-.465*c)
   mid=f+normal*(z+3.+23.6*show)[:,None]
   delta=normal*(.36+3.33*show*np.sin(a*np.pi)**.48)[:,None]*lid.brush(s[:,None],co)
   lid.tapered(v,mid-delta,mid+delta,col)
 lid.upperlid=upper
