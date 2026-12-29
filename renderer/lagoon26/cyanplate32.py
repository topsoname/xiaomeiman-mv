"""Dial test B. The edge of the exposed sea and the returning glass rim
share one easing curve. The blue plate comes up behind the red hand.
Mix the cat from cream to opaque before developing the rest of the sky."""
from watchwater32 import *
import watchwater32 as source
import suncat28 as printlab
from indicate import turn,xy
@dataclass(frozen=True)
class Ink(Silver):
 rays:float=.31
 fog:float=.09
 instant:float=.447
 iris:float=85.114
 phase:float=85.041
 exit:float=85.426
 rim:float=.206
 wake:float=.531
 caustic:float=.439
 cool:float=.0
 vapor:float=.0
 fresh:float=.0
 flare:float=.0
 walk:float=17.
p=Ink(base=.256,more=.23,start=82.948,stop=83.516,lead=84.116,full=85.086,
      retreat=85.424,gap=3.7,feather=11.,flank=.693,air=.425,sheen=.647,centre=.351)
tests=[None,p,
 p.mod(base=.21,more=.301,air=.364,instant=.491,phase=85.10,iris=85.063,caustic=.59,fog=.043,rim=.3,walk=28.,flare=.296),
 p.mod(base=.278,more=.284,air=.492,instant=.586,phase=85.136,iris=85.071,caustic=.706,fog=.042,rim=.15,walk=7.,flare=.485,fresh=.167),
 p.mod(base=.191,more=.413,air=.401,instant=.363,phase=85.104,iris=85.006,caustic=.547,fog=.086,rim=.183,walk=29.,flare=.45,fresh=.31),
 p.mod(base=.269,more=.233,air=.438,instant=.35,phase=85.164,iris=85.117,caustic=.91,fog=.101,walk=32.,flare=.671,mode=3),
 p.mod(base=.222,more=.337,air=.591,instant=.446,phase=85.064,iris=85.11,caustic=.897,fog=.068,rim=.173,walk=13.,flare=.531,fresh=.242,mode=3),
 p.mod(base=.302,more=.271,air=.637,instant=.617,phase=85.107,iris=85.053,caustic=.698,fog=.043,rim=.292,walk=4.,flare=.512,fresh=.187,feather=6.,gap=1.04)]
class Negative:
 def __init__(self,v,weight):self.v=v;self.weight=weight
 def __getattr__(self,k):return getattr(self.v,k)
 def box(self,x,y,w,h,c,*args,**kw):
  if c!=U:return self.v.box(x,y,w,h,c,*args,**kw)
  with self.v.at():
   self.v.clip(-105.,481.,1210.,566.)
   wash(self.v,(.0,481.),(.0,991.),[0xff73cbfc,0xff589ef6,0xff447fe7,0xff567fd8],[0.,.21,.664,1.])
 def clip(self,x,y,w,h,*args,**kw):
  if y==481. and h==356.:h=573.
  return self.v.clip(x,y,w,h,*args,**kw)
 def bar(self,x,y,n,theta,c,w,a=1.):
  return self.v.bar(x,y,n,theta,c,w*(1.+.38*self.weight),min(1.,a*(1.+.212*self.weight)))
def spark(v,t,p,phase,k):
 # Keep the reflected highlight near the tip after it passes nine.
 # Distance from the shaft widens to the left towards the foreground.
 b=day.clock_phase(t)
 s=S(t,83.674,84.193)*(1.-S(t,84.996,85.391))*k
 if s<.001:return
 spot=(324.*turn(b)).real
 scale=431./500.;x=lerp(max(-287.,spot),-184.*scale,S(t,84.226,84.93))
 y=-19.*scale
 pool(v,x,y-1.,184.,47.,0xffffcb68,s*.519)
 pool(v,x,y+21.,81.,158.,0xffffe880,s*.317)
 pool(v,x,y-.6,116.,9.,C,s*.984)
 for i in range(16):
  u=(i+.5)/16.;y0=6.+u**1.53*219.
  f=.5+.5*sin(3.17*phase+1.97*i)
  q=x-18.*u+u*32.*sin(i*5.3)+5.*cos(4.38*phase+i*.56)
  r=16.2+7.*f+u*18.
  v.bar(q,y+y0,r*(.44+.56*f),0.,0xfffff2c2,2.86+1.56*u,s*(.21+.79*f)*(1.-S(u,.77,1.)))
def render(v,t,P):
 if not P or not P.start<t<P.retreat:return
 e,a,q=strength(t,P)
 if e*q<=.000001:return
 phase=photo.exposure(t-dawn.SNAP)
 r=431.+26.*S(phase,.083,1.822)
 scale=r/500.
 angle=day.clock_phase(t)
 extend=S(t,84.943,85.172)
 rim=lerp(405.,r,extend)
 y=-19.*scale
 z=(P.base*e+P.more*a)*q
 rad=P.walk*(1.-S(t,83.58,84.59))
 def layer():
  v.c.saveLayer(sk.Rect.MakeLTRB(-rim-2.,-rim-2.,rim+2.,rim+2.),None)
 def filter(alpha):
  grade=S(t,84.509,85.181)
  gate(v,sk.GradientShader.MakeRadial((.0,.0),rim+2.,
     [op(WH,alpha*f)for f in (lerp(P.centre,.938,grade),lerp(.91,1.,grade),1.,1.,
         lerp(P.flank,.967,grade),lerp(.057,.926,grade))],
     [.0,.187,.411,.765,.936,1.]))
 wave=S(t,83.627,84.743)
 sky=P.air*wave*q
 with v.at():
  v.disc(.0,.0,rim)
  if sky>.001:
   layer()
   wash(v,(0.,-rim),(0.,67.),[0xff69aaff,L,0xfff5fcff,0xffffe1b9,0xfffff4cf],[0.,.438,.711,.852,1.])
   v.bar(-113.,y-36.4,161.,.0,C,3.33,.874)
   v.bar(194.,y-62.3,84.,.0,C,2.42,.873)
   v.bar(284.,y-83.,79.,.0,C,1.99,.613)
   pool(v,-176.,y-105.,253.,156.,0xffffd89a,.481)
   with v.at(-r,-r,scale):
    photo.cloud(v,785.-27.*phase,119.,340.98,C)
   filter(sky)
   v.end()
  layer()
  with v.at(-r,-r+rad,scale):
   photo.breakers(Negative(v,P.sheen),phase)
  source.sweep_mask(v,t,P)
  if P.mode==3:
   k=S(t,83.274,84.131)
   y1=139.-257.*k
   gate(v,sk.GradientShader.MakeLinear([(0.,y1-109.),(0.,y1+113.)],[op(WH,.39),WH]))
  filter(z)
  v.end()
  spark(v,t,P,phase,P.caustic)
  if sky>.001:
   pool(v,-133.,y+rad+7.,203.,33.,0xfffff2c6,P.fog*wave*q)
   v.bar(-136.,y+rad,388.,.0,C,2.7,P.rim*wave*q)
   h=dawn.tip(t)
   pool(v,*xy(h),167.,155.,0xffffae53,P.flare*wave*q*.745)
   pool(v,*xy(h),80.,73.,0xfff8783a,P.flare*wave*q*.243)
def begin(preset):
 source.catch=render
 source.begin(preset)
 original=printlab.printcat
 def expose(v,t,phase,tint,alpha):
  P=selected[0]
  if P and 84.925<t<85.46:
   q=P.instant*S(t,84.925,P.phase)+(1.-P.instant)*S(t,P.iris,P.exit)
   tint=lerp(tint,q,1.-S(t,85.39,85.451))
   alpha=S(t,84.925,.063+84.925+P.fresh*.18)
  original(v,t,phase,tint,alpha)
 printlab.printcat=expose
def install():begin(tests[3])
