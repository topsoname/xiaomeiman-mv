"""As the shutter clicks the barrel is almost touching the viewpoint.
A slowly moving contact patch holds while the near iris takes focus.
The subject stays ink-sharp. Sub-exposures keep their own perspective."""
import grace29 as dolly, polarglass29 as coating, steadicam29 as rail
from paper import S,sk,WH,pm,N,C
import aureole as h
from relay import tint
from dataclasses import replace,dataclass
from math import acos,sqrt,pi
@dataclass(frozen=True)
class Optic:
 path:object=dolly.plate
 coc:float=0.
 far:float=1068.
 near:float=814.
 soft:float=0.
 fade:float=0.
 focus:float=0.
 clear:float=186.132
 @property
 def first(self):return self.path.gleam[0]-.076
 def radius(self,r):
  return self.coc*S(r,self.near,self.far)
control=Optic()
def cover(v,t,x,y,r):
 if t<=185.587 or t>=control.first:return before(v,t,x,y,r)
 # Occlusion of a uniform disk by a straight edge. This narrow part
 # of the front element is locally flat on the scale of the pupil.
 rad=control.radius(r)
 if rad<=.65:return before(v,t,x,y,r)
 before(v,t,x,y,r+rad+.92)
 tip=r+rad
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeRadial((0.,0.),tip,[tint(N,v)for v in weights],
     [1.+(k-1.)*rad/tip for k in pos]))
 v.c.drawCircle(0.,0.,tip+.71,p)
pos=[k/9. for k in range(-9,10)]
weights=[(acos(-u)+u*sqrt(max(0.,1.-u*u)))/pi for u in pos]
def engrave(v,t,r):
 if 185.616<t<control.first and control.coc>.1:
  alpha=(1.-S(control.radius(r),.1,control.coc*.5))*S(t,185.668,185.908)
  if alpha>0.:v.dot(.0,.0,r,C,.988*alpha,5.37)
  return
 # The near barrel passes focus first. Resolve the etching only
 # as the edge slows, without changing the emitter on the dial.
 amount=control.focus*S(t,185.911,186.045)*(1.-S(t,control.clear,186.231))
 if amount<.09:return after(v,t,r)
 p=sk.Paint()
 p.setImageFilter(sk.ImageFilters.Blur(amount,amount,sk.TileMode.kDecal))
 a=r+198.
 v.c.saveLayer(sk.Rect.MakeLTRB(-a,-a,a,a),p)
 try:after(v,t,r)
 finally:v.c.restore()
def volume(t):
 f,b,c=rail.portrait(t)
 p=control.path
 if t<186.24 or t>=p.end:return f,b,c
 u=rail.progress(t,p);q=rail.offset(u,p.pan)
 a=4.*q*(1.-q)
 s=rail.progress(t+p.ahead,p)
 amp=rail.magnification(rail.offset(s,p.scale),.516,p.log)
 stage=rail.case.rig(t-rail.old.MARK)
 f.setup=replace(f.setup,x=rail.lerp(stage.x,458.,q),
    y=rail.lerp(stage.y,628.,q)+a*p.lift,
    z=stage.z*amp,roll=stage.roll-.73*q+a*p.turn)
 return f,b,c
def ocean(v,t):
 p=control.path
 if t<186.24 or t>=p.end:return rail.sky(v,t)
 u=rail.offset(rail.progress(t,p),p.pan)
 h=rail.lerp(S(u,.041,1.),u,p.horizon)
 t0=t-rail.old.MARK+2.687
 v.all(rail.case.L)
 v.dot(1384.-609.*h,393.+27.*h,662.-419.*rail.lerp(h,1.-(1.-h)**1.37,p.depth),rail.case.P)
 with v.at(-647.,547.,1.458):rail.case.shorefocus.seaside(v,t0)
 rail.case.cloud(v,2164.-24.*t0-1191.*h,140.-97.*h,500.-341.*h,rail.C)
def mark(v,x,y,r,turn=0,aperture=.4,primary=N,light=C,accent=0xfffa513a,inner=None,core=1.,detail=1.):
 t=v.t
 depth=S(t,185.621,185.769)*(1.-S(t,185.909,186.17))
 amount=control.soft*depth
 def lightpass():
  from paper import mix
  source(v,x,y,r,turn,aperture,primary,mix(light,N,control.fade*depth),accent,inner,core,detail)
 if amount<.09:return lightpass()
 p=sk.Paint()
 p.setImageFilter(sk.ImageFilters.Blur(amount,amount,sk.TileMode.kDecal))
 v.c.saveLayer(sk.Rect.MakeLTRB(x-r-18.,y-r-18.,x+r+18.,y+r+18.),p)
 try:lightpass()
 finally:v.c.restore()
def setup(o):
 global control,before,after,source
 control=o
 coating.setup(o.path)
 if not globals().get('before'):
  before=h.aperture;after=h.housing
  h.aperture=cover;h.housing=engrave
  rail.case.portrait=volume;rail.case.sky=ocean
  source=rail.releaser.lens;rail.releaser.lens=mark
def install():setup(control)
