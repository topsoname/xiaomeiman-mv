"""Carry the far eye to the edge of the black kitten's cheek on the sill.
Install after roselight26. Reuse its eyelid, colour and lighting exactly.
The head, near eye, scarf, legs and camera continue on their own tracks.
"""
from functools import wraps
from math import sin,pi
from paper import N,C,R,P,S,event,lerp
import roselight26 as rose
from roselight26 import eyelids,pool,pulse

def _turn(v,s,a,g,eyeopen):
 t=v.t
 # Tip the ear - identical bone and lighting to the morning walk.
 e=8.*event((v.t+.21)%2.51,1.19,.233)+g
 m=1.-s
 v.curve([(-47,-3),(-56,-31,-54,-63+e,-50,-68+e),(-44,-70+e,-13,-48,-6,-37),
    (11,-36,31+8.*m,-61-3.*m,39+9.*m,-63-4.*m),
    (46+9.*m,-61-3.*m,47+9.*m,-30,47+3.*m,-14),
    (56,-5,55,1,61-9.*m,9),(60-8.*m,21,49-2.*m,24,42,30),
    (25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],N)
 v.oval(0,-2,109,86,N)
 # The far eyelid narrows and advances toward the cheek. At the
 # smallest clearance its ink is still two design pixels inside it.
 k=1.-S(s,.18,.797)
 old_axis=23.+22.9*sin(min(1.,s/.621)*pi*.5)
 xf=lerp(old_axis,50.94,S(s,.248,.739))
 # Carry the short muzzle slightly ahead of the eyes, then settle
 # back onto the walking model before the first full stride.
 h=58.*s+3.24*S(s,.334,.686)*(1.-S(s,.713,.949))
 right=S(t,20.341,21.622)
 with v.at():
  v.curve([(-46.,-57.+e),(-40.,-56.+e,-25.,-43.,-22.,-40.),(-30.,-37.,-39.,-31.,-43.,-26.),
      (-46.,-34.,-46.,-46.+e,-46.,-57.+e),()],0xff90a7c7,0.,.356+.215*right)
  v.curve([(18.,-39.),(24.,-45.,36.+9.*m,-56.-4.*m,37.+9.*m,-55.-4.*m),
     (40.+9.*m,-51.,41.+5.*m,-39.,40.+4.*m,-31.),(32.+m*4,-35.,24.,-39.,18.,-39.),()],0xffcec1a9,0.,.478-.207*right)
 # The far pupil follows the same tangent as its eyelid, then both
 # vanish into the turn. The near pupil always clears the lower lid.
 x0=lerp(-23.,27.5,s)
 for far in (0,1):
  extra=k if far else 1.
  if extra<.05:continue
  x=xf if far else x0
  y=-4.86*m-.72
  z=1.+.371*m
  visibility=S(extra,.085,.32)
  shut=S(eyeopen,.135,.971)
  lid=S(shut,.052,.222)*visibility
  with v.at(x,y,z*extra,.0,z*(.74+.26*extra)):
   aperture=eyelids(shut)
   v.path(aperture,C,0.,visibility)
   if lid>.001:
    v.clipshape(aperture)
    with v.at(.73+1.18*a+.81*s,-.91-.66*m,1.,.0,.521+.479*shut):
     v.oval(.0,.0,9.6-.71*m,10.3+.67*s,N,lid)
     v.dot(-1.36,-2.31,1.68,C,lid)
     v.dot(1.71,2.66,1.14,0xffa2dafa,lid)
     q=pulse(t,18.695,18.979,19.268)+pulse(t,21.051,21.291,21.639)
     if q>.01:
      pool(v,-1.71,-1.72,8.1,8.4,P,.226*q)
      v.star(-1.42,-2.11,4.28*q,0xffffeaad,q,-8.)
  # These are cheek strokes, outside the pupil transform.
  side=1. if far else -1.
  warmth=(.91 if far else .39+.52*k)*extra*visibility
  for j in range(2):
   dx=side*(2.11+j*4.61)*extra
   v.line(x+dx+1.,10.4-.7*m,x+dx-.4,14.51-.86*m,0xffff9669,1.69,warmth)
 v.oval(h,6.,11.1+.71*m,8.92,R)
 v.dot(h-.41,4.3,1.41,C,.617)
 # The smile rides the muzzle through the last readable 3/4 pose.
 k=1.-S(s,.261,.788)
 if k>.07:
  with v.at(h,11.5,k,.0,1.):
   v.curve([(-8.,3.),(-5.,6.,-1.,4.,.0,.0),(3.,5.,5.,5.,8.,3.)],C,2.39,S(k,.07,.65))
  for j in range(2):
   v.line(-37.,9.+6.*j,-72.+4.*j,3.+18.*j,N,2.81,k)
 v.curve([(37.,15.5-6.*m),(48.,11.5-5.*m,58.,11.8-8.*m,68.+7.*m,13.-9.*m)],N,2.36)
 v.curve([(37.,18.4-3.*m),(44.,17.-m,56.,17.75-2.*m,66.+4.*m,23.-2.*m)],N,2.31)

def install():
 old=rose.peep
 if getattr(old,'_close8_peep',False):
  return
 @wraps(old)
 def peep(v,s,a,g,eyeopen):
  # Both ends include a flat margin so the shutter sees the same
  # drawing on either side of the hand-off. Leave all other cats alone.
  if 19.54<v.t<19.935 and .176<s<.955:
   return _turn(v,s,a,g,eyeopen)
  return old(v,s,a,g,eyeopen)
 peep._close8_peep=True
 rose.peep=peep
