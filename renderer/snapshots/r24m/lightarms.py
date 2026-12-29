"""Two different points of contact on the same hand. Reuse the
previous finger rig instead of changing hand or toe at the cut."""
from nestline import *
from stagebody import bend
import stir
import softair as sa
import foreprint as fp
import claspink as ci
from nestpose import point,xyz
import burr
from math import atan2

@lru_cache(1)
def previous():return stir.Cue(stir.CLEAR)
class Scoop:
 def __init__(self,t,roll=-2.5,size=1.247,angles=(-4.,-2.)):
  self.q=q=n.Stage(t)
  self.t=t
  self.g=sa.pose(t)
  self.m=1
  self.s=size
  old=previous()
  c=old.paw.p
  grip=local(c.real,c.imag,307.)
  r=q.palm.r@Rxyz(*angles,roll)
  self.bone=b=Bone(grip,r*size,q.grip)
  P=self.fingers=b(old.near.fingers)
  A=q.shoulder
  W=b(old.near.arm[-1])
  q.wrist=W
  arm=(n.HUMAN[0],n.HUMAN[1],n.LEDGE+size*Rxyz(*angles,roll)@(old.near.arm[-1]-grip))
  q.upper,q.fore,E,Q,q.strain=bend(*arm,A,W)
  q.arm=(A,E,W)
  q.elbow=E
  self.wrist=point(W)/size
  self.elbow=point(E)/size
  self.points=project(P)@np.array((1.,1.j))/size
  self.seat=[(z*size,u)for z,u in fp.Finger(self).hold()]
  base=(self.seat[1][0]+self.seat[2][0])*.5
  still=point(q.body(local(297.,1004.,306.)))
  plant=S(t,205.146,205.539)
  reach=event(t,205.205,.307)
  offset=(still-base)*(1.-plant)+complex(1.7,-16.1)*reach
  shy=1.-S(t,204.954,205.472)
  press=.37*S(t,205.45,205.543)+.327*event(t,205.553,.161)+.42*q.squeeze
  self.paw=p=fp.Forefoot(self.seat,offset,10.*shy-3.14*reach,press,
                  S(t,205.32,205.491),1.02*size)
  self.center=point(q.grip)
 def centre(self,i,x):return point(lerp(self.fingers[i,int(x)],self.fingers[i,min(3,int(x)+1)],x%1.))/self.s
 def palm(self,v):
  with v.at(0.,0.,self.s):return ci.lines(v,self)
 def thumb(self,v):
  with v.at(0.,0.,self.s):ci.thumb(v,self)

 def holdpath(self):
  # World-space curve for the back of the index finger and metacarpal.
  digit=ci.Digit(self,1)
  a,b,c,d=digit.hi
  u=ci.unit(self.wrist-self.elbow)
  R=self.wrist+58.15j*u
  return tuple(p*self.s for p in (R,R+81.*u,b-116.*ci.unit(b-a),b))
 def solid(self):
  p=ci.join([ci.Digit(self,j) for j in range(5)])[0]
  p.transform(sk.Matrix.Scale(self.s,self.s))
  return p

def join(a,b,c):return stamp(a,b,c)
def elbows(f,A,W,dir_):
 s=f.s
 a=84.*s;b=107.*s
 m=bend(vec(.0,.0,.0),vec(.0,a,.0),vec(b,a,.0),A,W,dir_)
 return tuple(map(point,(A,m[2],m[3]))),m

class Fur:
 def __init__(self,f):
  self.f=f;self.q=q=f.q
  self.chest=self.m=Plate(q.body,214.)
  self.back=Plate(q.body,128.)
  self.skull=burr.Purr(q)
  self.shell=self.m.path([(226.,804.),(201.,851.,151.,924.,141.,1011.),
          (126.,1146.,105.,1221.,198.,1314.),
          (290.,1379.,440.,1341.,467.,1183.),
          (487.+26.*q.reach,1068.,518.+15.*q.reach,970.,382.,811.),(284.,850.),()])
  self.anchor=q.body(local(220.,923.,258.))
  self.near,self.el=elbows(f,self.anchor,xyz(f.paw.neck,376.),vec(-.68,1.,.27))
  self.range=q.body(local(408.,939.,189.))
  self.t=q.t
  self.second()
 def first(self):
  o,e,w=self.near
  p=self.f.paw
  a,b,c=p.wrist()
  q=self.q
  # The upper outline merges into the pectoral under the knot. The crease
  # under the elbow shortens as the wrist folds in front of the breast.
  m=self.m
  turnin=1.-S(q.t,205.765,206.347)
  # Inner seam ends under the triceps. The outer seam is shared by the
  # back and the shoulder. The hand remains between the two paws.
  peak=m(179.,941.-7.*turnin)
  left=m(167.,976.+4.*turnin)
  toptan=ci.unit(.39*p.u+.61)
  rise=.52*abs(a-peak)
  reach=abs(b-e)
  end=m(194.-4.7*turnin,985.+13.8*turnin)
  d=abs(end-b)
  ve=ci.unit(end-b)
  lower=lerp(b,end,.538)-1.j*(6.1+.082*d)
  swing=min(23.,.19*d)
  stroke=[xy(left),join(left+1.-9.j,peak-5.+8.j,peak),
    join(peak+26.-41.j,a-min(87.,rise)*toptan,a),*p.edge()[1:],
    join(b-swing*p.u*(1.+.58j),lower-ve*swing,lower),
    join(lower+ve*swing,end+.113*d-.181j*d,end)]
  return stroke
 def second(self):
  f=self.f
  c=f.holdpath()
  t=self.q.t
  def M(z):return -z.conjugate()
  # The nest of the folded far paw is initially behind the first one.
  # When the near hand comes in, the second soft paw finds the knuckle.
  settle=1.-S(t,204.959,205.143)
  seat=[(M(fp.at(c,u)),M(fp.tangent(c,u)))for u in (.635,.744,.842,.924)]
  c0=M((seat[1][0]+seat[2][0])*.5)
  stay=self.m(408.,1041.)
  delta=settle*(stay-c0)-5.4j*event(t,205.244,.192)
  delta-=.44j
  p=self.far=fp.Forefoot(seat,M(delta),6.*settle,press=.37+.14*self.q.squeeze+.34*event(t,206.458,.18),size=1.072)
  self.tip=M(p.p)
  self.right,self.farEl=elbows(f,self.range,xyz(M(p.neck),307.),vec(.951,1.,-.331))
 def other(self):
  p=self.far
  def M(z):return -z.conjugate()
  a,b,c=p.wrist()
  o,e,w=map(M,self.right)
  m=self.m
  G=M(m(454.,998.))
  L=M(m(448.,1076.))
  # Stop the inner shoulder fold short of the outline of her sleeve.
  # It grows as the far elbow turns round to the camera.
  alpha=.445*(1.-S(self.t,205.127,205.426))
  top=p.edge()
  w,x,y=[complex(*pt)for pt in np.reshape(top[1],(3,2))]
  a0=fp.at((a,w,x,y),alpha)
  h=lerp(lerp(w,x,alpha),lerp(x,y,alpha),alpha)
  return [xy(G),join(G-3.-32.j,a0-31.*p.u,a0),
          stamp(h,lerp(x,y,alpha),y),*top[2:],join(b-6.*p.u,e-22.j,L)]
 def kerchief(self,v):
  m=self.m
  z=m(177.,884.)
  t=.583+.291*(self.t-stir.CLEAR)
  spin=.2+2.61*self.q.bring-3.95*event(self.t,205.832,.541)+2.05*event(self.t,206.63,.722)
  with v.at(*xy(z),1.075,spin):
   for j in (0,1):stir.paint(v,stir.scarf(t,j)[0],R,4.68)
  m.paint(v,[(169.,823.),(217.,842.,325.,857.,407.,830.),
            (455.,901.,387.,917.,291.,924.),
            (229.,929.,137.,916.,169.,823.),()],R,5.4)
  with v.at(*xy(z),1.1,spin-2.):
   ink(v,shape((-11.,-24.),(-36.,-19.,-29.,16.,-16.,23.),
         (-13.,27.,14.,24.,17.,17.),(9.,7.,9.,-16.,23.,-23.),
         (1.,-28.,-7.,-25.,-11.,-24.),()),R,4.35)
   v.curve([(-6.,-18.),(-14.,0.,-9.,12.,-3.,16.),(-5.,6.,-7.,-3.,-6.,-18.)],DARK)
 def paint(self,v):
  self.f.thumb(v)
  # A single outside boundary. Strokes dwindle where fur meets fur.
  first=self.first()
  other=self.other()
  ink(v,self.shell,w=5.84)
  with v.at(0.,0.,-1.,0.,1.):
   firstFar=other[1][-2:]
   start=complex(*firstFar)
   u,m,w=[complex(*p)for p in np.array(other[2]).reshape(-1,2)]
   u0=unit(u-start)*2.814j
   u1=unit(w-m)*2.814j
   v.curve([xy(start),stamp(u+u0,m+u1,w+u1),xy(w-u1),stamp(m-u1,u-u0,start),()],DARK)
   v.curve([other[2][-2:],*other[3:-2]],DARK,5.57)
   z=complex(*other[-3][-2:])
   x,y,w=[complex(*p)for p in np.array(other[-2]).reshape(-1,2)]
   u=unit(z-x)*2.8j
   h=unit(w-y)*2.56j
   v.curve([xy(z+u),stamp(x+u,y-h,w),stamp(y+h,x-u,z-u),()],DARK)
   self.far.ink(v,DARK)
  from cushion import Cup
  Cup(self.q).paint(v)
  nearHand=self.f.solid()
  under=shape(*first,())
  self.f.palm(v)
  with v.at():
   v.clipshape(nearHand)
   with v.at(-.53,6.58+.3*self.q.squeeze):v.path(under,0xffd97a4c,0.,.343)
  # The edge of the scarf is behind the near forearm.
  self.kerchief(v)
  v.curve(first+[()],CREAM)
  a0=complex(*first[0])
  a1,a2,a3=[complex(*pt)for pt in np.array(first[1]).reshape(-1,2)]
  u=unit(a3-a2)*2.91j
  v.curve([xy(a0),stamp(a1+.28*u,a2+1.24*u,a3+u),xy(a3-u),
         stamp(a2-1.24*u,a1-.28*u,a0),()],DARK)
  v.curve([first[1][-2:],*first[2:-1]],DARK,5.82)
  z=complex(*first[-2][-2:])
  x,y,w=[complex(*p)for p in np.array(first[-1]).reshape(-1,2)]
  u=unit(z-x)*2.91j
  v.curve([xy(z+u),stamp(x+u,y+u,w),stamp(y-u,x-u,z-u),()],DARK)
  self.f.paw.ink(v,DARK)
  self.skull.face(v)
