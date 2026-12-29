"""Spreading snapshots. Each print has a surface normal and a narrow cut edge.
The hand-drawn card lives in a separate cel; retain its four measured corners.
"""
from paper import *
from indicate import keys
from rp_tint import gradient,field,brush
import daystrip as gate
import silver
from silver import grip,posemat
from graphics import glints
from brises import wash
from rp_room import lightmap,quad

base_perspective=silver.perspective
base_silver=silver.draw
base_plates=gate.plates
base_sky=gate.sky

def swing(t):
 # A controlled turn, easing into the grip. Decouple the yaw from the
 # translation so the hand does not accelerate the photograph twice.
 return keys(t,((93.985,5.,0.),(94.096,11.6,122.),(94.278,47.2,235.),
    (94.451,90.4,232.),(94.544,110.4,193.),(94.654,127.48,109.),
    (94.749,132.96,7.1),(94.818,133.04,0.)))

def projection(x,y,z,roll,yaw,tilt,t,follow=False):
 if not follow or t<=93.985 or t>=94.759:
  return base_perspective(x,y,z,roll,yaw,tilt,t,follow)
 # Follow still owns the perspective and registration. Compensate only
 # for the second, implicit, push in its pan channel.
 k=ease(res(t,94.286,94.826))
 m=S(t,94.618,94.759)
 yaw=lerp((swing(t)-133.04*k)/(1.-k),yaw,m)
 return base_perspective(x,y,z,roll,yaw,tilt,t,follow)

def array(t):
 cards=[]
 for i,(x,y,z,r,a,b) in base_plates(t):
  if i==3:
   # Leave room for the dog to advance past the tram.
   path=event(t,92.82,1.27)
   x+=19.*path
   y-=54.*path
  cards.append((i,(x,y,z,r,a,b)))
 return cards

@lightmap
def skylight(v,sky,strength,x,y,r):
 v.all(mix(C,L,sky))
 gradient(v,(1122.,-27.),(980.,1108.),[op(0xff75b5f6,.291*strength),op(L,.0),
    op(0xfffff7e1,.477*strength)],[.0,.433,1.])
 field(v,x,y,r*2.272,r*2.113,C,.516*strength)
 field(v,x,y,r*1.328,r*1.34,0xffffdb9e,.291*strength)

def bright(v,t):
 if t<91.086:return base_sky(v,t)
 sky=S(t,91.086,92.03)
 center,r=gate.core(t)
 x,y=center.real,center.imag
 strength=sky*(1.-S(t,94.417,94.976))
 ring=sky*(1.-S(t,93.747,94.729))
 # Warmth retained in the sun and a distinct skylight near the upper edge.
 skylight(v,sky,strength,x,y,r)
 v.dot(x,y,r,R)
 with v.at():
  v.disc(x,y,r)
  gradient(v,(x-r*.582,y-r),(x+r*.322,y+r),
   [op(P,.191*strength),op(R,.0),op(0xffc02331,.193*strength)],[.0,.431,1.])
 v.dot(x,y,r+13.,C,ring,3.6)
 with v.at(x,y,1.,-16.*(t-91.6)):
  for j in range(42):
   a=j*360./42.
   p=r+34.
   v.line(*pt(0.,0.,p,a),*pt(0.,0.,p+(35.+17.*(j%3==0))*ring,a),C,4.,ring)
 glints(v,960.,520.,1835.,936.,22,C,178,1.4*ring)
 if t>91.385:
  with wash(v,S(t,91.385,91.814)):gate.germ(v,t)

def coat(v,j,t,reverse,yaw,tilt,facing,h):
 # A broad sky reflection, controlled by the negative's orientation.
 if h<.003:return
 if reverse:
  f=h*(1.-S(t,94.554,94.784))
  if f<.002:return
  with v.at():
   v.clip(-343.,-394.,687.,719.)
   gradient(v,(-328.,-183.),(394.,322.),[op(J,.28*f),op(J,.0),op(D,.32*f)],[.0,.43,1.])
  return
 inspect=S(t,93.341,93.944) if j==2 else .0
 depth=S(t,91.264,91.877)*(1.-S(t,94.027,94.819))
 dark=(.083*max(.0,-tilt/9.)+.064*(1.-facing))*depth*(1.-inspect)
 with v.at():
  v.clip(-360.,-404.,720.,720.,1.)
  if dark>0.:v.all(N,dark)
  angle=(yaw+tilt*.71)*.97
  # A single broad glint crosses the selected negative as it turns over.
  # No random light is introduced on any of the frozen pictures.
  xc=lerp(-16.6*angle,870.-20.*angle,inspect)
  shine=(.064+.034*abs(sin(radians(angle))))*depth
  gloss=lerp(shine,.235*S(t,94.009,94.317),inspect)*h
  if gloss>.001:
   colors=[op(WH,gloss*s) for s in (.0,.521,.877,.603,.264,.0)]
   gradient(v,(xc-294.,-152.),(xc+294.,36.),colors,[0.,.255,.317,.392,.678,1.])
  # Dye is slightly denser at the edge of the emulsion.
  v.sq(0.,-44.,722.,722.,N,.0,.18*h,8.3)
 if h>.015:
  v.line(-395.,-441.,395.,-441.,WH,4.7,h*.694)
  v.line(-395.,-441.,-395.,441.,WH,4.1,h*.551)
  v.line(-395.,441.,395.,441.,0xffce967d,4.6,h*.409)

def envelope(points):
 # Convex hull of front and rear planes. Joining these planes is critical
 # on the exact edge-on frame: two individually stroked quadrilaterals
 # leave a slit the width of the paper itself.
 q=sorted(set(points))
 def half(seq):
  a=[]
  for p in seq:
   while len(a)>1:
    x,y=a[-2];u,w=a[-1]
    if (u-x)*(p[1]-y)-(w-y)*(p[0]-x)>1.e-5:break
    a.pop()
   a.append(p)
  return a
 return half(q)[:-1]+half(q[::-1])[:-1]

def stock(v,i,x,y,z,roll,yaw,tilt,t,border,shadow,follow,front):
 time=v.t
 if not 91.264<=time<98.57:
  return base_silver(v,i,x,y,z,roll,yaw,tilt,t,border,shadow,follow,front)
 if z<=.005:return
 pts,back,facing=projection(x,y,z,roll,yaw,tilt,time,follow)
 xs,ys=zip(*pts)
 if v.c.quickReject(sk.Rect.MakeLTRB(min(xs)-45.,min(ys)-42.,max(xs)+53.,max(ys)+64.)):return
 path=polygon(pts);path.close()
 M=posemat(pts)
 # All airborne photos and the table use the same illumination, but
 # contact tightens the cast as each loose print lands.
 lift=S(time,91.648,92.138)
 down=S(time,94.613,96.532)
 hero=i==2 and follow
 spread=lerp(22.+31.*(z-.312),5.,down)
 fade=lift*(1.-S(time,94.325,94.782) if hero else 1.)
 if fade>.001:
  quad(v,pts,spread*.31,spread*.709,N,.117*fade,8.-down*4.)
  quad(v,pts,spread*.197,spread*.36,N,.136*fade,1.24-.63*down)
 # The side of the print remains visible when the projected image vanishes.
 live=S(time,91.634,91.839)
 sun_yaw=swing(time) if hero and 93.985<time<94.818 else yaw
 theta,a,b=map(radians,(roll,sun_yaw,tilt))
 act=1.-S(time,94.638,94.787) if hero else 1.
 k=(.24+3.98*z)*live*act
 nx,ny=sin(a)*cos(b),-sin(b)
 dx=k*(nx*cos(theta)-ny*sin(theta))
 dy=k*(nx*sin(theta)+ny*cos(theta))
 if k>.002:
  rim=envelope([(x+j*dx,y+j*dy) for x,y in pts for j in (-1,1)])
  v.poly(rim,mix(C,0xffcd9777,.35),0.,live*act,True)
  v.poly(rim,N,max(.89,3.74*z),.927*live*act,True)
 if M is None or facing<=.0038:return
 sign=1. if back else -1.
 with v.at(sign*dx,sign*dy):
  base_silver(v,i,x,y,z,roll,yaw,tilt,t,border,shadow,follow,front)
  if facing<.038:return
  v.c.concat(M)
  v.c.scale(1/804.,1/896.)
  v.c.translate(402.,448.)
  coat(v,i,time,back,sun_yaw,tilt,facing,live*S(facing,.034,.177))

def install():
 gate.sky=bright
 gate.plates=array
 silver.draw=stock
 silver.perspective=projection
