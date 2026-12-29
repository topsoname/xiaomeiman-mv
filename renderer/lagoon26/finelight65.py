"""Two fragments of reflected light on each of the three drops in the day jar.
The water plane, launch times, refraction and flower wakes stay unchanged.
Uses the two-shoulder light study from the 8.49 degree Blender camera.
"""
from functools import wraps
import spraylight65 as lum
from paper import S,event,polygon,sk
import numpy as np
import ripple
from math import pi
MAIN=0xfffffefa
REST=0xff487cca
STEP=120
A=np.linspace(0.,2.*pi,STEP+1)
SN=np.sin(A)
CS=np.cos(A)
def light(age):
 i=int(np.clip(np.searchsorted(lum.age,age,'right'),1,len(lum.age)-1))
 t=np.clip((age-lum.age[i-1])/(lum.age[i]-lum.age[i-1]),0.,1.)
 angle=lum.response[i-1]*(1.-t)+lum.response[i]*t
 return np.array([np.interp(A,A[::2],np.r_[piece,piece[0]])for piece in angle])
def band(v,x,y,depth,col,alpha,r=0.):
 if alpha<.003:return
 # Work in projected space. A nearly-edge-on ring turns its end into a
 # point, so do not widen the stroke beyond the true local curvature.
 xx=(np.roll(x[:-1],-1)-np.roll(x[:-1],1))
 yy=(np.roll(y[:-1],-1)-np.roll(y[:-1],1))
 k=np.sqrt(xx*xx+yy*yy)
 a=yy/np.maximum(k,.0001);b=-xx/np.maximum(k,.0001)
 a=np.r_[a,a[0]];b=np.r_[b,b[0]]
 w=depth*.5
 trace=np.c_[x+a*w,y+b*w]
 close=np.c_[x-a*w,y-b*w]
 if r:trace[:,1]+=r;close[:,1]+=r
 brush=sk.Paint(Color=col,AntiAlias=True)
 brush.setAlphaf(min(1.,max(0.,alpha)))
 v.c.drawPath(polygon(np.vstack([trace,close[::-1]])),brush)
def field(p,i,age,x0,r,amp,tilt):
 # The existing disturbance is one cross-section of a propagating crest.
 # Retain all the preceding wakes. Replace this one by its own radial
 # value in the interior, with the old sketch's exact phase at the edge.
 x=x0+r*CS;z=r*SN
 pos=(x-p.m.h*p.S)/p.C
 dx=np.abs(pos-x0)-r
 rise=np.cos(dx*.072)*np.exp(-(dx/48.)**2)
 surface=p.elev(x)
 distance=np.sqrt(x*x+z*z)
 target=amp*p.amount*(1.-rise)*np.maximum(0.,1.-(pos/226.)**2)
 height=surface-tilt*target*(1.-np.clip((distance-153.)/67.,0.,1.))
 return x,height+p.m.sb*z
def ramp(x,l,h):
 u=np.clip((x-l)/(h-l),0.,1.)
 return u*u*(3.-2.*u)
def clear_light(p,x,y,i):
 import bay7_scene as day
 import seaglass
 # Leave the existing left window reflection whole, with a small gap
 # for the new light to die rather than crossing it with a second mark.
 f=.36+.09*np.sin(5.4*p.now)
 x0=-150.+27.*np.cos(6.51*p.now)
 w=.726+.111*np.sin(p.t*5.1)+.28*day.echo(p.t)
 back,front=max(p.section(),key=lambda pts:len(pts[0]))
 paths=back*(1.-f)+front*f
 y0=np.interp(x,paths[:,0],paths[:,1])
 r=np.sqrt((y-y0)**2+np.maximum(0.,np.abs(x-x0)-31.*w)**2)
 out=ramp(r,3.1,18.4)
 # The flying beads and independent tiny ripples already have their own
 # contour. Shape this reflection around the falling bead while visible.
 for jet in seaglass.trails(i):
  q=(p.t-jet.t)/jet.dt
  if q<.115 or q>=1.13:continue
  x1,y1=jet.xy(min(q,1.))
  dy=y-y1
  radial=np.sqrt((x-x1)**2+(dy*1.08)**2)
  fall=jet.radius
  opacity=S(q,.115,.274)*(1.-S(q,.878,1.13))
  out*=1.-opacity*(1.-ramp(radial,fall+2.,fall+13.3))
 return out
def glints(v,p,tune):
 i,age,x0,r,amp=tune
 if age<=-.007 or age>=.322:return
 bloom=event(age,-.007,.329)**.51
 u=S(age,-.007,.052)*(1.-S(age,.141,.322))
 if u<.001:return
 x,y=field(p,*tune,.913)
 q=light(age)
 rim=q[2]+.56*q[0]+.38*q[1]+.04*q[3]
 # Keep a well-defined leading and trailing reflection even as the crest
 # flattens. They taper in screen space and stay within the moving water.
 rgt=np.maximum(np.cos(A-.925),0.)**3.3
 left=np.maximum(np.cos(A-3.97),0.)**4.5
 two=np.minimum(1.,rgt+.77*left)
 key=np.clip((rim-.076)/.64,0.,1.)
 mask=np.minimum(1.,.52*two+.73*key)
 taper=.24+.76*np.abs(SN)**.51
 # The first drop is followed by an ivory flower just nine frames later.
 # Give it a shorter trace. Allow the other two to ripple a little longer.
 early=(.251,.296,.317)[(i-1)//2]
 rest=1.-S(age,.122 if i==1 else .169,early)
 if rest<=0.:return
 edge=np.clip(1.83*np.abs(SN)-.07,0.,1.)
 clear=1.-.318*S(age,.16,.265)
 key=np.minimum(1.,1.28*mask*taper)
 k=np.clip((key-.026)*1.08,0.,1.)*edge
 strength=rest**.59*clear
 main=bloom*k*strength
 shade=6.02*main
 hold=clear_light(p,x,y,i)
 strength*=hold
 main*=hold
 shade*=hold
 band(v,x,y,shade,REST,.255*u*rest,3.05)
 loc=np.clip(.26*left+q[0]*1.22+q[1]*.12-.076,0.,1.)
 core=np.minimum(k,loc)
 band(v,x,y,6.2*main,MAIN,.993*rest)
 band(v,x,y,4.8*core*bloom*strength,0xffffdc77,.83*u*rest,1.23)
def install():
 prior=ripple.Pool.rings
 if getattr(prior,'_finelight65',False):return
 @wraps(prior)
 def rings(self,v):
  changes=[c for c in self.wave if c[0] in (1,3,5) and -.007<c[1]<.322]
  if not changes or self.grow<.99 or v.t<105.09 or v.t>=106.48:return prior(self,v)
  # Preserve the flower wakes and their motion exactly.
  class Rest:
   def __init__(p):
    p.m=self.m;p.wave=[c for c in self.wave if c not in changes];p.elev=self.elev
  prior(Rest(),v)
  for back,front in self.section():
   with v.at():
    v.clipshape(polygon(np.vstack((back,front[::-1]))))
    for c in changes:glints(v,self,c)
 rings._finelight65=True
 ripple.Pool.rings=rings
