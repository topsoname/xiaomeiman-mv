"""Gulls, seen from the ferry. A single graphic contour over two wing
sections and a small solid body. All poses are analytical, including glides.
"""
from paper import *
from acting_curves import Curve
humerus=Curve(0,43,.08,38,.236,14,.381,-11,.453,-15,.575,-8,.741,19,.891,38,1.,43)
primaries=Curve(0,17,.092,25,.21,16,.392,-10,.541,-32,.653,-36,.783,-26,.92,-3,1,17)
turn=Curve(0,.06,.18,0,.484,0,.628,.57,.769,1.,.905,.52,1.,.06)
heave=Curve(0,.049,.17,.03,.358,-.03,.54,-.062,.69,-.025,.88,.034,1.,.049)
def feathers(v,k,stroke,power,tilt,c,detail):
 # On the way back up the outer primaries turn edge-on and the wrist
 # closes toward the body. Even viewed head-on, the leading edge from
 # shoulder to wrist reads as one curve.
 fold=turn(stroke)*power
 w=1.-.147*fold
 xd=.066
 route=lerp(19, humerus(stroke),power)
 close=lerp(-12,primaries(stroke),power)
 ph=radians(route+k*tilt*.19)
 ps=radians(close+k*tilt*.28)
 a,b=.474*w,.502*(1-.081*fold)
 def vec(x,y,o,base):
  return base[0]+x*cos(o)+y*sin(o),base[1]-x*sin(o)+y*cos(o)
 joint=(xd,-.013)
 wrist=vec(a,0,ph,joint)
 tip=vec(b,0,ps,wrist)
 f=1.-.365*fold
 bend=.071*f
 cut=.059*(1.-.57*fold)
 near=.99-k*.076
 with v.at(0,0,k*near,0,1):
  body=[(-.016,.031),(*vec(.105,-.088,ph,joint),*vec(a-.111,-bend,ph,joint),*vec(-.045,-cut,ph,wrist)),
        (*vec(.145,-cut*1.31,ps,wrist),*vec(b-.125,-.036*f,ps,wrist),*tip)]
  if detail:
   body.extend([(*vec(b-.092,.018,ps,wrist),*vec(b-.164,.022,ps,wrist)),
     vec(b-.089,.034,ps,wrist),
     (*vec(b-.133,.044,ps,wrist),*vec(b-.206,.046,ps,wrist))])
  body.extend([(*vec(.14,.047*f,ps,wrist),*vec(.043,.04*f,ps,wrist),*vec(-.038,.052,ph,wrist)),
          (*vec(a-.201,.06,ph,joint),*vec(.155,.037,ph,joint),.035,.094),()])
  v.curve(body,c)
def soar(v,x,y,z,phase,power,c,bank=0,detail=False):
 if z<=.1:return
 f=phase%1.
 bob=heave(f)*power
 with v.at(x,y,z*.482):
  with v.at(0,bob,1,bank):
   v.curve([(-.166,-.006),(-.069,-.043,.089,-.069,.139,.024),
        (.109,.109,-.04,.151,-.109,.058),()],c)
   for k in (-1,1):feathers(v,k,f,power,bank,c,detail)
  # Keep the head steadier than the breast and counter bank.
  with v.at(.084,bob*.8-.014):
   v.oval(0,0,.169,.134,c)
   v.curve([(.047,-.037),(.11,-.025,.153,.0,.187,.018),
         (.115,.035,.108,.025,.042,.036),()],c)
def passage(v,t,x0,y0,z,c,vel=161.):
 # The front bird pauses to glide, followed by two smaller birds.
 for j,(dx,dy,w,rate,delta) in enumerate([(0.,0.,124.,2.21,.24),(-148,-67,75.,2.61,1.28),(-259,37,52.,2.44,-.4)]):
  t0=t+delta
  phase=t0*rate
  span=sin((t0*.915+.019)*pi)
  power=.045+.955*S(span,-.55,.36)
  if j==0:power*=1.-.98*S(t,1.51,1.931)*(1.-S(t,2.54,3.04))
  x=x0+dx*z+vel*t+15*sin(t0*1.36)
  y=y0+dy*z+16*sin(t0*1.96-.35)-6.55*t
  bank=-10*cos(t0*2.054)+2.8*sin(t0*4.825)
  soar(v,x,y,w*z,phase,power,c,bank,w*z>87)
