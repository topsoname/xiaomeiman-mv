"""The same promenade cat, seen below the red light.
Optical stage has a near lane and a far lane. Each ankle's contact
shadow is on the lane under its own sole. +depth faces the glass eye.
"""
from paper import *
from kerb34 import rig
import gait
FAR=-15.0
NEAR=12.
def rise(t,a,b,c):
 return S(t,a,b)*(1.-S(t,b,c))
def tail(v,r,f,t):
 # Chain of solid, round tapered sections. The compression after the
 # last stride passes down the tail, then the tip folds by itself.
 x,y=r.tip
 v.depth=-3.0
 pts=[(x,y)]
 for j in range(16):
  k=(j+.5)/16.
  phase=t-.29*k
  ang=185+91*sin(k*2.149)-66*S(k,.63,1.)
  ang+=(6+8*k)*sin(f*tau*.52-k*2.52)+3.6*cos(f*tau*1.13-k*4.76)
  wake=rise(phase,24.82,25.16,25.56)-.44*rise(phase,25.16,25.565,26.233)
  turn=rise(phase,25.09,25.537,26.223)
  ang+=16.*wake-3.6*turn+(7.*wake-18.*turn)*k*k*k
  ang+=S(phase,25.16,25.654)*(6.16+3.07*k)
  x,y=pt(x,y,11.08,ang)
  pts.append((x,y))
 path=sk.Path();path.moveTo(*pts[0])
 for a,b in zip(pts[1:],pts[2:]):
  path.quadTo(*a,.5*(a[0]+b[0]),.5*(a[1]+b[1]))
 path.lineTo(*pts[-1])
 v.path(path,N,21.3);v.dot(x,y,10.6,N)
def neck(v,t,ph,turn):
 # It hangs from the clasp, with the free end following later.
 call=S(t,25.155,25.562)
 v.curve([(-46.,24.),(-33.,39.,11.,50.,30.,34.)],R,13.2)
 v.curve([(-35.,29.),(-7.,40.,15.,41.,26.,36.)],P,2.67,.72)
 a=-36.;b=35.
 v.oval(a,b,21.,20.,0xffcf4839)
 v.oval(a,b-3.,19.5,15.,R)
 t1=t-.09
 drift=sin(t1*5.1-1.9)
 flutter=sin(t1*7.61+1.26)
 drop=rise(t1,24.896,25.234,25.617)
 with v.at(a,b,1.-.096*call,-turn*.416-3.7*drift-.7):
  end=-20.+drift*7.99+flutter*6.47+drop*13.2+3.7*call
  top=-26.-11.*drift
  v.curve([(0.,-6.),(-41.,-11.,-70.,top,-113.,end),
    (-96.,end+7.),(-106.,end+19.),(-55.,end+8.,-43.,5.,.0,6.),()],R)
  v.curve([(-1.,-6.),(-47.,-11.,-70.,top,-113.,end),
    (-74.,top+8.,-42.,-4.,-1.,-6.),()],0xffffcb76,.0,.65)
  end=12.+7.*sin(t*6.18+.84)+8.*drop-.74*drift
  v.curve([(.0,-5.),(-27.,4.,-59.,end+17.,-91.,end),
    (-78.,end+1.),(-84.,end-12.),(-45.,end+4.,-27.,-6.,.0,-5.),()],0xfffc653f)
  v.dot(.0,.0,9.4,R)
def face(v,t):
 # Upper tip leads the nod as if catching the light.
 ear=rise(t,24.713,24.832,25.094)*9.+rise(t,25.895,26.034,26.212)*9.
 v.curve([(-47,-3),(-56,-31,-54,-63+ear,-50,-68+ear),(-44,-70+ear,-13,-48,-6,-37),
   (11,-36,31,-61,39,-63),(46,-61,47,-30,47,-14),(56,-5,55,1,61,9),
   (60,21,49,24,42,30),(25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],N)
 v.oval(0,-2,109,86,N)
 v.curve([(-44,-53+ear),(-36,-51+ear,-30,-44,-25,-38),
       (-32,-37,-39,-32,-42,-27),(-44,-34,-45,-44+ear,-44,-53+ear),()],J,.0,.366)
 v.curve([(21,-39),(28,-45,33,-50,37,-54),(39,-50,40,-40,38,-32),
       (34,-34,29,-38,21,-39),()],X,.0,.302)
 glance=S(t,25.039,25.234)
 hot=rise(t,25.204,25.418,25.648)
 v.oval(27.,-1.,15.85,18.7,mix(C,0xffffcd90,hot*.57))
 v.oval(28.85,-.9-glance*2.55,8.63,11.34,N)
 v.dot(26.25,-4.9-glance*1.16,2.34,C)
 v.oval(58.,7.,11.9,9.95,R)
 v.line(38.,16.,64.,13.,N,2.4)
 v.line(37.,18.,62.,23.,N,2.4)
def body(p,t,r,ph):
 with p.at(*r.origin,r.zoom,r.theta):
  tail(p,r,ph,t)
  p.depth=FAR
  for f in r.paws[:2]:gait.paw(p,f,mix(N,U,.31))
  p.depth=.0
  x,y=r.rear;X,Y=r.chest
  flex=r.tension*6.
  p.curve([(x-34,y+14),(x-49,y-14,x-25,y-46,x+2,y-44),
   (x+57,y-43+flex,X-42,Y-40+flex,X-1,Y-39),(X+44,Y-42,X+45,Y+8,X+23,Y+24),
   (X+3,Y+41,X-16,Y+42,X-42,Y+41),(x+58,y+42+flex,x+33,y+29,x+13,y+31),
   (x-13,y+34,x-30,y+29,x-34,y+14),()],N)
  p.depth=NEAR
  for f in r.paws[2:]:gait.paw(p,f,N)
  hx,hy=r.head
  p.depth=3.4
  gait.link(p,(X,Y),(hx-8,hy+9),33.8,34.,N)
  with p.at(hx,hy,1.,r.turn):
   p.depth=7.
   face(p,t)
   p.depth=12.
   neck(p,t,ph,r.turn)
def performance(p,t):
 r,ph=rig(t)
 with p.at(.0,.0,-1.,.0,1.):
  p.depth=.0
  p.oval(r.origin[0]+6.,2.3,252.,9.3,D,.31)
  for j,f in enumerate(r.paws):
   h=S(f.lift,25.,.0)
   p.depth=FAR if j<2 else NEAR
   p.oval(f.contact[0]+5.,.4,49.-9.*h,7.4,D,.137+.58*h)
  p.depth=.0
  body(p,t,r,ph)
 return r
