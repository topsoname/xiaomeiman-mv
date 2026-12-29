"""The red of a hair ornament seen in a falling bead returns to its owner.
The jet throws it, the camera cranes over it, then its five petals open.
"""
from paper import *
from indicate import xy,turn
import wellwater as ww
from tearglass import G,LAND
from cmath import phase
CATCH=202.72
SPRING=202.16100480227863
BASE=202.213
GUST=155.
def pose(t):
 from nestpose import track
 d,k=track(t)
 return d,complex(k,0.)
def pin(t):
 import softportrait as face
 from nestpose import pose as stance
 return face.locate(stance(t),face.PIN)
@lru_cache(40)
def registration(t):
 import softportrait as face
 from nestpose import pose as stance
 q=stance(t)
 def point(x):return face.locate(q,face.PIN+x)
 a=point(42.)-point(-42.)
 b=point(42.j)-point(-42.j)
 return (a-1.j*b)/168.
def apex(t):
 d,q=pose(t)
 return d+q*pin(t)
def ball(t,target):
 cam,c=ww.sky(t)
 if t<=SPRING:
  h=ww.CORE(t-LAND)+9.*S(t,202.078,202.152)
  return c+cam.point(0.,0.,h),ww.F/(ww.F-h*sin(radians(cam.pitch)))
 if t>=CATCH:return target,1.
 dt=CATCH-SPRING
 u=(t-SPRING)/dt
 h0=ww.CORE(SPRING-LAND)+9.
 h=(1.-u)*(h0+.5*G*dt*dt*u)
 z=apex(CATCH)-ww.MX
 # A gust pushes the much lighter, open petals past the temple.
 p=z*sc(u)-GUST*event(u,0.,1.)
 gain=ww.F/(ww.F-p.imag*cos(radians(cam.pitch))-h*sin(radians(cam.pitch)))
 return c+cam.point(p.real,p.imag,h),gain
# Radial sections of the individually inked lobes in the resting pose,
# every four degrees starting at twelve o'clock.
EDGE=(96,96.16,96.06,94.5,92.41,88.06,83.59,76.97,69.31,57.81,54.38,50.72,46.88,42.5,48.09,52.88,57.75,61.16,69.81,76.28,81.88,85.94,88.75,90.66,91.69,91.91,91.34,90.16,88.25,85.69,82.38,77.88,71.91,64.13,61.44,58.47,55.81,52.84,49.38,54.41,58.97,62.53,65.88,72.97,80.47,86.25,89.97,93.16,95.06,96.94,97.44,97.09,95.97,93.63,90.75,86.34,80.5,72.38,66.75,64.22,61.19,56.72,51.5,57.78,62.09,65.44,68.84,74.66,83.75,90.5,95.5,99.53,101.91,103.5,103.56,102.09,99.28,95.5,90.03,83.16,72.38,68.53,63.94,57.47,49.38,52.34,55.94,58.84,61.41,68.75,74.5,79.91,83.38,86,88,89.16,89.28,89.38,88.53,87.28,84.56,82,78.25,74.25,68.66,62.19,57.81,55.63,53.19,49.84,46.13,46.56,48.13,51.88,55.44,60.41,68.16,75.25,80.84,85.25,89.56,92.63,94.41)
@lru_cache(1)
def radial():
 a=np.array((0,4,8,12,16,20,24,28,32,36,37,38,39,40,41,42,43,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,109,110,111,112,113,114,115,116,117,120,124,128,132,136,140,144,148,152,156,160,164,168,172,176,178,179,180,181,182,183,184,185,186,188,192,196,200,204,208,212,216,220,224,228,232,236,240,241,242,243,244,245,246,247,248,252,256,260,264,268,272,276,280,284,288,292,296,300,304,308,312,316,318,319,320,321,322,323,324,325,326,328,332,336,340,344,348,352,356),dtype=float)
 b=np.array(EDGE)
 return np.radians(a-90.),b
def petal(t,spin):
 a,b=radial()
 u=S(t,SPRING,CATCH)
 puff=event(t,202.183,.492)
 # The rim folds away from the pearl and flutters. In a front view
 # all five lobes flatten back onto the hair.
 r=lerp(49.+26.*((1+np.cos(a*5.+.20))*.5)**.43,b,u)
 roll=spin+radians(-151.*(1.-u))
 p=np.exp(1j*(a+roll))*r
 angle=radians(37.*puff-14.*event(t,202.415,.294))
 z=(r/76.)**2*(22.+12.*np.cos(3.*a-16.*(t-SPRING)))*puff
 h=p.imag*sin(angle)+z*cos(angle)
 world=(p.real+1j*(p.imag*cos(angle)-z*sin(angle)))*704./(704.-h)
 return world,angle
def cover(v):
 # Two swept locks, tapering at their highlight, fill the empty temple.
 a,b=radial()
 v.poly([xy(z)for z in np.exp(1j*a)*(b+5.87)],0xff162648,0.,1.,True)
 # The top lock arcs gently toward the ear, beneath the flower.
 v.curve([(-91.,-2.),(-67.,-44.,-32.,-63.,11.,-71.),
         (-28.,-58.,-69.,-28.,-91.,-2.)],0xff1b2a49)
 v.curve([(58.,-25.),(29.,-7.,-3.,31.,-8.,59.),
         (-8.,29.,19.,-7.,58.,-25.)],0xff283755)
def bloom(v,t):
 if t<=202.087 or t>=202.89:return
 g=S(t,202.087,202.19)
 u=S(t,SPRING,CATCH)
 d,q=pose(t)
 p,s=ball(t,apex(max(t,CATCH)))
 if t>SPRING:q*=lerp(1.,registration(t),u)
 k=(.26*g+(abs(q)-.26)*u)*s
 if k<.002:return
 a,b=petal(t,phase(q))
 with v.at(*xy(p),k):
  v.poly([xy(z) for z in a],mix(R,0xfffb5a3e,u),0.,1.,True)
  v.oval(0.,0.,48.8,48.8*cos(b),mix(C,0xfffcf1e2,u))
def portrait(v,t):
 d,q=pose(t)
 g=S(t,202.317,202.625)
 a=S(t,202.36,202.596)
 if a<=0:return
 if g<1. or a<1.:
  p=sk.Paint(Color=C,AntiAlias=True)
  if g<1.:p.setColorFilter(plates(mix(J,0xff162649,g),mix(L,0xffFF573D,g),mix(0xffedf4fc,0xffFFF5E5,g)))
  p.setAlphaf(float(a))
  v.c.saveLayer(None,p)
 with v.at():
  if t<202.695:
   cam,c=ww.sky(t)
   limit=ww.expand(t-LAND)+87.*S(t,202.48,202.67)
   v.clipshape(polygon([xy(z+c)for z in cam.jet(0.,0.,limit)]))
  from stillpoint import actor
  with v.at(*xy(d),abs(q),degrees(phase(q))):actor(v,t)
  if t<=CATCH:
   face=q*registration(t)
   with v.at(*xy(d+q*pin(t)),abs(face),degrees(phase(face))):cover(v)
 if g<1. or a<1.:v.end()

def receive(v,t):
 if t<202.9:ww.draw(v,t)
 else:
  from stillpoint import field
  field(v,t)
 if t<202.087:return
 portrait(v,t)
 if CATCH<t<202.89:
  d,q=pose(t)
  v.c.saveLayerAlpha(None,round(255.*(1.-S(t,CATCH,202.89))))
  face=q*registration(t)
  with v.at(*xy(d+q*pin(t)),abs(face),degrees(phase(face))):cover(v)
  bloom(v,t)
  v.end()
 else:bloom(v,t)
 if t>=202.148:
  from i_close import ending
  ending(v,t-BASE)
