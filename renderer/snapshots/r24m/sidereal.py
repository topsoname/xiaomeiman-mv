"""A fixed star chart and its coloured picture coincide throughout."""
from nightreader import Plate,Dust
from indicate import keys
from stitchsky import *
@dataclass(frozen=True)
class Sky(Plate):
 mist:Dust=Dust(rate=.874,air=.776,diameter=.976,near=.69,slope=.773)
 @cached_property
 def bear(self):return Stitch(Pattern(self.base,2.977))
 @cached_property
 def marks(self):return self.bear.starboard
 @cached_property
 def grains(self):return ()
 def form(self,v,u):
  self.bear.silhouette(v,reading(u))
  if u<1.085:return
  k=(u-1.109)*1.31+.917
  if k<1.532:
   self.paint_light(v,k)
  else:v.c.drawPicture(self.rendering)
  show=S(k,1.142,1.485)
  if show>.0:
   for z,r,phase in self.clean:
    v.dot(*xy(z),r*.86,C,(.42+.16*sin(u*3.1+phase))*show)
 def see(self,v,u):
  self.draw_sky(v,u)
  self.form(v,u)
  self.bear.threads(v,reading(u))
  self.bear.beads(v,reading(u))

def reading(u):
 return keys(u,((-.218,-.236,1.),(.188,.232,1.278),(.626,.77,1.14),
     (.758,.923,.82),(.961,.992,.16),(1.126,1.04,.6),(1.316,1.204,1.47),
     (1.476,1.471,1.21),(2.65,2.65,1.)))
PLATE=Sky(Setup(0,age=2.268,reach=2.086,pen=.811))
def sing(v,u):
 from forthestar import rain,air,wish
 from starchoir import words
 # All the falling stars except the one which lands on the branch
 # stay behind the dog, its drawing and the vocals.
 m=PLATE
 m.draw_sky(v,u)
 t=BEGIN+u
 if u>1.9:rain(v,t)
 m.form(v,u)
 m.bear.threads(v,reading(u))
 m.bear.beads(v,reading(u))
 if u>1.9:
  air(v,t)
  wish(v,t)
 words(v,u)
