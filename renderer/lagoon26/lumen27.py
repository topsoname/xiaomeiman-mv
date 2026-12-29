"""Separate the exposure, return spring and iris pull-back.
All positions share the same 1/60s plate. The box does not move off
the contact until the indicator lights. The barrel settles into the
old orbit well before the ear pin comes away.
"""
import cabinet, catchlight, aureole, shutter
from paper import S,C,N,lerp,J,L,D,WH, P,event
from indicate import turn,xy
from relay import pool
from surf6_glass import ramp,tint
from math import sin,cos,radians
from dataclasses import replace
from indicate import keys
from surf6_glass import MARK
from surf6_paw import SHOT
from math import sqrt
LIGHT=MARK+SHOT
def pull(t):
 return keys(t,((185.615,.0,.0),(185.679,.076,2.24),
    (185.745,.24,2.64),(185.856,.554,2.981),(185.969,.859,2.214),
    (186.055,.985,.599),(186.123,1.,0.)))
def portrait(t):
 f,p,q=raw_portrait(t)
 if not aureole.SHRINK<t<186.124:return f,p,q
 stage=cabinet.rig(t-MARK)
 u=pull(t)
 # The plate withdraws slightly faster than the shoulder moves to
 # screen left. Maintain air between the tip of the scarf and the iris.
 h=4.*u*(1.-u)
 f.setup=replace(f.setup,x=lerp(stage.x,458.,u+.041*h*h),
          y=lerp(stage.y,628.,u)+18.2*h,
          z=stage.z*(1.-.484*(u+.044*h)),roll=stage.roll-.73*u)
 # Slightly delayed release of the near lid. Use its old aperture on
 # both sides of the interval, preserving the downward look at the dial.
 if 185.597<t<185.801:
  q.lids=(q.lids[0]*S(t,185.663,185.793),q.lids[1])
 return f,p,q
def dive(t):
 if not aureole.SHRINK<t<186.108:return raw_dive(t)
 x=keys(t,((aureole.SHRINK,967.,.0),(185.693,899.,-938.),
          (185.859,740.,-850.),(185.973,665.,-362.),(186.097,643.,0.)))
 r=keys(t,((aureole.SHRINK,1130.,.0),(185.656,1005.,-2484.),
          (185.738,830.,-2019.),(185.848,599.,-2118.),
          (185.942,425.,-1600.),(186.029,328.,-636.),(186.108,306.,0.)))
 r+=12.*S(t,185.841,185.947)*(1.-S(t,185.955,186.066))
 return x,aureole.CY,r
def sky(v,t):
 # Parallel translation of the sun keeps it behind the ears during
 # the retreat, tracing an arc a little slower than the camera.
 if not 185.637<t<186.123:return raw_sky(v,t)
 u=pull(t)
 h=S(u,.039,1.)
 old=S(t,185.637,186.038)
 c=t-MARK
 v.all(cabinet.L)
 v.dot(1384.-609.*h,393.+27.*h,662.-419.*h,cabinet.P)
 with v.at(-647.,175.+372.*old,1.458):
  cabinet.shorefocus.seaside(v,c+2.687)
 cabinet.cloud(v,2164.-24.*(c+2.687)-1191.*old,140.-97.*old,500.-341.*old,C)
def titles(v,t,a=1.):
 if not 185.738<t<186.104:return raw_titles(v,t,a)
 # The first syllable lives on the dark side of the moving rim.
 x,y,r=dive(t)
 dx=keys(t,((185.77,199.,-893.),(185.852,91.,-1167.),
       (185.921,24.,-673.),(185.993,.0,.0)))
 v.sing('halo',1489.+dx,379,110,C,'m650',1.15,0,3,how='bloom',lead=(.041,.139,.145),a=a)

def barrel(v,t,r):
 if not 185.781<t<186.116:return old_mount(v,t,r)
 # As the camera pulls away, a shoulder, then the scale, then the
 # inner edge turn towards us. Never reveal an entire ring by clipping.
 u=S(t,185.864,186.048)
 k=S(t,185.85,186.099)
 free=463.+4.*(sqrt(r)-sqrt(306.))
 w=lerp(r+157.*S(t,185.854,186.052),free,S(t,186.009,186.108))
 gap=w-r
 if k>.001 and gap>.0:
  with v.at():
   v.disc(.0,.0,w)
   v.disc(.0,.0,r,True)
   ramp(v,-w,-w,2.*w,2.*w,[(-.73*w,-.85*w),(.8*w,.92*w)],
      [tint(J,.274*k),tint(0xff4774be,.137*k),tint(D,.773*k),tint(J,.155*k)],
      [.0,.259,.651,1.])
   with v.at():
    v.disc(.0,.0,w-64.)
    v.dot(.0,.0,w-66.,0xff091639,.71*k)
    v.arc(.0,.0,w-69.,-143.,67.,0xff729ccc,2.11,.893*k)
    v.arc(.0,.0,w-71.,58.,43.,L,2.38,.646*k)
    reveal=S(r,398.,361.)
    v.arc(.0,.0,r+9.,-21.,51.,J,2.27,.753*k*reveal)
    v.arc(.0,.0,r+5.,143.,27.,J,1.45,.675*k*reveal)
 if u>.0 and gap>0:
  with v.at():
   v.disc(.0,.0,r,True)
   a=-14.6*(t-185.957)
   v.dot(.0,.0,w,C,.94*u,3.87)
   if gap>60.:
    v.dot(.0,.0,w-65.,C,u*S(gap,60.,129.),7.71)
   aureole.dial(v,.0,.0,w-12.,a,C,1.28,60,alpha=u)
 v.dot(.0,.0,r,C,.988*S(t,185.624,185.82),5.37)

def exposure(v,t):
 old_exposure(v,t)
 k=S(t,185.728,185.908)*(1.-S(t,185.979,186.113))
 if k<.001:return
 # A bevel shadow, seen only as the edge catches the light.
 x,y,r=dive(t)
 wi=min(81.,r*.217)
 with v.at(x,y):
  p=aureole.sk.Paint(aureole.pm(WH))
  p.setShader(aureole.sk.GradientShader.MakeRadial((0.,0.),r,
     [tint(0xff1a4c89,.0),tint(0xff164477,.051*k),tint(0xff162441,.168*k)],
     [1.-wi/r,1.-.44*wi/r,1.]))
  v.c.drawCircle(0.,0.,r,p)
def sample(t):
 m,angle=prior(t)
 if 185.605<t<186.103:
  k=S(t,185.615,185.764)*(1.-S(t,185.909,186.071))
  m=13 if k>.244 else 9 if k>.094 else 7
  angle=.219+.156*k
 return m,angle
def install():
 global raw_dive,raw_portrait,raw_sky,raw_titles,prior,old_mount,old_exposure
 if getattr(cabinet,'_lumen27',False):return
 cabinet._lumen27=True
 old_mount=aureole.housing
 old_exposure=aureole.exposure
 aureole.exposure=exposure
 aureole.housing=barrel
 raw_dive=aureole.dive
 raw_portrait=cabinet.portrait
 raw_sky=cabinet.sky
 raw_titles=aureole.titles
 prior=shutter.samples
 aureole.dive=dive
 cabinet.portrait=portrait
 cabinet.sky=sky
 aureole.titles=titles
 shutter.samples=sample
