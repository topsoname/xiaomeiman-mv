"""On the pier. Come quietly up to the photographer's shoulder.
One rack focus, on the little red release below the paw.
"""
import catchlight as eye,shutter,releaser as camera
from paper import S,C,N,L,R,WH,sk,lerp,mix,sat
from surf6_glass import MARK
from math import sqrt,pi,sin
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Angles:
    when:tuple=(184.017,184.862,.181,.202)
    curve:float=.124
    bias:float=.156
    earlier:float=.116
    lift:float=12.6
    side:float=5.3
    depth:float=.77
    light:float=.419
    stream:float=.37
    shot:float=.186
    focus:tuple=(184.086,184.445,184.724,184.982)
    ease:float=.099
    gap:float=21.
    bloom:float=22.
    ink:float=.125
    pause:float=.14
    peak:float=.344
    taper:float=.121
def weight(t,first,last,up,down):
 if t<=first:return 0.
 if t>=last:return 1.
 u=t-first;m=last-first-.5*(up+down)
 def wing(x,k):
  # Gentle lift at the top of the rail, no change of direction at the splice.
  return .5*(x-k/pi*sin(pi*x/k))/m
 if u<up:return wing(u,up)
 if t>last-down:return 1.-wing(last-t,down)
 return (u-.5*up)/m
def cycle(t):
 p=option
 if not 184.015<=t+MARK<184.995:return raw_motion(t)
 u=weight(t+MARK,*p.when)
 h=u*(1.-u)
 return u+h*(p.curve+p.bias*(2.*u-1.))
def rig(t):
 s=raw_rig(t)
 if not 184.015<t+MARK<184.982:return s
 p=option
 q=cycle(t)
 h=q*(1.-q)*4.
 # Ease into the tilt and the parallel movement separately.
 return replace(s, x=s.x+p.side*h,y=s.y-p.lift*h, z=s.z-p.earlier*.398*h,
             tilt=s.tilt+p.ease*3.415*h,bearing=s.bearing-p.ease*1.2*h)
def phrase(v,t):
 if not eye.FLAT<=t<-.011:return raw_phrase(v,t)
 p=option
 u=t+2.687
 # Hold the last syllable still against the moving outline. Give the
 # upper line its own exit before the two little brackets come in.
 a=S(t,-.014-p.ink,-.014)
 b=S(t,-.128-p.pause,-.128)
 v.sing('so',351.-p.bloom*b,292.,135,N,'m700',1.29,0,2,how='bloom',a=1.-b)
 v.sing('so',506.-p.gap*a,517,158,N,'m900',1.12,2,6,how='hit',lead=.216,a=1.-a)
 v.flower(591.-p.bloom*b,277.,46.*(1.-b),R,C,u*52.)
 v.sing('keep',350.,315.,125,N,'m700',1.19,0,2,how='rise',lead=(.137,.149),amplitude=.648)
 v.sing('keep',394.,547.,178,N,'m900',1.15,2,4,how='hit',lead=(.146,.189))
def veil(t):
 a,b,c,d=option.focus
 return S(t,a,b)*(1.-S(t,c,d))
def barrel(v,f,angle,opn,detail=1.):
 spread=veil(v.t)*option.depth
 if spread<.045:return raw_barrel(v,f,angle,opn,detail)
 # Only the projecting front element is outside the plane of focus.
 # The engraved shoulder and finger remain in the same field.
 sigma=spread/f.setup.z
 effect=sk.ImageFilters.Blur(sigma,sigma,sk.TileMode.kDecal)
 a,b,c,d=f.surface([(-235.,-215.),(-235.,245.),(235.,245.),(235.,-215.)],63.).getBounds()
 bounds=sk.Rect.MakeLTRB(a-65.,b-55.,c+65.,d+55.)
 v.c.saveLayer(bounds,sk.Paint(ImageFilter=effect))
 raw_barrel(v,f,angle,opn,detail)
 v.c.restore()
def lens(v,x,y,r,turn=0,aperture=.4,primary=N,light=C,accent=R,inner=None,core=1.,detail=1.):
 k=veil(v.t)
 if k>.0:
  p=option
  light=mix(light,0xff91b4d9,k*p.light)
  accent=mix(accent,0xff416b9b,k*p.stream)
  detail*=1.-p.shot*k
 raw_lens(v,x,y,r,turn,aperture,primary,light,accent,inner,core,detail)
def sample(t):
 n,angle=raw_shutter(t)
 if not 184.015<t<184.986:return n,angle
 p=option
 a,b,x,y=p.when
 u=S(t,a+.006,a+x)*(1.-S(t,b-y+.031,b+.01))
 return (11 if u>.346 else 7,.197+u*(p.peak-.197))
def setup(p):
 global option,raw_motion,raw_rig,raw_phrase,raw_barrel,raw_lens,raw_shutter
 option=p
 if not globals().get('raw_motion'):
  raw_motion=eye.cycle;eye.cycle=cycle
  raw_rig=eye.rig;eye.rig=rig
  raw_phrase=eye.phrase;eye.phrase=phrase
  raw_barrel=camera.barrel;camera.barrel=barrel
  raw_lens=camera.lens;camera.lens=lens
  raw_shutter=shutter.samples;shutter.samples=sample
def install():setup(Angles())
