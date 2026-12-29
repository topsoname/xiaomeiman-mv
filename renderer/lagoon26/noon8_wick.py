"""One last glint of rain travels with the cloud into the girl's fingers.
It is lit on the same contour in the two camera setups, before the
existing blue and yellow curl of spun sugar. Load after wx_scene.
"""
from paper import S,lerp,mix,polygon,U,J,L,C,P,N
from acting_curves import Curve
from relay import pool,tint
from nightquay import wall
import wx_storm as storm
import wx_candy as candy
import weather
import gesture

START=35.477
END=36.83
# The air pushes first. The wet rim hangs back, then catches up as
# the hand comes to rest; it collects where the first blue curl rises.
SLIDE=Curve(35.477,-113.,35.625,-76.,35.907,-173.,36.037,-164.,
            36.218,-126.,36.362,-132.,36.501,-161.,36.687,-197.81,
            36.835,-197.81)

def lip(edge,x):
 # Sample the live contact surface, including the pressure dents.
 a,b=55.,148.
 for _ in range(12):
  h=(a+b)*.5
  if edge.contains(x,h):a=h
  else:b=h
 return .5*(a+b)

WX=-197.81
WY=52.9854
HEIGHT=Curve(35.477,.0,35.691,8.52,35.863,13.04,36.134,9.57,36.33,12.61,
             36.399,8.72,36.519,13.23,36.652,15.32,36.749,20.7,36.824,35.)
def take(low,high,diameter):
 # Two rising fronts join at equal velocity.
 overlap=max(.0,diameter-abs(low-high))
 return min(low,high)-overlap**2/(4.*diameter)

def gold(v,t,edge,clock):
 # The colour of the sun leaks back from under the fingertip. Transfer
 # the pressure along the actual edge into the first gold thread.
 gather=S(t,36.626,36.751)
 if gather<1.:
  u=S(t,36.316,36.72)
  points=candy.cotton.outline(clock)
  # The first point of outline() is the left side. Count backwards
  # along its two lower lobes to the point where the water arrives.
  phase=12.-139.*u
  i=int(phase//1)
  x,y=lerp(points[i],points[i+1],phase-i)
  strength=S(t,36.302,36.429)*(1.-gather)
  h=S(t,36.414,36.638)
  c=7.83+2.4*h
  with v.at():
   v.clipshape(edge)
   pool(v,x,y,74.+36.*h,76.,storm.HONEY,.331*strength)
   with v.at(c,-c):
    v.clipshape(edge,True)
    pool(v,x-c,y+c,78.+24.*h,69.,P,.984*strength)
 if gather>.0:
  front=238.-541.*S(clock,.65,1.20)
  crest=take(lip(edge,WX)+WY-6.15-4.85*gather,front,16.)
  q=S(clock,.73,1.27)
  with v.at():
   v.clipshape(edge)
   with v.at(.0,.0,1.,-19.*q):
    v.path(candy.band(crest),P,.0,gather)
    # The rising top edge of the original cream can already be visible
    # during the last exposure. Keep its outline and colour unaltered.
    if clock>.782:
     cover=candy.band(front+11.)
     v.path(cover,C)
     v.clipshape(cover)
     a=S(clock,.791,1.176)
     with v.at(.0,.0,candy.cotton.RATIO):candy.tuft(v,a)
     with v.at(.0,.0,1.,19.*q):candy.trim(v,edge,a)

def water(v,t,edge,clock):
 # The turning point of candy.band's first cubic, in the cloud frame.
 # Continue that exact waterline into the original wave as it lifts.
 x=SLIDE(t)
 d=S(t,36.312,36.719)
 mark=HEIGHT(t)
 original=190.-541.*S(clock,.65,1.20)
 rise=take(lip(edge,x)+WY-mark,original,18.)
 a=-19.*S(clock,.73,1.27)
 scale=.694+.306*d
 strength=S(t,START,35.693)
 k=1.-S(t,36.478,36.642)
 with v.at():
  v.clipshape(edge)
  with v.at(.0,.0,1.,a):
   with v.at(x-WX*scale,.0,scale,.0,1.):
    pool(v,WX,rise-WY+3.,92.+60.*d,31.+19.*d,J,.176*k*strength)
    band=candy.band(rise)
    v.path(band,mix(0xff305cad,U,d),.0,strength)
    if d>.0:
     with v.at():
      v.clipshape(candy.band(rise+1.))
      wall(v,-480.,rise-63.,480.,rise+163.,
         [tint(J,.15*d),tint(0xff97c7ff,.547*d),tint(L,.0)],[.0,.448,1.])
    if k>.001:
     v.clipshape(band)
     with v.at(.0,3.34):
      v.clipshape(band,True)
      pool(v,WX-14.+9.*d,rise-WY,48.,29.,mix(L,C,d),.869*k*strength)

def passage(source):
 # The cloud's centre used to slow down at the photo cut, then speed
 # up again 4 frames later. Match both camera positions and both end
 # velocities and accelerations across one arc. The grip, lean and
 # touch times are unchanged. A last small sway dies out in the palm.
 import numpy as np
 first,last=2152.,2171.
 duration=last-first
 def limits(n):
  t=n/60.
  h=.036/60.
  p=np.asarray(source(t)[:2])
  r,l=source(t+h)[:2],source(t-h)[:2]
  div=duration/(60.*h)
  return p,.5*(r-l)*div,.5*(r+l-2.*p)*div**2
 a,b,c=limits(first)
 end,v,h=limits(last)
 y=end-(a+b+c)
 s=v-(b+2.*c)
 k=2.*(h-c)
 d=10.*y-4.*s+.5*k
 e=-15.*y+7.*s-k
 f=6.*y-3.*s+.5*k
 def arc(t):
  p=source(t)
  n=t*60.
  if not first<n<last:return p
  u=(n-first)/duration
  q=p.copy()
  dx,dy=a+u*(b+u*(c+u*(d+u*(e+u*f))))
  settle=max(.0,1.-((n-2166.)/5.)**2)**3
  q[0],q[1]=dx+12.*settle,dy-2.*settle
  return q
 return arc

def install():
 if getattr(storm,'_noon8',False):return
 storm._noon8=True
 weather.path=passage(weather.path)
 original=weather.silhouette
 def profile(t):
  if not 35.73<t<35.92:return original(t)
  times=weather.grip_pose(t-35.92)[0]
  q=polygon(lerp(weather.contour_cloud,weather.outline(times),S(t,35.73,35.92)))
  q.close()
  return q
 weather.silhouette=profile
 undercoat=storm.dye
 def colored(v,edge,t,a=1.):
  undercoat(v,edge,t,a)
  if START<t<35.92:water(v,t,edge,.0)
 storm.dye=colored

 original_body=candy.cotton.body
 def body(v,t,m=.0):
  if m>.0 or not 35.92<=v.t<END:return original_body(v,t,m)
  edge=polygon(candy.cotton.outline(t))
  edge.close()
  v.path(edge,N)
  candy.dye(v,edge,v.t)
  water(v,v.t,edge,t)
  if v.t>36.302:gold(v,v.t,edge,t)
  v.path(edge,N,5.5,.42*S(v.t,35.72,36.041)+.58*S(t,.73,1.27))
 candy.cotton.body=body

 # Wait until the thumb clears the upper corner before the four
 # viewfinder marks settle together, just as the fingers close.
 frame=gesture.corners
 def finder(v,x,y,w,h,col=N,z=58,th=4,a=1,lp=1):
  if 35.92<=v.t<36.431:
   q=S(v.t,36.212,36.431)
   if q<=.001:return
   a*=q
   lp*=.673+.327*q
   w+=38.*(1.-q)
   h+=26.*(1.-q)
  return frame(v,x,y,w,h,col,z,th,a,lp)
 gesture.corners=finder
