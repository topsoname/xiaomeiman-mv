"""A little three-quarter head turns to follow the flower, then the deck.
The dark ear stays on the kitten's right when both cheeks come into view.
"""
from pounce import *
INK=0xff152647
FUR=0xfffff3e2
ACC=0xfffa513a
PAD=0xffff7259
GLOW=0xfffff8ed
SHELL=0xfff6e4d3
def point(z):return (float(z.real),float(z.imag))
def ribbonpath(a,b,d,w):
 # A slender curved stroke, with a pointed end at both sides.
 e=1j*unit(d-a)*w
 p=(4*b-a-d)*.5
 return [point(a),(*point(p-e),*point(d)),(*point(p+e),*point(a)),()]
def ink(v,ops,c=FUR,h=2.12):
 v.curve(ops,c)
 if h>0.:v.curve(ops,INK,h)
def hair(v,a,b,c,w=1.3):
 v.curve(ribbonpath(a,b,c,w),INK)
def aim(yaw,pitch):
 # Orthographic projection of a spherical facial mask. A point on
 # the muzzle moves further than the same mark on the upper forehead.
 a,b=radians(yaw*.644),radians(pitch*.689)
 def uv(x,y,z=0.):
  r=sqrt(max(0.,1-(x/62.)**2-(y/52.)**2))
  d=r*57.+z
  z1=d*cos(b)-y*sin(b)
  return complex(x*cos(a)+z1*sin(a),y*cos(b)+d*sin(b))
 return uv
def earbase(s,yaw,pitch):
 a,b=radians(yaw),radians(pitch)
 return complex(35.*s*cos(a)-8.4*sin(a),-27.-7.*sin(b)-s*3.*sin(a))
def tilt(s,t):
 d=0. if s<0 else .043
 u=t-d
 return -s*(11.*event(u,.072,.212)-9.*event(u,.259,.133)
    +14.*event(u,.391,.34)-9.*event(u,.708,.24)
    +8.*event(u,1.036,.319)+13.*event(u,1.561,.334)
    -6.*event(u,1.921,.264)+9.*event(u,2.164,.384)
    -16.*event(u,2.512,.264)+6.*event(u,2.746,.169)-2.*event(u,2.931,.185))
def earpiece(v,s,yaw,pitch,t):
 # The narrow tip of the nearer ear turns up more slowly.
 p=earbase(s,yaw,pitch)
 r=turn(tilt(s,t))
 q=-sin(radians(yaw))*s
 def at(x,y):return point(p+complex(x*s*(.97+q*.23),y*(.99+.09*q))*r)
 # The outer seam is lost behind the head.
 path=[at(-25.,-8.),(*at(-20.,-18.),*at(5.,-44.),*at(16.,-45.)),
       (*at(25.,-46.),*at(30.,-12.),*at(21.,10.)),
       (*at(19.,16.),*at(15.,22.),*at(10.,27.)),at(-25.,-8.),()]
 ink(v,path,h=2.44)
 if s<0:
  v.curve([at(-18.,-10.),(*at(-10.,-22.),*at(6.,-37.),*at(14.,-38.)),
    (*at(19.,-36.),*at(24.,-12.),*at(15.,7.)),(*at(0.,2.),*at(-18.,-10.)),()],INK)
 else:
  v.curve([at(14.,-37.),(*at(7.,-30.),*at(2.,-23.),*at(2.,-17.)),
     (*at(8.,-17.),*at(13.,-9.),*at(14.,-2.)),
     (*at(10.,-9.),*at(4.,-15.),*at(-4.,-14.)),
     (*at(1.,-24.),*at(8.,-33.),*at(14.,-37.)),()],INK)

def iris(v,s,open_,look,bliss):
 # The lower edge of the same ink stroke is both the lid and the
 # clipping boundary of the pupil. It continues through the held blink.
 a=sat(open_)
 shut=S(a,.69,.0)
 y=3.54*(1.-a)+.37
 x=11.59+1.38*a
 g=2.04+10.4*a
 nasal=(-x,y+1.18)
 outer=(x+.27,y-.99*shut)
 u=(-x+.68+4.6*shut, y-1.21*g)
 h=(x-.95-4.6*shut,y-1.20*g)
 r=4.9+1.32*shut
 v1=(u[0]-.2,u[1]-r)
 v2=(h[0]+.56,h[1]-r)
 inside=S(a,.002,.895)
 b1=(lerp(u[0],-x+4.,inside),lerp(u[1],y+g*.451,inside))
 b2=(lerp(h[0],x-2.42,inside),lerp(h[1],y+g*.451,inside))
 with v.at(0.,0.,float(s),0.,1.):
  if a>.003:
   with v.at():
    gap=sk.Path()
    gap.moveTo(*nasal)
    gap.cubicTo(u[0],u[1]-1.54,h[0],h[1]-1.54,*outer)
    gap.cubicTo(*b2,*b1,*nasal)
    gap.close()
    v.clipshape(gap)
    v.path(gap,GLOW)
    px=look.real*3.95*s
    py=look.imag*1.6-2.84
    v.oval(px,py,18.66,24.85,INK)
    v.oval(px+3.42*s,max(py-2.44,-7.28*a),5.4*a**.52,6.37*a**.59,GLOW)
    v.oval(px-5.1*s,py+2.88,3.22*a**.65,3.68*a**.65,GLOW)
  v.curve([nasal,(*v1,*v2,*outer),(*h,*u,*nasal),()],INK)
def smile(v,m):
 w=10.68+1.84*m
 d=1.3+27.*m
 if m>.012:
  p=[(-w,2.),(-8.,4.,-3.,1.,0.,-.53),(3.,2.,7.,3.8,w,1.57),
    (.89*w,.52*d,.46*w,d,0.,d),(-.54*w,d,-w,.54*d,-w,2.),()]
  ink(v,p,ACC,1.63)
 v.curve([(-13.,-1.4),(-10.,2.77,-4.,2.6,0.,-1.9),(3.4,1.2,8.,3.2,13.8,-1.43),
    (12.4,4.6,5.33,4.86,0.,1.02),(-6.2,5.53,-12.35,4.05,-13.,-1.4),()],INK)
def purr(v,m):
 if m<=.0:return smile(v,0.)
 m=m*(1.-.171*S(m,.274,.47))
 w,d,level=S(m,.0,.253),1.02+27.*m,S(m,.061,.359)
 y=lerp(4.6,1.73+.314*d,level)
 q=lerp(4.86,d,w)
 e=lerp(5.53,d,w)
 c=lerp(12.4,12.23,level)
 h=lerp(5.33,6.46,level)
 sides=[(-13.,-1.4),(-10.,2.77,-4.,2.6,0.,-1.9),(3.4,1.2,8.,3.2,13.8,-1.43)]
 old=[(13.8,-1.43),(12.4,4.6,5.33,4.86,0.,1.02),(-6.2,5.53,-12.35,4.05,-13.,-1.4)]
 arc=[(c,y,h,q,0.,d),(-6.2,e,-12.35,y-.55*(1.-w),-13.,-1.4)]
 v.curve([*sides,*arc,()],INK)
 if m>.052:
  with v.at():
   v.clipshape(shape(*old,(-15.,28.),(16.,28.),()))
   with v.at(.0,-1.73,1.-.069*level,0.,1.):v.curve([*sides,*arc,()],ACC)
def face(v,t,yaw=-20.,pitch=-15.,opening=.58,lids=(1.,1.),look=-.45-.29j,blush=0.,tufts=None,soft=False,liner=iris):
 ang=radians(yaw)
 uv=aim(yaw,pitch)
 for s in (-1,1):earpiece(v,s,yaw,pitch,t)
 # Keep an even muzzle silhouette while the features travel round it.
 side=sin(ang)
 path=[(-61.,9.),(-60.,-25.,-34.,-51.,0.,-51.),
    (39.,-51.,61.,-24.,61.,9.),
    (61.,33.,29.,45.,4.*side,45.),
    (-35.,45.,-61.,31.,-61.,9.),()]
 ink(v,path,h=2.33)
 for s,slit in zip((-1,1),lids):
  e=uv(s*22.9,-2.73,.81)
  sx=(1.-s*side*.23)*(.961+.048*cos(ang))
  with v.at(*point(e),sx,1.2*s+s*side*4.2,1.):
   liner(v,s,slit,look,1.-slit)
  if blush>0.:
   for j in range(3):
    q=uv(s*32.+4.*(j-1),8.)
    v.bar(*point(q),6.15,-67.,ACC,1.5,blush)
 nose=uv(0.,1.22,4.)
 with v.at(*point(nose),1.):
  v.curve([(-3.5,-1.23),(-2.4,-2.87,2.8,-2.5,3.54,-1.34),
           (4.,-.51,1.67,1.74,.2,1.88),(-1.,1.88,-4.,-.18,-3.5,-1.23),()],INK)
 z=uv(0.,7.96,4.)
 with v.at(*point(z),1.-.1*abs(side)):
  if soft:purr(v,opening)
  else:smile(v,opening)
 for root,c,tip,width in (whiskers(t,yaw,pitch) if tufts is None else tufts):
  hair(v,root,c,tip,width)
def whiskers(t,yaw,pitch):
 uv=aim(yaw,pitch)
 side=sin(radians(yaw))
 for s in (-1,1):
  for i in range(3):
   root=uv(s*(40.+.93*i),6.+4.623*i,1.)
   fan=S(t,.775,1.218)*S(t,1.726,1.437) if s<0 else .0
   recoil=S(t,2.433,2.552)*S(t,2.873,2.677) if s<0 else 0.
   w=(34.8-3.83*fan-3.36*recoil)*(1.-.20*s*side)
   arc=4.2+.54*fan
   tip=root+complex(w*s,(-5.+i*9.)+1.45*sin(t*7.-i*.7+s)-7.67*fan)
   yield root,.5*(root+tip)-arc*1j,tip,1.53-.17*i

# Eyes shift before the bridge of the nose. Let the ears carry the
# abrupt change of acceleration rather than tipping the whole head.
YAW=K(-.54,-13.,-.09,-22.,.184,-23.,.484,-26.,OFF,-21.,1.114,-23.,
      1.407,-18.,1.623,-9.,1.815,-7.,2.059,-15.,2.331,-23.,2.544,-19.,
      2.674,-18.,2.906,-4.,3.127,-4.5)
PITCH=K(-.54,0.,-.109,-13.,.208,-24.,.39,-20.,LOAD,-16.,.693,-22.,OFF,-26.,
        1.217,-15.,1.336,-11.,1.436,-19.,1.697,-13.,1.852,-10.,
        2.064,5.,2.286,16.,2.488,18.,2.643,7.,2.842,-7.,2.967,-5.,3.133,-4.)
BANK=K(-.58,6.,-.14,9.,.188,14.,.384,12.,.555,3.,.67,8.,.845,18.,1.123,13.,
       1.318,8.,1.42,11.,1.49,18.,1.647,20.,1.793,9.,1.973,2.,2.286,-8.,
       2.505,-11.,2.68,-4.,2.804,8.,2.936,11.,3.122,7.)
MEW=K(-.413,.1,-.129,.04,.213,.47,.319,.29,.45,0.,LOAD,0.,.75,.43,.98,.88,
      1.243,1.,1.36,.68,1.449,.56,1.774,.92,1.938,.22,2.127,.0,2.351,.15,
      2.508,.18,2.586,.0,2.743,0.,2.885,.66,2.947,.9,3.203,.74)
LID=K(-.5,.89,-.124,.93,.213,1.,.352,.83,.496,.78,.607,1.,1.26,.994,1.335,.76,
      1.392,0.,1.57,0.,1.746,.94,1.862,.94,1.914,.75,1.973,.978,2.36,.95,
      2.512,.86,2.579,0.,2.742,0.,2.86,.94,2.932,1.,3.1,.92)
GAZE_DIR=linecurve(-.35,-.24,-.05,-.147,-.57,-.46,.048,-.57,-.68,.48,-.69,-.65,
       .786,-.77,-.47,1.252,-.98,-.22,1.487,-.89,-.65,1.79,-.35,-.76,1.881,-.36,-.63,
       1.991,-.34,.82,2.191,-.07,.96,2.45,.11,.74,2.63,.06,.68,2.804,-.01,.0,3.199,.06,-.1)
def view(t):
 return (YAW(t),PITCH(t),MEW(t),(LID(t+.008),LID(t-.005)),GAZE_DIR(t),
       .78*S(t,1.313,1.563)-.48*S(t,1.877,2.203)+.58*S(t,2.562,2.874))
def brooch(q):
 t=q.t
 from sorrel import socket
 hook=socket(YAW(t),PITCH(t),t)
 return q.head+hook*turn(BANK(t))*q.s
def portrait(v,q):
 with v.at(*point(q.head),q.s,BANK(q.t)):
  face(v,q.t,*view(q.t))
