"""A lamp under the moving film. Keep the light fixed and let the perforations pass it."""
from paper import *
from brises import wash
import daystrip as roll
import sixframes as drum
from rp_tint import gradient,field

# The last two strokes of the ratchet used to take the whale past the lamp.
# Land on the same pitch as the other frames and leave the extra travel
# for the actual release, where there is no next dwell.
SPANS=((88.019,88.591),(88.821,89.392),(89.554,90.104),(90.251,90.78),(90.932,91.418))

def film(t,m=2):
 a=sum(drum.track(res(t,x,y),.229 if j<2 else .244) for j,(x,y) in enumerate(SPANS))
 size=lerp(457./360.,.763,S(t,87.537,88.157))-.059*S(t,88.667,89.623)-.116*S(t,90.09,91.204)
 roll=-3.98*S(t,87.782,88.738)+8.12*S(t,89.448,91.238)-4.14*S(t,91.27,92.13)
 y=540.+13.3*S(t,87.81,88.557)-22.1*S(t,89.34,90.784)
 return a,size,roll,y

def border(v,t):
 sky=S(t,91.086,92.03)
 return mix(R,C,S(t,87.716,88.173)) if t<90.9 else mix(C,L,sky)

def perf(v,t,a):
 h=S(t,91.175,91.584)
 if h>=1.:return
 z=1.-h
 k=S(t,87.795,88.053)
 ht=944.*(1.-S(t,91.235,91.588))
 v.sq(0.,0.,4552.,ht,mix(N,C,S(t,91.182,91.566)))
 # A reflected line, interrupted by the sprocket holes. The lamp is
 # bolted to the gate and never slides along with a particular frame.
 active=(1.-S(h,.189,.911))
 rim=active*k
 shade=mix(C,border(v,t),.36)
 for j in (-1,1):
  y=j*(423.-28.*h)
  v.sq(0.,y,4440.,103.*z,N,0.,active)
  if rim>.002:
   with v.at():
    v.clip(-2114.,y-50.*z,4228.,102.*z)
    gradient(v,(-1008.,y),(1008.,y),[op(J,0.),op(J,rim*.134),op(J,rim*.205),op(J,rim*.033),op(J,0.)],
      [.0,.34,.466,.714,1.])
    v.line(-2014.,y+j*43.*z,2014.,y+j*43.*z,L,3.45,.207*rim)
  for q in range(-2,10):
   x=762.*(q-a)
   if abs(x)>2070.:continue
   for r in range(10):
    xc=x-342.9+r*76.2
    heat=1.-S(abs(xc),268.,1063.)
    if rim>.001:v.sq(xc,y+1.1,42.,34.*z,0xff09122e,5.*z,rim*.899)
    v.sq(xc,y,40.,29.*z,mix(shade,X,.117*heat),4.*z,1.-S(h,.517,.924))

def light(v,t,i,a):
 x=(i-a)*762.
 d=abs(i-a)
 k=S(t,87.601,87.904)*(1.-S(t,91.035,91.274))
 if k<=.001:return
 still=S(d,.2,1.14)
 # Each neighbouring frame is recognizable, while the camera's aperture
 # favours the centre. Let the penumbra travel continuously across a join.
 with v.at():
  v.clip(-360.,-360.,720.,720.)
  gradient(v,(-1723.-x,0.),(1723.-x,0.),
    [op(N,dark*k) for dark in (.53,.262,.078,.0,.0,.078,.262,.53)],
    [.0,.216,.367,.392,.608,.633,.784,1.])
  v.sq(0.,0.,720.,720.,N,0.,still*.349*k)
  if abs(x)<959. and t>87.755:
   field(v,-209.-x,-318.,495.,277.,C,.09*k*S(t,87.755,88.014))
   field(v,-196.-x,322.,436.,100.,P,.09*k*S(t,87.755,88.014))
 r=1.-S(d,.13,.594)
 if r>0.:v.sq(0.,0.,737.,737.,C,4.,k*r*.94*S(t,87.942,88.135),4.8)

def shadow(v,t):
 g=S(t,87.967,88.249)*S(t,91.556,91.24)
 if g<=.001:return
 # The reflected light is tied to the reading gate and tapers out above
 # the two index arrows. The shallow shadow stays on the far side.
 with v.at():
  v.clip(-1960.,470.,4014.,78.)
  gradient(v,(0.,472.),(0.,542.),
     [op(N,k*g) for k in (.181,.14,.083,.032,.0)],[.0,.12,.29,.697,1.])
 with v.at():
  v.clip(-1960.,-537.,4014.,76.)
  gradient(v,(0.,-472.),(0.,-536.),
     [op(P,k*g) for k in (.198,.089,.014,.0)],[.0,.36,.745,1.])

def strip(v,t):
 a,s,rot,y=film(t)
 w=S(t,87.712,88.114)
 corner=360.*(1.-S(t,87.616,88.084))
 with v.at(960.,y,s,rot):
  shadow(v,t)
  if w<1.:
   m=S(t,87.646,87.984)
   half=360.+1297.*w
   hh=360.+112.*m
   lip=19.*(1.-m)/s
   v.sq(.0,.0,2.*(half+lip),2.*(hh+lip),C,corner+lip)
   v.clip(-half,-hh,2.*half,2.*hh,corner)
  perf(v,t,a)
  if t<roll.READY:
   for i in range(-2,9):
    x=762.*(i-a)
    if abs(x)*s>1460.:continue
    with v.at(x,.0):
     roll.image(v,t,i,corner if i==0 else 0.)
     light(v,t,i,a)
     if t<91.229:
      strength=1.-S(t,90.958,91.229)
      v.poly([(-342.,376.),(-327.,383.),(-342.,391.)],R,0.,strength)
      v.line(-308.,383.,312.,383.,C,1.76,.49*strength)
  roll.guide(v,t,a)
 if t<87.751:
  from seaphoto import lockup,SNAP
  with wash(v,1.-S(t,87.537,87.746)):lockup(v,SNAP)

def install():
 roll.filmgate=strip
 roll.film=drum.film=film
