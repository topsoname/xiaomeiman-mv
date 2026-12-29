"""Model the wider second brush of the flower against an index finger
on a moving support. Compute contact using the pad and a projected petal,
keeping a rolling contact and the same time of the answering spark."""
from functools import lru_cache
from paper import *
import gentian30 as g
import indicate,rideleg,noon19_rise
import windflower as w,fingerlight as ray
import touchspring30 as enamel
import voyage
import sylph30 as gesture
raw=w.tether
face=voyage.blossom
press=ray.blossom
I=np.array((43.64,85.31))
RAD=np.array((4.38,6.17))
def vec(z):return np.asarray((z.real,z.imag))
def proj(a):
 c,s=cos(radians(a)),sin(radians(a))
 return np.array(((c,-s),(s,c)))
def field(t):
 q=w.sailing(None,t)
 x,y,r,s=w.place(q,t)
 target=np.asarray(w.point(q,t))
 slope,p=noon19_rise.placement(t+g.origin)[1:]
 rot=proj(r+slope+p.c)*s
 return target,rot
def pad(t):
 tip,rot=field(t)
 center=tip+rot@(I-vec(indicate.I))
 d=rot*RAD[None,:]
 return center,d@d.T
@lru_cache(None)
def brush(k):
 # Central Bezier of the rest finger in local paper coordinates.
 p=gesture.ind.Pose(0.,0.,0.)
 h=gesture.hand(1.407,p,gesture.profiles[k])
 _,b=h.edges[0]
 return np.vstack((b[0],np.reshape(b[1],(3,2))))-vec(indicate.I)
def cap(t):
 target,rot=field(t)
 return brush(gesture.pick)@rot.T+target,np.linalg.norm(rot[:,0])*1.995
def padtip(t,n):
 if getattr(gesture,'pick',0)>=43:
  c,w=cap(t)
  z,u=enamel.contact(c,n)
  return z-n*w
 c,q=pad(t)
 h=q@n
 return c-h/np.sqrt(h@n)
def roll(t,h):
 # Slightly forward on the red contact surface, roll from the pad
 # towards the top of the finger as the wrist rises.
 u=(t-g.touch)/(g.lift-g.touch)
 angle=126.+h+lerp(-35.884,16.91,u)
 return proj(angle)[:,0]
def sink(t):return 1.-ray.compress(t)
def analytic(t,h):return g.matrices(t,h,sink(t),look)
@lru_cache(768)
def cells(t,h):
 return provider(t,h)
def gapdepth(t):
 return 3.78-.273*event(t,g.touch,g.lift-g.touch)
def correction(t):
 x,y,r,h=raw(t)
 m=cells(t,h)
 n=roll(t,h)
 aim=padtip(t,n)
 return aim+n*gapdepth(t)-enamel.RIM*r*g.support(m,n,g.idx)-[x,y]
@lru_cache(None)
def join(t):
 z=correction(t)
 def contact(u):return np.array(raw(u)[:2])+correction(u)
 # Preserve the derivative on the pressure side of the landing.
 d=.000031 if t==g.touch else -.000031
 v=(contact(t+d)-contact(t))/d
 a=np.array(raw(t)[:2]);b=np.array(raw(t-d)[:2])
 return z,v-(a-b)/d
def relax(t,k,size):
 u=abs(t-k)/size
 if u>=1.:return np.zeros(2)
 a,b=join(k)
 return (1.-u)**2*((1.+2.*u)*a+(t-k)*b)
@lru_cache(768)
def follow(t):
 x,y,r,h=raw(t)
 if not look.fit or t<g.touch-.39 or t>g.lift+.38:return x,y,r,h
 if t<g.touch:d=relax(t,g.touch,.248)
 elif t>g.lift:d=relax(t,g.lift,.236)
 else:d=correction(t)
 return x+d[0]*look.fit,y+d[1]*look.fit,r,h
def paint(v,t,x,y,r,h):
 # The same six conics as the close-up, with less fill at distance.
 m=cells(t,h)
 c,a,Q=g.lenses(m)
 k=look.gleam*g.air(t)*look.reflect
 L=lamp(t,x,y)
 with v.at(x,y,r):
  enamel.edge(v,c*enamel.RIM,a*enamel.RIM,C)
  enamel.edge(v,c,a,RR)
  if k>.001:
   for i in range(5):enamel.enamel(v,k,c[i],a[i],m[i],L,t)
   v.path(enamel.covpath(c[5]+np.asarray([-.021,-.014]),a[5]*1.127),0xffd22a29,a=.749*k)
  v.path(enamel.covpath(c[5],a[5]),C)
  if k>.001:v.dot(*(c[5]+np.asarray([.066,.077])),.066,WH,k*.939)
RR=R
def petal(v,x,y,r,h,tip=None):
 t=v.t-g.origin
 if not g.start<t<g.finish:return face(v,x,y,r,h,tip)
 if abs(follow(t)[0]-x)>1.:return face(v,x,y,r,h,tip)
 if tip is not None:ray.accents(v,x,y,r,h,complex(*tip))
 else:
  for j in range(3):
   X,Y=pt(x,y,r*1.48,h+120*j)
   v.star(X,Y,r*(.14+.09*cos(radians(h)+j)),P,1.,9.,1.2)
 paint(v,t,x,y,r,h)
def hold(v,x,y,r,h,t):
 if not g.start<t<g.finish:return press(v,x,y,r,h,t)
 paint(v,t,x,y,r,h)
def test(k,bake=None,light=None):
 global provider,look,lamp
 provider=bake or analytic;look=g.variants[k]
 lamp=light or g.light
 cells.cache_clear();join.cache_clear();follow.cache_clear()
 w.tether=follow if k else raw
 voyage.blossom=petal if k else face
 ray.blossom=hold if k else press
def install():test(1)
