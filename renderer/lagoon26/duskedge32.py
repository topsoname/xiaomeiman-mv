"""The kitten is behind the dial lip and in front of the sea. The soft
crescent underneath the lip follows the light of the filmed enamel,
while the front silver inlay catches the edge towards the viewer."""
from waking32 import *
import waking32 as post
@dataclass(frozen=True)
class Cove(Take):
 cavity:float=.384
 size:float=19.5
 sunlit:float=.876
 rubber:int=0xff794444
 temperature:int=0xff395071
 travel:float=1.27
 front:float=0.
 ease_end:float=85.169
W=Cove(**vars(post.tests[7]))
tests=[None,post.tests[7],W,W.mod(cavity=.477,size=25.,temperature=0xff9b6256,sunlit=.4,travel=.89,front=.272),
 W.mod(cavity=.321,size=14.2,temperature=0xff262e5c,travel=.46,front=.47),
 W.mod(cavity=.477,size=18.4,temperature=0xff585578,travel=.82,front=.81,sunlit=.535),
 W.mod(cavity=.438,size=15.8,temperature=0xff616582,sunlit=.761,travel=.91,front=.56,ease_end=85.239)]
def veil(v,t,u,P):
 a=S(t,83.813,84.294)*(1.-S(t,84.932,P.ease_end))
 if a<.001:return
 r=radius(t,P)
 z=500./(431.+26.*S(u,.083,1.822))
 L=watch.lighting(min(t,85.154))
 # The recess falls under the lip. A broad ambient gradient darkens only
 # the first few pixels. The upper right corner sees a faint warm reflection.
 sh=P.travel*L['blade']
 spread=P.size
 w=P.cavity*a
 with v.at(500.,500.,z):
  with v.at():
   v.disc(.0,.0,r+.4)
   p=sk.Paint(AntiAlias=True)
   d=r+3.
   col=P.temperature
   p.setShader(sk.GradientShader.MakeRadial(xy(sh),d,
      [op(col,.0),op(col,w*.148),op(col,w*.418),op(col,w*.678),op(col,w*.925),op(col,w*.978)],
      [max(.05,(r-1.74*spread)/d),(r-1.04*spread)/d,(r-.45*spread)/d,(r-.14*spread)/d,r/d,1.]))
   v.c.drawCircle(.0,.0,r+1.,p)
   if P.front>.001:
    v.dot(.0,.0,r+.41,0xff43527a,P.front*a,3.81)
  a*=1.-S(t,84.73,84.924)
  if a<=.0001:return
  off=L['light']+180.
  arcwash(v,None,r+2.05,2.37,off+22.,369.,.0,WH,P.sunlit*a)
  arcwash(v,None,r+3.6,1.42,off+66.,233.,.0,0xffffc46c,.698*P.sunlit*a)
def begin(preset):
 post.begin(preset)
 expose=m.paint
 def behind(v,t,u,P):
  expose(v,t,u,P)
  if isinstance(P,Cove):veil(v,t,u,P)
 m.paint=behind
def install():begin(tests[6])
