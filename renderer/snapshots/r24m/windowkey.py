"""The last star in the glass fits the skylight.
Track it in world space until it has completely cleared the lip."""
from night import *
from sunlace import fade
import rooflight as roof
import starwell as glass
import jarcamera as dolly
from indicate import keys,turn,xy
PUSH=132.56
BRIGHT=133.839
FREE=132.719
STREAM=133.28
def flight(t,mode=1):
 z=roof.Lens(t).aim()
 if t>=BRIGHT:return z
 if mode==1:
  x=keys(t,((PUSH,728.06,-442.),(132.746,683.,0.),(133.066,856.,700.),(133.54,1195.,545.),(BRIGHT,z.real,.0)))
  y=keys(t,((PUSH,381.38,-359.),(132.746,270.,-718.),(133.066,119.,0.),(133.54,226.,447.),(BRIGHT,z.imag,.0)))
 else:
  x=keys(t,((PUSH,728.06,-442.),(132.714,695.,0.),(133.122,962.,946.),(133.47,1215.,402.),(BRIGHT,z.real,.0)))
  y=keys(t,((PUSH,381.38,-359.),(132.725,277.,-702.),(132.99,196.,0.),(133.52,327.,345.),(BRIGHT,z.imag,.0)))
 return complex(x,y)
def handover(q,x,y):
 return xy((flight(q.t)-complex(q.x,q.y))/q.z)
def paint(v,t):
 alpha=1.-S(t,133.881,134.174)
 if alpha<=.0001 or t<FREE:return
 z=flight(t)
 tt=t-PUSH
 f=S(t,132.719,133.022)
 a=1.-S(t,133.645,133.958)
 # One short thread and the small white afterimage that left the bottle.
 if f*a>.0001:
  path=[xy(flight(t-delay))for delay in np.linspace(.216,.0,34)]
  v.poly(path,P,2.96,a*f*.87)
  v.poly(path[18:],C,2.15,a*f)
  for i,lag in enumerate((.105,.165,.239)):
   b=flight(t-lag)
   off=flight(t-lag+.007)-b
   w=off/max(.05,abs(off))
   c=b+(.0+1.j)*w*(14.+13.*sin(5.*tt+i*1.32))*(-1 if i!=1 else 1)
   v.dot(*xy(c),(3.1,3.54,2.87)[i],C if i!=1 else P,f*a)
 # Inherit the scale of the little star before it reaches the keyhole.
 size=1.052*(21.4+9.3*event(tt,-.128,.31))
 pulse=S(t,132.791,133.164)
 reach=S(t,133.615,133.913)
 b=lerp(size,36.7,pulse)
 rot=(92.*(t-131.074)-200.)
 spin=lerp(rot,roof.Lens(t).bank,S(t,132.966,133.826))
 g=lerp(b,roof.Lens(t).size*72.,reach)
 v.star(*xy(z),g,P,alpha,spin,1.16)
 v.star(*xy(z),g*lerp(.17,.51,pulse),C,alpha,spin,1.16)
 v.dot(*xy(z),b*.187,C,alpha)
def text(v):
 u=v.t-roof.ZERO
 v.sing('skylight',295,283,120,C,'m700',1.13,0,2,how='rise')
 v.sing('skylight',399,460,117,C,'m700',1.13,2,5,how='track')
 v.sing('skylight',455,703,199,P,'m900',1.107,5,how='bloom',amplitude=.67)
 v.star(180,794,36*fly(u,1.48,.55),C,1,25*u)
def swap(v):
 t=v.t
 l=S(t,132.789,133.633)
 v.all(D)
 # Keep the same night sky through the turn. Avoid the future text.
 stars(v,t-glass.AT,68,5,bright=(1.-.41*l)*(1.-l),avoid=((59,232,549,868),(1390,140,1875,860)))
 if l>.0:stars(v,t-glass.AT,68,5,bright=(1.-.41*l)*l,avoid=((64,153,711,893),(1390,140,1875,860)))
 a=1.-S(t,132.712,133.151)
 if a>.001:
  with fade(v,a):glass.beaker(v,dolly.camera(t,3))
 left=1.-S(t,132.51,132.826)
 b=1.-S(t,132.796,133.087)
 if b>.001:dolly.letters(v,left,b)
 c=S(t,132.985,133.43)
 if c>.001:
  from portlight import room
  with fade(v,c):room(v,t,2)
 paint(v,t)
 text(v)
