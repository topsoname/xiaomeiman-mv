"""A tiny weight on her forefinger, between an exhale and the last two words."""
from paper import *
from indicate import keys,turn,xy,stamp
from stagebody import vec,local,project
from acting_curves import Curve as K
from foreprint import Finger,Forefoot
from cmath import phase
import doze
import closewear as cw,handfold as hf,claspink as ci,kitlook as cat
RUN=205.301
LAND=.271
RISE=205.037
CUT=12318.5/60.
CLEAR=12344.5/60.
INK=cat.INK
FUR=cat.FUR
def unit(p):return p/max(.00001,abs(p))
def pos(p):return complex(*project(p))
def point(z,d):return local(z.real,z.imag,d)
def pressure(t):return K(.267,0.,.28,.38,.317,.924,.361,.766,.418,.549,.478,.712,.558,.403)(t)
def hop(t):
 dx=keys(t,((-.044,-230.,411.),(.073,-172.,630.),(.139,-128.,612.),(.187,-81.,1376.),(.23,-19.,953.),(LAND,.0,.0)))
 dy=keys(t,((-.044,704.,-4620.),(.062,244.,-3700.),(.138,-5.,-1399.),(.193,-40.,0.),
    (.235,-23.,768.),(LAND,0.,236.),(.288,0.,.0)))
 dy=min(dy,0.) if t>.25 else dy
 return dx+1j*(dy+52.*(1.-S(t,.008,.079)))
def gaze(t):
 short=keys(t,((-.068,712.,-5261.),(.018,338.,-4606.),(.086,-19.,-3790.),(.14,-155.,-1287.),
    (.189,-184.,0.),(.251,-167.,287.),(.345,-143.,0.),(.4,-150.,-145.),(.526,-191.,-313.)))
 left=keys(t,((-.043,-353.,371.),(.106,-303.,368.),(.208,-265.,354.),
           (.279,-241.,274.),(.369,-220.,111.),(.531,-205.,99.)))
 return left+1j*short
def bend(o,w,a,b):
 d=w-o
 k=np.linalg.norm(d)
 u=d/k
 z=(a*a-b*b+k*k)/(2.*k)
 hint=vec(-.23,.88,1.536)
 r=hint-(hint@u)*u
 return o+u*z+sqrt(max(0.,a*a-z*z))*r/np.linalg.norm(r),k-a-b
def action(t):
 # She is already beginning to uncurl when the ears enter the frame.
 # Meet the finger on the same exposure, without a rushed jump to it.
 if t>=.251:return t
 return keys(t,((-.362,-.1,.411),(-.225,0.,.411),(.0,.086,.517),(.135,.174,.88),(.251,.251,1.0)))
class Cue:
 def __init__(self,T):
  self.T=T
  t=self.t=action(T-RUN)
  self.rear,self.near=hf.clasp(T)
  f=self.finger=Finger(self.near)
  self.seat=seat=f.hold()
  self.load=k=pressure(t)
  angle=keys(t,((-.072,24.,-65.),(.089,-4.,-251.),(.17,-21.,0.),(.228,-7.,285.),(.271,0.,0.)))
  self.paw=p=Forefoot(seat,hop(t),angle,k,S(t,.228,.29),1.02,1.-S(t,.095,.254))
  self.head=h=p.base+gaze(t)+1j*(35.*(1.-S(t,.0,.057)))
  self.body=h+complex(-19.-19.*S(t,.21,.473),197.)
  self.aim=K(-.06,-8.,.13,-4.,.221,1.4,.347,-11.,.512,-14.)(t)
  self.yaw=K(-.08,22.,.06,29.,.231,32.,.41,21.,.523,19.)(t)
  self.pitch=K(-.05,11.,.219,6.2,.308,3.9,.41,-13.,.55,-15.)(t)
  self.chest=a=self.body+74.-17.j
  z=242.+24.*S(t,.02,.225)
  O=point(a,z)
  W=point(p.neck,244.+74.*(1.-S(t,.067,.271)))
  E,self.error=bend(O,W,84.,107.)
  self.arm=(O,E,W)
  self.elbow=pos(E)
 def eyes(self):
  t=self.t
  look=lerp(.81+.63j,.49-.883j,S(t,.21,.331))
  return look,lid(t)
def camera(t):
 u=t-RUN
 k=1.795+.136*S(u,.016,.511)
 # Frame just below her eyelashes. Keep the smile and the ear through
 # the first rise. The drift follows the weight as she lifts her hand.
 top=574.-6.5*S(u,-.042,.137)+6.1*S(u,.216,.483)
 centre=complex(441.-33.*S(u,.195,.563)-20.4*S(t,205.263,205.552),top)
 return 960.-k*centre,k
def paint(v,p,c=FUR,w=5.376):
 v.path(p,c);v.path(p,INK,w)

def chest(q):
 def p(x,y):return q.body+complex(x,y)*turn(-6.)
 g=S(q.t,.126,.269)
 edge=79.+44.*g
 b=97.+24.*g
 return shape(xy(p(-98.,-106.)),stamp(p(-116.,-50.),p(-194.,105.),p(-96.,230.)),
    stamp(p(-51.,298.),p(b+23.,302.),p(b,140.)),
    stamp(p(b-3.,103.),p(edge,80.),p(edge,42.)),
    stamp(p(edge,-29.),p(149.,-91.),p(123.,-121.)),
    stamp(p(116.,-136.),p(79.,-137.),p(74.,-139.)),())
def curled(q):
 # The far paw trails the rise, initially behind the shoulder. It rolls
 # inward a little later than the near one. Two equal-length rigs share
 # the ribcage, at different depths.
 t=q.t
 close=S(t,.241,.432)
 drift=event(t,.112,.277)
 z=q.body+complex(105.+21.*close+5.64*drift,62.+12.5*close+7.34*drift)
 a=turn(29.-17.2*close-6.4*drift)
 s=.872
 anchors=[(z+(i-1.5)*23.12*a*s,a) for i in range(4)]
 p=Forefoot(anchors,press=.33+.12*drift,size=s)
 A=point(q.body+35.-44.j,127.)
 W=point(p.neck,162.)
 u=W-A
 k=np.linalg.norm(u)
 n=u/k
 pole=vec(-.715,.731,-.139)
 b=pole-n*(pole@n)
 m=(84.**2-107.**2+k**2)/(2.*k)
 E=A+m*n+sqrt(max(.0,84.**2-m*m))*b/np.linalg.norm(b)
 return p,(A,E,W)
def distant(v,q):
 p,(A,E,W)=curled(q)
 h=pos(E)
 top,n,_=p.wrist()
 f=unit(p.neck-h)
 mid=lerp(h,pos(A),.446)
 chain=[xy(mid-32.j),stamp(lerp(top,mid,.59)-41.j,top-29.*p.u,top),
        *p.edge()[1:],stamp(n-23.*p.u,mid+36.j+25.*f,mid+35.j),()]
 paint(v,shape(*chain),w=5.21)
 p.ink(v,INK)
def pack(v,q):paint(v,chest(q))
def lean(t):return K(-.24,-11.,.03,-27.,.145,-18.,.227,7.,.332,-2.,.437,-12.,.568,-5.,.761,4.,.93,1.3)(t)
def scarf(t,j,n=25):
 from kerchief import quad,tangent
 r=[0.j]
 w=[11.]
 span=124.+9.*j
 for i in range(n):
  f=(i+.5)/n
  a=183.-j*34.+(19.-2.1*j)*sin(f*5.15-.62)
  a+=lean(t-.128*f-.032*j)+2.65*cos(5.6*t-2.3*f)
  r.append(r[-1]+turn(a)*span/n)
  u=(i+1.)/n
  b=11.+9.6*sin(3.*u-.31)**2
  b*=1.-S(u,.657,1.037)*.964
  w.append(b)
 e=tangent(r)
 a=[z+1.j*u*m for z,u,m in zip(r,e,w)]
 b=[z-1.j*u*m for z,u,m in zip(r,e,w)]

 return shape(*quad(a),*quad(b[::-1]),()),r
def tie(v,q):
 with v.at(*xy(q.body),1.,-6.):
  with v.at(-98.,-70.):
   for j in (0,1):paint(v,scarf(q.t,j)[0],R,4.72)
  paint(v,shape((-104.,-103.),(-62.,-128.,84.,-123.,106.,-117.),
        (136.,-63.,92.,-42.,41.,-39.),(-64.,-27.,-128.,-38.,-104.,-103.),()),R,4.94)
  with v.at(-98.,-70.,1.,.215*lean(q.t)):
   paint(v,shape((-11.,-24.),(-36.,-19.,-29.,16.,-16.,23.),
        (-13.,27.,14.,24.,17.,17.),(9.,7.,9.,-16.,23.,-23.),(1.,-28.,-7.,-25.,-11.,-24.),()),R,4.21)
   v.curve([(-6.,-18.),(-14.,0.,-9.,12.,-3.,16.),(-5.,6.,-7.,-3.,-6.,-18.)],INK)
def whisk(q):
 t=q.t
 uv=cat.aim(q.yaw,q.pitch)
 guides=[]
 pitch=sin(radians(q.pitch))
 side=sin(radians(q.yaw))
 drift=1.6*sin(t*9.5-.7)-1.48*event(t,.269,.245)
 for s in (-1,1):
  for i in range(3):
   start=uv(s*(32.41+.95*i),7.69+i*4.22,1.6)
   fall=.93*sin(t*9.5-i*.3+.7*s)+drift
   if s<0:
    end=complex(-(54.08-2.15*i-1.88*i*i),3.61+10.334*i+fall*.6+pitch*24.)
    end+=complex(-.6,2.11)
   else:
    offset=complex(-1.66*i-2.91-2.11*side,.813)
    start+=offset+1.03j
    end=complex(55.9-1.12*i*i,5.+7.41*i+.26*fall+pitch*33.)
    end+=complex(-.17-.71*i, .6*i)
   u=end-start
   n=-1j*min(abs(u)*.128,3.21)
   mid=lerp(start,end,.5)+n
   guides.append((start,mid,end,(1.401-.109*i)*(1. if s<0 else .933)))
 return guides
def head(v,q):
 look,a=q.eyes()
 with v.at(*xy(q.head),2.578,q.aim):
  cat.face(v,q.t,q.yaw,q.pitch,0.,(a,lid(q.t+.006)),look,tufts=whisk(q),liner=doze.close)
def lid(t):
 return K(.03,.588,.126,.809,.175,.777,.236,.0,.291,.0,.387,.945,.479,.93)(t)
def reach(q):
 p=q.paw
 o,e,w=q.chest,q.elbow,p.neck
 f=unit(w-e)
 d=f*1j
 r=unit(w-o)*1j
 top,n,tip=p.wrist()
 hi=lerp(e,.49*o+.51*w,.628)-d*38.
 bend=S(q.t,.087,.173)
 hi=lerp(hi,lerp(top,q.head+101.+73.j,.5)-(5.7+7.53*q.load)*1.j,bend)
 lo=lerp(e,.46*o+.54*w,.173)+d*39.
 A=lerp(q.body+23.-81.j,q.head+43.+37.j,bend)
 B=q.body+13.+1j*(33.+33.*(1.-S(q.t,.145,.273)))
 left=abs(top-hi)
 stem=abs(lo-n)
 s=lerp(p.u,f,S(q.t,.231,.041)*.122)
 tangent=lerp(f,unit(top-A),bend)
 limb=[
  xy(A),stamp(A+unit(hi-A)*28.,hi-tangent*19.,hi),
  stamp(hi+tangent*.407*left,top-s*.4*left,top),*p.edge()[1:],
  stamp(n-10.933*p.u,lo+.498*stem*f,lo),
  stamp(lo-min(41.,.34*abs(lo-B))*f,B+unit(lo-B)*21.-7.3j,B)]
 return limb
def step(v,q,front=None):
 ops=reach(q)
 limb=shape(*ops,())
 if front is not None and q.t>.213:
  with v.at():
   v.clipshape(front)
   d=1.-S(q.t,.226,.282)
   with v.at(1.4+d,4.3+.83*q.load+4.2*d):
    v.path(limb,INK,0.,(.32+.235*q.load)*(1.-d))
 silhouette=sk.Op(chest(q),limb,sk.PathOp.kUnion_PathOp)
 paint(v,silhouette,w=5.39)
 v.path(shape(ops[3][-2:],*ops[4:-1]),INK,5.39)
 # This short crease fades into the chest. No seam around the shoulder.
 r=complex(*ops[-2][-2:])
 a,b,c=[complex(*u)for u in np.asarray(ops[-1]).reshape(-1,2)]
 u=unit(r-a)*2.71j
 v.curve([xy(r+u),stamp(a+u,b+1.47j,c),stamp(b-1.47j,a-u,r-u),()],INK)
 q.paw.ink(v,INK)
def perform(v,q,mode=0):
 cw.front(v,q.T)
 ci.thumb(v,q.near)
 ci.thumb(v,q.rear)
 back=ci.lines(v,q.rear)
 distant(v,q)
 p=ci.lines(v,q.near,True,back)
 step(v,q,p)
 tie(v,q)
 head(v,q)
 if mode:
  v.poly([xy(pos(p))for p in q.arm],U,5.)
  for p in q.arm:v.dot(*xy(pos(p)),8.,R)
def insert(v,T,mode=0):
 v.all(C)
 d,k=camera(T)
 with v.at(*xy(d),k):perform(v,Cue(T),mode)
