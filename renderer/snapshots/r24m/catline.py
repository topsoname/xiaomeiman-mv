"""The cat's round forms, inked from joint centres and curved tangents."""
from kitlook import *
from pounce import *
def pair(a,b):return (*point(a),*point(b))
def trio(a,b,d):return (*point(a),*point(b),*point(d))
def shade(v,p,ink=FUR,w=2.11):
 # Multiple pressure strokes make one silhouette. The common inside
 # edges are covered by the solid fill.
 v.path(p,INK,2.*w)
 v.path(p,ink)

class Brush:
 def __init__(self):
  self.p=sk.Path()
 def dot(self,c,r):
  self.p.addCircle(*point(c),r)
 def line(self,a,b,u,w):
  d=b-a
  m=abs(d)
  if m<=abs(u-w)+.000001:return
  n=unit(d);k=(u-w)/m;u1=sqrt(1-k*k)
  f=n*complex(k,u1)
  g=n*complex(k,-u1)
  self.p.addPoly([point(a+f*u),point(a+g*u),point(b+g*w),point(b+f*w)],True)
 def stroke(self,coords,widths):
  for p,r in zip(coords,widths):
   self.dot(p,r)
  for a,b,x,y in zip(coords,coords[1:],widths,widths[1:]):
   self.line(a,b,x,y)
 def arch(self,a,b,d,u,w,k=6):
  path=[(1.-t)**2*a+2.*(1.-t)*t*b+t*t*d for t in (j/k for j in range(k+1))]
  self.stroke(path,[lerp(u,w,i/k) for i in range(k+1)])
 def soft(self,spine,width,s):
  # Corner-cut centre and pressure together so the inside crook
  # and the soft outside of the ankle describe the same joint.
  pts=list(zip(spine,width))
  for i in range(2):
   mid=[]
   for (a,r),(b,w) in zip(pts,pts[1:]):
    for u in (.26,.74):mid.append((lerp(a,b,u),lerp(r,w,u)))
   pts=[pts[0]]+mid+[pts[-1]]
  self.stroke([p for p,w in pts],[w*s for p,w in pts])
 def paint(self,v,c=FUR,w=2.11):
  shade(v,self.p,c,w)

def torso(q):
 s=q.s
 l=abs(q.shoulder-q.hip)/s
 crouch=S(l,104.,69.)
 waist=23.63+11.*crouch
 z=11.*crouch
 def p(x,y):return q.base(complex(x,y))
 A=p(-35.,-15.)
 B=p(.55*l,-waist-z)
 Cc=p(l, -33.5)
 E=p(l+35.,0.)
 F=p(l+4.,33.)
 G=p(.47*l,34.17)
 H=p(-32.,23.)
 return shape(point(A),
  trio(p(-25.,-46.), p(.27*l,-waist-z-3.*crouch),B),
  trio(p(.72*l,-waist-z+3.*crouch),p(.87*l,-33.5-.5*z),Cc),
  trio(p(l+23.,-33.5),p(l+35.,-17.),E),
  trio(p(l+35.,22.),p(l+22.,34.),F),
  trio(p(l-7.,32.),p(l*.77,35.),G),
  trio(p(l*.31,36.),p(-9.,44.),H),
  trio(p(-40.,18.),p(-42.,.5),A),())

def paw(q,i,limb):
 t=q.t
 s=q.s
 if i==0:
  show=opening(t)
  rot=keys(t,((.483,.0,.0),(.694,-4.,-106.),(.962,-45.,-28.),(1.218,-49.,-8.),
             (TAP,-45.,56.),(1.573,-21.,84.),(1.794,-15.,-31.),(2.106,-43.,0.),(2.47,0.,0.)))
  heading=rot*show
 elif i==1:
  show=0.
  heading=-8.*event(t,.716,1.484)+28.*event(t,2.086,.419)
 else:
  show=.0
  fly=S(t,.749,.912)*S(t,2.554,2.237)
  line=phase(limb.pad-limb.hock)-180.-q.boat.angle
  hang=-10.*S(t,.882,1.239)*S(t,2.206,1.848)
  heading=(line+hang+9.*sin(t*8.+i))*fly
 return limb.pad,s,heading+q.boat.angle,show
def legshape(q,i,tip=False):
 t=q.t
 j=i%2
 L=arm(q,j) if i<2 else thigh(q,j)
 s=q.s
 a,e,h,b=L.root,L.elbow,L.hock,L.pad
 P=Brush()
 if i<2:
  sag=1.65j*s*unit(e-a)
  if not tip:P.arch(a,(a+e)*.5+sag,e,(17.1+1.44*j)*s,14.1*s,4)
  P.arch(e,(e+h)*.5-2.8j*unit(h-e)*s,h,14.3*s,10.97*s,5)
  P.line(h,b,10.97*s,9.1*s)
  P.dot(b,9.1*s)
 else:
  d=unit(e-a)
  swing=unit(h-e)
  foot=unit(b-h)
  P.soft([a,lerp(a,e,.57)+d*1.8j*s,e,
          lerp(e,h,.41)+swing*1.34j*s,lerp(e,h,.77)-swing*1.29j*s,h,
          lerp(h,b,.59)+foot*1.3j*s,b],
         [25.65,22.6,17.21,14.73,11.96,11.57,9.14,9.46],s)
 center,s,angle,k=paw(q,i,L)
 T=turn(angle)*s
 def p(x,y):return center+T*complex(x,y)
 open_=i==0
 airborne=S(t,.622 if i<2 else .79,1.013)*S(t,2.526,2.19)
 if i==1:airborne*=1.32
 # Flatter toes against the deck. Separate only the reaching paw.
 P.stroke([p(-7.,.5),p(4.,0.)],[(8.66+2.2*airborne+3.4*k)*s,(8.74+1.46*airborne+2.48*k)*s])
 if i>=2 or i==1:
  # Soft toe pads, not flat across the end. Keep every planted pad
  # at the deck's local tangent while the canopy rocks underneath.
  lift=S(t,.62 if i==1 else .768,.93)*S(t,2.49 if i==1 else 2.55,2.184)
  for x in (-10.,-3.35,3.42):
   P.dot(p(x,2.72+2.05*lift),(6.48+1.31*lift)*s)
 if open_ and k>.0:
  for j,u in enumerate((-65.,-21.,21.,65.)):
   Lp=turn(u)*(-1j)*(14.2-2.56*(j in(0,3)))*k
   P.dot(p(*point(Lp)),(5.1+1.9*k)*s)
 return P,L
def pads(v,q,i,l):
 center,s,angle,k=paw(q,i,l)
 t=q.t
 lift=S(t,.586,.982)*S(t,2.508,2.267) if i<2 else S(t,.711,1.142)*S(t,2.618,2.289)
 with v.at(*point(center),s,angle):
  if k<.84:
   for x in (-8.,-1.):
    v.curve([(x,9.+lift*3.5),(x-1.2,6.12,x-1.2,1.95,x+1.76,-.33),
             (x+.55,3.,x+.66,5.97,x+1.94,9.21+lift*3.43),()],INK,0,S(k,.84,.19))
  if k>.41:
   alpha=S(k,.41,.82)
   with v.at(0.,0.,.35+.65*k):
    for j,u in enumerate((-65.,-21.,21.,65.)):
     L=turn(u)*(-1j)*(13.78-2.32*(j in(0,3)))
     with v.at(*point(L),1,u):v.oval(0.,0.,6.81,8.26,ACC,alpha)
    v.curve([(-6.11,4.63),(-6.14,-.76,-2.87,-4.34,.0,-4.34),(4.16,-4.34,6.43,.28,6.43,4.08),
         (6.43,8.15,2.29,6.64,.13,6.31),(-1.,6.12,-6.11,8.89,-6.11,4.63),()],ACC,0,alpha)

def body(v,q):
 from kerchief import tail
 tail(v,q)
 for i in (2,0):
  P,l=legshape(q,i)
  P.paint(v,SHELL if i==2 else FUR,1.956*q.s)
  pads(v,q,i,l)
 p=torso(q)
 H,l=legshape(q,3)
 H.p.addPath(p)
 H.paint(v,w=2.21*q.s)
 pads(v,q,3,l)
 # The haunch separates from the belly only where it faces the lens.
 a,b=l.root,l.elbow
 d=b-a
 r=unit(d)
 p=1j*r
 s=q.s
 F=unit(l.hock-b)
 # A tapered ink stroke follows the line of the thigh into the
 # visible point of the knee, which turns out as the leg extends.
 flow=S(q.t,.62,.871)*S(q.t,2.53,2.23)
 z=a+(-r*9.+p*22.6)*s
 y=b+(r*4.+p*16.8)*s
 x=lerp(z,y,.64)+p*(6.1+1.8*flow)*s
 w=lerp(y,lerp(b,l.hock,.42)+1j*F*16.83*s,flow)
 v.curve([point(z),trio(x-r*8.*s,x+r*12.*s,w),
         trio(x+r*12.*s-p*4.24*s,x-r*8.*s-p*3.45*s,z),()],INK)
 catarm(v,q)
def catarm(v,q):
 P,l=legshape(q,1)
 P.paint(v,w=1.96*q.s)
 v.dot(*point(l.root),21.46*q.s,FUR)
 from kerchief import silk,collar
 silk(v,q)
 collar(v,q)
 portrait(v,q)
 # The folded paw turns over the scarf. When it rests on the deck the
 # same pads come back behind the whiskers and the tip of the chin.
 R,_=legshape(q,1,True)
 s=q.s
 e,h,b=l.elbow,l.hock,l.pad
 bend=S(q.t,.6,.858)*S(q.t,2.307,1.973)
 if not bend:
  pads(v,q,1,l)
  return
 with v.at():
  a=unit(b-e)
  v.c.translate(*point(e));v.c.rotate(phase(a))
  v.clip((57.-66.*S(bend,.0,.61))*s,-40*s,120*s,80*s)
  v.c.rotate(-phase(a))
  v.c.translate(*point(-e))
  R.paint(v,w=1.96*s)
 pads(v,q,1,l)
