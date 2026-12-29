"""First exposure of the answer. The clock's star passes three o'clock,
developing the sea on the lower half of the glass. Under the moving edge
is the real negative that will later rise from the rail into the filmstrip."""
from hn_tint import *
import dialskin28 as watch
import redmorning as dawn
import seaphoto as photo
import sandthought as day
from dataclasses import dataclass,replace
from math import radians
@dataclass(frozen=True)
class Silver:
 base:float=.184
 start:float=82.956
 stop:float=83.692
 more:float=.143
 lead:float=84.219
 full:float=85.109
 retreat:float=85.377
 gap:float=6.25
 feather:float=15.6
 centre:float=.02
 flank:float=.561
 hue:int=0xff5784de
 tilt:float=.0
 air:float=.0
 sheen:float=.27
 relief:float=.0
 mode:int=1
 def mod(self,**k):return replace(self,**k)
base=Silver()
tests=[None,base,base.mod(base=.119,more=.18,air=.097,sheen=.384,flank=.412,feather=9.,gap=3.),
 base.mod(base=.261,more=.169,flank=.73,air=.148,sheen=.51,feather=7.,gap=1.,tilt=8.,centre=.36),
 base.mod(base=.112,more=.277,flank=.49,air=.166,lead=83.902,full=85.061,mode=2,sheen=.447,centre=.147),
 base.mod(base=.221,more=.264,flank=.79,air=.235,tilt=-14.,lead=84.048,full=84.987,mode=3,sheen=.76,centre=.247),
 base.mod(base=.231,more=.101,flank=.812,air=.147,tilt=14.,lead=84.018,full=85.183,mode=3,sheen=.89,centre=.221,gap=8.37,feather=23.),
 base.mod(base=.083,more=.297,flank=.66,lead=84.184,full=84.982,air=.126,tilt=.0,mode=1,sheen=.651,centre=.16,gap=4.6,feather=8.8)]
selected=[None]
def use(look):selected[0]=look
def strength(t,P):
 e=S(t,P.start,P.stop)
 a=S(t,P.lead,P.full)
 q=1.-S(t,85.158,P.retreat)
 return e,a,q
def gate(v,shader):
 p=sk.Paint(AntiAlias=True)
 p.setShader(shader);p.setBlendMode(sk.BlendMode.kDstIn)
 v.c.drawPaint(p)
def sweep_mask(v,t,P):
 angle=day.clock_phase(t)
 d=angle-P.gap
 if d>212:return
 distance=84.
 with v.at(.0,.0,1.,-distance):
  k=d+distance
  f0=max(8.,k-P.feather)
  f1=min(348.,k+P.feather*.279)
  mid=lerp(f0,f1,.5)
  # At the seam in the sweep mask the sea lies below the clip.
  cols=[WH,WH,WH,op(WH,.86),op(WH,.524),op(WH,.129),op(WH,0.),op(WH,0.)]
  steps=[.0,4.,f0,lerp(f0,f1,.22),mid,lerp(f0,f1,.78),f1,360.]
  gate(v,sk.GradientShader.MakeSweep(0.,0.,cols,[h/360. for h in steps]))
def catch(v,t,P):
 if not P or not P.start<t<P.retreat:return
 e,a,q=strength(t,P)
 if e*q<=.0001:return
 phase=photo.exposure(t-dawn.SNAP)
 r=431.+26.*S(phase,.083,1.822)
 # The final glass has the same magnification and optical axis as the print.
 sy=r/500.;line=-19.*sy
 angle=day.clock_phase(t)
 z=(P.base*e+P.more*a)*q
 tilt=P.tilt*(1.-S(t,83.92,84.943))
 def layer():
  v.c.saveLayer(sk.Rect.MakeLTRB(-407.,-407.,407.,407.),None)
 def disc(alpha):
  grade=S(t,84.41,85.23)
  p=sk.GradientShader.MakeRadial((.0,.0),408.,
     [op(WH,alpha*f)for f in (lerp(P.centre,.768,grade),lerp(.838,.986,grade),1.,1.,lerp(P.flank,.898,grade),.0)],
     [.0,.262,.411,.735,.944,1.])
  gate(v,p)
 with v.at():
  v.disc(.0,.0,405.)
  if P.air and a>.001:
   layer()
   wash(v,(.0,-351.),(.0,11.),[L,0xffc9e1f7,0xffffead5,0xffffd5a4],[.0,.416,.862,1.])
   disc(P.air*a*q)
   v.end()
  layer()
  with v.at(0.,tilt,1.):
   with v.at(-r,-r,sy):
    v.box(-8.,481.,1016.,540.,U)
    photo.breakers(v,phase)
  if P.mode==1 or P.mode==3:sweep_mask(v,t,P)
  if P.mode==2:
   k=S(t,P.start+.02,84.224)
   y=387.-500.*k
   gate(v,sk.GradientShader.MakeLinear([(0.,y-33.),(0.,y+41.)],[op(WH,.0),WH]))
  if P.mode==3:
   k=S(t,83.274,84.231)
   y=157.-236.*k
   gate(v,sk.GradientShader.MakeLinear([(0.,y-109.),(0.,y+113.)],[op(WH,.25),WH]))
  disc(z)
  v.end()
  if P.sheen:
   energy=P.sheen*q
   e1=S(angle,11.,154.)*(1.-S(t,84.776,85.298))
   e2=S(angle,79.,183.)*(1.-S(t,84.558,85.219))
   if e1>.001:
    pool(v,-148.,line+tilt+28.,212.,86.,0xffffd891,energy*e1*.439)
    pool(v,-140.,line+tilt-.4,213.,9.,C,energy*e1*.675)
   if e2>.001:
    pool(v,-169.,line+tilt+70.,68.,175.,0xfffff7dd,energy*e2*.579)
def begin(preset):
 original=watch.field
 def paint(v,t,L,k,level):
  catch(v,t,selected[0])
  original(v,t,L,k,level)
 watch.field=paint
 old=dawn.dial_layer
 def front(v,t,r):
  old(v,t,r)
  if 85.193<=t<85.471:catch(v,t,selected[0])
 dawn.dial_layer=front
 use(preset)
def install():begin(tests[1])
