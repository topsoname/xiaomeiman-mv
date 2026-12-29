"""One flower, seen through the camera, then against the open sky.
Lift it from the real sight centre just as the shutter opens. The light
is brightest near the glass. Let it wash left a little after the click.
"""
from paper import *
from indicate import keys,turn,xy
from breezy import breath
from relay import pool
from flutter6_hand import wedge
import fable26 as rig,instamoment as im,flutter6_sky as sky,petalcatch as cat
BEGIN=70.278
END=70.804
T0=70.406
T1=70.784
@lru_cache(maxsize=8)
def ray(t):
 q=im.second_rig(t)
 h,k=im.placement(q,t)
 return h+k*im.point(q.box(im.SCOPE)),k*im.scale(q)*.01126
@lru_cache(maxsize=1)
def close():
 before,x,angle,b=blossom(T1-.001)
 after,y,a,k=blossom(T1+.001)
 z,r,a,k=blossom(T1)
 return z,(after-before)*500.,r,(y-x)*500.
def gate(t):
 if t<T0:return (*ray(t),-146.57,.803)
 if t>=T1:return blossom(t)
 z,k=ray(T0)
 far,vel,r,w=close()
 a,b=sky.old_blossom(t)[2:]
 x=keys(t,((T0,z.real,0.),(70.487,1296.,-1231.),(70.594,1120.,-1590.),
    (70.687,1012.,-691.),(T1,far.real,vel.real)))
 y=keys(t,((T0,z.imag,0.),(70.476,430.,-947.),(70.571,342.,-739.),
       (70.68,299.,-308.),(T1,far.imag,vel.imag)))
 width=keys(t,((T0,k,.0),(70.487,.684,2.72),
   (70.598,.846,.703),(T1,r,w)))
 return complex(x,y),width,lerp(-146.57,a,S(t,T0,70.586)),b
def coating(v,t):
 if t<70.363 or t>=END:return glass(v,t)
 alpha=1.-S(t,70.363,T0)
 if alpha>.0:
  with im.bay.wash(v,alpha):glass(v,t)
def cast(v,t):
 if t<70.361:return
 if t>=70.5:return sky.floret(v)
 k=S(t,70.361,T0)
 if k<.001:return
 with im.bay.wash(v,k):
  z,r,a,b=gate(t)
  with v.at(*xy(z),r,a,r*b):
   v.path(cat.FLOWER,R)
   dx,dy=xy(turn(-a)*(2.7+4.5j))
   wedge(v,cat.FLOWER,dx,dy,0xffffac5e,.684)
   wedge(v,cat.FLOWER,-dx*.96,-dy,0xffbd2730,.45)
   v.dot(.87,2.12,16.12,0xffcc3033,.54)
   v.dot(0.,0.,15.08,C)
   v.dot(-4.,-5.,4.58,WH,.93)
def shade(t):
 # Slopes match across the cornflower and sea blue intersections.
 return 0xff000000+sum(round(ch(t))<<j for j,ch in channels)
def skygrad(v,t,z):
 scene=sk.Paint(AntiAlias=True)
 travel=breath(t,70.33,70.496,70.719)
 scene.setShader(sk.GradientShader.MakeRadial(xy(z),1600.,[shade(t+w*travel)for w in (.058,.032,.0,-.036,-.045)],
                 [.0,.314,.616,.941,1.]))
 v.c.drawPaint(scene)
def passing(v):
 t=v.t
 if t<=BEGIN or t>=END:return original(v)
 x,y,r=im.frame(t)
 z,k=ray(t)
 skygrad(v,t,z)
 back=1.-S(t,70.387,70.61)
 new=S(t,70.504,70.734)
 if back>.0001:
  with im.bay.wash(v,back):
   im.portrait(v,t)
   im.timer(v,t,x,y,r)
   im.corners(v,x,y,2.*r+24.,2.*r+24.,C,79.,4.62)
 # Moving light stays local to the camera before the distant sky
 # changes. Keep the lettering clear on the navy side of the screen.
 phase=breath(t,70.34,70.485,70.732)
 if phase>.001:
  im.glow(v,*xy(z),46.+933.*S(t,70.343,70.617),.911*phase,0xfffff1d9)
  pool(v,*xy(z),281.,271.,C,.586*phase)
 snap=breath(t,70.339,70.424,70.565)
 if snap>.001:
  v.star(*xy(z),119.*snap,C,snap**.436,18.*(t-70.),1.04)
 ink=1.-S(t,70.392,70.526)
 if ink>.0:
  with im.bay.wash(v,ink):im.second(v,t)
 if new>.0001:
  with im.bay.wash(v,new):
   with v.at():
    v.disc(*sky.frame(t))
    cat.backdrop(v)
   cat.reach(v)
 cast(v,t)
def samples(t):
 n,w=prior(t)
 if 70.362<t<70.776:
  f=breath(t,70.367,70.537,70.755)
  n=max(n,11 if f>.32 else 5)
  w=max(w,.178+.219*f)
 return n,w
def install():
 global glass,original,blossom,prior,channels
 if getattr(im,'_lark27',False):return
 im._lark27=True
 from acting_curves import Curve
 import shutter
 path=((70.278,N),(70.328,0xff1a2d53),(70.38,0xff203d78),
       (70.461,0xff426ac3),(70.526,0xff6894e0),(70.604,0xffa8cbed),
       (70.674,0xffe0eafa),(70.749,C),(END,C))
 channels=tuple((j,Curve(*[q for t,col in path for q in (t,(col>>j)&255)])) for j in (0,8,16))
 original,im.passing=im.passing,passing
 glass,rig.flower=rig.flower,coating
 blossom=sky.blossom
 sky.blossom=cat.blossom=gate
 prior,shutter.samples=shutter.samples,samples
