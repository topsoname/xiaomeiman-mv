"""The last red thread. Keep the original paw, the momentum of the star
and the bottom arc of the moon. Each candidate follows the same release."""
from paper import *
from relay import pool,tint
from dataclasses import dataclass
import eyedream as eye,cradlemotion as k
from moonpaw import xy
DROP=eye.DROP
PALL=0xffffe99b
@dataclass(frozen=True)
class Silk:
 collect:bool=True
 span:float=.197
 swing:float=43.
 hold:float=.003
 warmth:float=.60
 flare:float=.73
 saturation:float=.92
 fast:float=.0
style=Silk()
def hub(t,m=None):return eye.center(t,m or k.pose(t-k.START))
def anchor(t):
 m=k.pose(t-k.START)
 return m.anchor+hub(t,m)-m.hub
def east(t):
 ref=DROP-k.START
 return k.ribbon(k.star_at(ref)[1]-radians(211.*ease(res(t,DROP,154.38))))
def point(p,u):
 a,b,c,d=p;s=1.-u
 return a*s*s*s+3.*b*s*s*u+3.*c*s*u*u+d*u*u*u
def gather(t,m,c):
 centre=eye.bead(t)
 axis=east(t)
 foot=centre-34.*axis
 # The thread's lower 34 px are buried in the light. Pull them down the
 # tangent of the turning tip, with the same bearing at either side of DROP.
 q=res(t,DROP+c.hold,DROP+c.span)
 take=lerp(sc(q),q*q*(2.-q),c.fast)
 length=1.-take
 bend=(sin(q*pi)**2)*c.swing
 start=anchor(min(t,DROP+.044))-8.*k.ribbon(k.star_at(t-k.START)[1])
 a=lerp(start,foot,take)+complex(.52,-.12)*bend
 b=lerp(a,foot,.327)+complex(.8,-.4)*bend
 d=lerp(a,foot,.65)
 z=lerp(d,foot-88.*length*axis,S(q,.0,.55))
 return (a,b,z,foot),q,length
def recoil(t,m,c):
 # Release the star at the turnaround. The upper end stays in the little
 # crook between the toes until no red thread can be seen.
 p=hub(t,m)-m.hub
 pos,sc0=eye.rosette(t,m)
 q=res(t,DROP+c.hold,DROP+c.span)
 a=pos+sc0*(m.anchor-m.hub)+p
 u=k.ribbon(k.star_at(t-k.START)[1])
 l=1.-sc(q)
 d=(.92+.08*l)*l
 b=c.swing*sin(pi*q)**1.77
 p0=a-8.*u*sc0
 p3=a+259.*d*u+b*(.814-.6*q)*u*1j
 p1=lerp(p0,p3,.333)+1j*u*b*.606
 p2=lerp(p0,p3,.65)-1j*u*b*.63
 return (p0,p1,p2,p3),q,l
def release(v,t,h,m):
 if t<=DROP:return kept(v,t,h,m)
 c=style
 if t>=DROP+c.span:return
 p,q,l=(gather if c.collect else recoil)(t,m,c)
 a,b,d,e=p
 r=1.-S(q,.517,.948)
 if r<.001:return
 # One pearl at 235/259. It rides the curve and sinks into the tip.
 k0=(S(q,.06,.85) if c.collect else S(q,.04,.64))
 pos=point(p,lerp(243./267.,1. if c.collect else .795,k0))
 with v.at(*xy(m.hub-h)):
  fade=S(q,.02,.852)
  tone=mix(R,PALL,fade*c.warmth)
  path=shape(xy(a),(*xy(b),*xy(d),*xy(e)))
  sw=3.65*(.694+.306*l)
  if r>.004 and abs(e-a)>1.:
   z=sk.Paint(pm(tone,r,sw))
   inks=[tint(tone,r*(1.-.96*fade)),tint(tone,r),
      tint(mix(tone,0xfffffae8,c.saturation*S(q,.0,.55)),r)]
   z.setShader(sk.GradientShader.MakeLinear([xy(a),xy(e)],inks,[.0,.45,1.]))
   z.setAlphaf(1.)
   v.c.drawPath(path,z)
  radius=5.4*(.72+.28*l)
  v.dot(*xy(pos),radius,tone,r)
  v.dot(*xy(pos),radius*.472,C,r)
def wick(v,t):
 if not 153.536<t<153.991:return
 c=style
 z=eye.bead(t)
 if t<=DROP:
  _,a=k.star_at(t-k.START)
  tip=z-58.*k.ribbon(a)
 elif c.collect:
  p,q,l=gather(t,k.pose(t-k.START),c)
  a=S(q,.06,.85)
  tip=point(p,lerp(243./267.,1.,a))
  tip=lerp(tip,z,S(q,.482,.88))
 else:
  tip=z-(58.-53.*S(t,DROP,DROP+.132))*east(t)
 soft=S(t,153.554,153.68)*(1.-S(t,153.699,153.925))*c.flare
 if soft<.002:return
 pool(v,*xy(tip),36.,36.,0xffffc85e,.37*soft)
 pool(v,*xy(tip),18.,19.,0xfffff7c8,.42*soft)
 if t<DROP+.099:
  fade=(1.-S(t,DROP+.059,DROP+.099)) if c.collect else (1.-S(t,DROP,DROP+.036))
  v.dot(*xy(tip),4.32,WH,soft*fade)
def install():
 global kept
 if getattr(eye,'_thread35',False):return
 kept=eye.ribbon
 eye.ribbon=release
 base=eye.cat.lantern
 def star(v,z,a,r=45.):
  wick(v,v.t)
  return base(v,z,a,r)
 eye.cat.lantern=star;eye._thread35=True
