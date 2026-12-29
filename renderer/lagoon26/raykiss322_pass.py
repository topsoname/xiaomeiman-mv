"""Projected sunrise on a turn of the bangs and the hand underneath the cheek."""
from dataclasses import dataclass
from math import acos, sqrt, exp
from functools import lru_cache
import baypose
import sunwatch
from paper import sk,S,op,shape,sampler
@dataclass(frozen=True)
class Glass:
 clear:float=.0
 edge:float=.0
 silk:float=.0
 diff:float=.0
 sea:float=.0
 hour:float=1.
 cut:float=1.
SUN=Glass(.17,.64,.521,.094,.142,1.129,.91)

# First moment of just the portion of the disc above the waterline.
# Project that light back into the girl's local, mirrored camera plane.
def visible(y,r,h):
 d=min(1.,max(-.99,(h-y)/r))
 u=sqrt(1.-d*d)
 return y-2.*r*u**3/(3.*(acos(-d)+d*u))
def screen(t):
 q=sunwatch.Bay(t)
 x=sunwatch.seat(t)
 rise=223.*(1.-S(t,16.124,17.582))
 m=.614-.032*x/600.
 return (469.+x-q.sx)/m+504.,(q.sy-910.1-rise)/m+1013.,q.r/m,(q.h-910.1-rise)/m+1013.
def path(pts):return shape(*pts,())
def colour(rgb,k):
 p=sk.Paint(AntiAlias=True,Color=op(rgb,k))
 p.setBlendMode(sk.BlendMode.kSrcATop)
 return p
def temper(c,x,y,w,h,pigment,power,rotation=0.,hole=False):
 if power<.0004:return
 c.save()
 c.translate(x,y);c.rotate(rotation);c.scale(w,h)
 p=sk.Paint(AntiAlias=True)
 if hole:
  p.setBlendMode(sk.BlendMode.kDstOut)
  a=(1.,1.,.865,.215,0.);stops=(0.,.634,.737,.866,1.)
 else:
  a=(1.,.881,.52,.152,.0);stops=(.0,.21,.45,.71,1.)
 p.setShader(sk.GradientShader.MakeRadial((0.,0.),1.,[op(pigment,power*b)for b in a],stops))
 c.drawRect(sk.Rect.MakeLTRB(-1.,-1.,1.,1.),p)
 c.restore()
def chip(c,p,col,w):
 if w>.001:c.drawPath(path(p),sk.Paint(AntiAlias=True,Color=op(col,w)))
def rim(c,im,source,gain,s):
 x,y,top,u=source
 c.saveLayer(sk.Rect.MakeLTRB(158.,0.,664.,960.),sk.Paint())
 # The sun is seen edge on through the lock. Keep the top line dark
 # and open up a second, smaller reflection along the sleeve.
 a,b=0xffff793f,0xffffad57
 warm=gain*s.edge
 temper(c,326.,top+8.,212.,202.,a,.87*warm)
 temper(c,322.,top+24.,127.,86.,b,.755*warm,-15.)
 temper(c,357.,414.,108.,146.,a,.303*warm)
 temper(c,290.,676.,96.,282.,a,.39*warm,24.)
 p=sk.Paint(AntiAlias=True);p.setBlendMode(sk.BlendMode.kDstOut)
 ang=2.77
 p.setImageFilter(sk.ImageFilters.Blur(ang,ang*.67,sk.TileMode.kDecal))
 span=(4.68+3.47*u)*s.cut
 c.drawImage(im,span,span*(285.-y)/(335.-x),sampler('linear'),p)
 c.restore()
def skin(c,h,k):
 pearl=0xfffffce5
 apricot=0xffee8d62
 # The heel of her palm shields the chin and the upper wrist.
 chip(c,[(391.,466.),(428.,481.,459.,488.,472.,516.),
  (489.,526.,472.,550.,450.,587.),(454.,563.,456.,558.,444.,539.),
  (425.,506.,410.,496.,391.,466.)],apricot,.308*h)
 chip(c,[(407.,533.),(420.,565.,355.,708.,235.,879.),(342.,696.,402.,578.,407.,533.)],pearl,.89*k)
 chip(c,[(225.,903.),(223.,932.,226.,970.,237.,982.),(232.,965.,238.,915.,272.,838.),
   (247.,872.,231.,894.,225.,903.)],pearl,.82*k)
 chip(c,[(344.,405.),(355.,393.,377.,376.,381.,372.),(349.,407.),
   (334.,465.),(338.,432.,340.,411.,344.,405.)],0xffffffec,.89*k)
 chip(c,[(329.,456.),(321.,480.,324.,486.,344.,497.),(327.,488.,328.,471.,329.,456.)],pearl,.77*k)
 chip(c,[(396.,328.),(411.,332.,430.,329.,434.,327.),(415.,336.,402.,351.,399.,365.),
      (398.,349.,394.,335.,396.,328.)],pearl,.87*k)
 # One facet under the fringe and a quiet turn of the cheek.
 chip(c,[(405.,328.),(451.,328.,454.,306.,460.,266.),(463.,308.,449.,324.,428.,329.),
  (418.,333.,409.,334.,405.,328.)],apricot,.52*h)
 chip(c,[(387.,455.),(404.,472.,436.,479.,459.,482.),
   (431.,481.,393.,461.,387.,455.)],0xffffbe86,.67*h)
def passage(c,w,p):
 # A cut of colour in the first clump, cut short of the silhouette.
 chip(c,[(407.,295.),(414.,309.,423.,315.,432.,314.),
     (427.,316.,422.,318.,419.,318.),(413.,313.,408.,304.,407.,295.)],0xffffb868,w*.55)
 chip(c,[(367.,267.),(365.,294.,370.,310.,381.,319.),
    (373.,307.,370.,290.,367.,267.)],0xffffb565,.7*w)
 chip(c,[(387.,255.),(385.,282.,391.,293.,398.,304.),
    (396.,282.,393.,268.,387.,255.)],0xffff8d52,.32*w)
 chip(c,[(395.,205.),(399.,180.,424.,157.,443.,148.),
     (427.,159.,412.,181.,395.,205.)],0xffffa875,.49*p)
 chip(c,[(429.,264.),(425.,240.,442.,206.,457.,185.),
     (440.,215.,429.,244.,429.,264.)],0xffffdf86,.87*w)
def paint(im,t,s):
 f=60.*t
 if not 1020.3<f<1212.3:return im
 v=sk.Surface(im.width(),im.height())
 c=v.getCanvas();c.clear(sk.ColorTRANSPARENT);c.drawImage(im,0.,0.)
 x,y,r,water=screen(t)
 h=S(f,1020.3,1058.1)*(1.-S(f,1109.6,1212.3))
 heat=h*(1.-.28*S(f,1063.,1112.))
 first=exp(-.5*((f-1057.)/12.5)**2)
 ray=visible(y,r,water)
 top=282.+(ray-380.)*s.hour
 on=exp(-.5*((top-294.)/77.1)**2)
 over=exp(-.5*((top-136.)/57.5)**2)
 c.saveLayer(sk.Rect.MakeLTRB(75.,1.,745.,1024.),colour(0xffffffff,1.))
 temper(c,324.,top-36.,273.,202.,0xffff7f4e,s.clear*heat,1.)
 temper(c,347.,top+45.,146.,151.,0xffffb459,s.clear*heat*(.73+.49*first),16.)
 temper(c,392.,372.,134.,165.,0xffff9250,s.diff*heat*.798,-11.)
 temper(c,349.,541.,137.,342.,0xffff9150,s.diff*h*.915,22.)
 temper(c,331.,778.,203.,232.,0xffffa05e,s.sea*h*.66,2.)
 # Soft refraction from the low crest. Seen across the outside of the
 # forearm as the girl's eye turns to the crown of the sun.
 ramp=S(f,1030.,1096.)
 temper(c,430.,788.-273.*ramp,139.,84.,0xffffb355,s.sea*h*first*.63,-7.)
 temper(c,296.,737.-235.*ramp,184.,44.,0xffffce7a,s.sea*h*first*1.16,-7.)
 temper(c,296.,710.-235.*ramp,88.,16.,0xfffff6cf,s.sea*h*first*.79,-7.)
 temper(c,388.,472.-53.*ramp,97.,69.,0xffffd993,s.sea*h*first*.71,8.)
 if s.silk>0:
  skin(c,s.silk*h,s.silk*heat*(.73+.326*first))
  passage(c,s.silk*heat*on*.836,s.silk*heat*over*.73)
 if s.edge>0:rim(c,im,(x,ray,top,first),heat,s)
 temper(c,534.,280.,133.,127.,0xffffffff,1.,20.,True)
 c.restore()
 return v.makeImageSnapshot().makeRasterImage()
def install():
 prior=baypose.profile
 if getattr(prior,'_raykiss322',False):return
 @lru_cache(1)
 def new(t):
  return paint(prior(t),t,SUN)
 new._raykiss322=True
 baypose.profile=new
