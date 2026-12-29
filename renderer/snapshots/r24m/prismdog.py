"""A single view across the end of the sustained note, the constellation and
the next two lines. Three timing studies share the exact same exposure sheet."""
from sidereal import Sky,Setup,Pattern,Stitch
from indicate import xy,turn,keys
from dataclasses import dataclass,replace
from functools import cached_property
from laurel import *
import moonbranch as tree
from acting_curves import Curve as K
import forthestar as stream
from starchoir import words

@dataclass(frozen=True)
class Stage(Sky):
 @cached_property
 def bear(self):return Stitch(Pattern(self.base,2.977*self.base.size))

@dataclass(frozen=True)
class Performance:
 size:float=.79
 left:float=74.
 ceiling:float=-11.
 early:float=140.984
 shape:float=141.97
 colour:float=142.19
 settle:float=142.819
 first:float=140.287
 rise:float=143.429
 height:float=144.326
 low:float=347.
 dark:float=.843
 fade:float=143.39
 gone:float=144.044
 ordinal:int=0
 @cached_property
 def sky(self):
  s=self.size
  return Stage(Setup(0,age=2.268,reach=2.086,pen=.81*(.431+.569*s),size=s,
         x=self.left-3*s-(1-s)*505.,y=self.ceiling-(1-s)*538.))
 def chart(self,t):
  return keys(t,((self.early-.56,-.368,.61),(self.early,.116,.854),
      (self.shape,.933,.291),(self.colour,1.034,.61),(self.settle,1.516,.854),
      (144.4,3.171,1.)))
 def body(self,v,t):
  a=self.sky
  u=self.chart(t)
  if u<1.521:a.bear.silhouette(v,u)
  if t>self.colour:
   k=lerp(.899,1.555,res(t,self.colour,self.settle))
   if k<1.532:a.paint_light(v,k)
   else:v.c.drawPicture(a.rendering)
  a.bear.threads(v,u)
  a.bear.beads(v,u)
 def puppy(self,v,t):
  if t>=self.gone:return
  if t<=self.fade:self.body(v,t);return
  # As the focus falls, the lower half of the picture goes
  # back to sky first. No shift, zoom or tilt of the dog.
  bounds=sk.Rect.MakeLTRB(.0,.0,1007.,1023.)
  if t>self.fade:
   u=res(t,self.fade,self.gone)
   v.c.saveLayer(bounds,None)
   self.body(v,t)
   p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
   tip=lerp(1024.,-813.,u)
   p.setShader(sk.GradientShader.MakeLinear([(.0,tip),(.0,tip+812.)],
      [0xffffffff,0xd6ffffff,0x27ffffff,0x00ffffff],[.0,.261,.756,1.]))
   v.c.drawRect(bounds,p)
   v.end()

PLAYS=(
 # A. Start the shower much earlier. Delay the leaves until the bark.
 Performance(.938,32.,-20.,140.94,141.874,142.254,142.908,143.067,143.457,144.237,454.,.551,143.458,144.004,0),
 # B. Give the low blue bough its own time and space. Hold the sky.
 Performance(.729,70.,-7.,141.003,141.968,142.276,142.977,140.417,143.423,144.142,269.,.984,143.571,144.193,1),
 # C. A held composition. Let the light cross it in stages.
 Performance())
def colour(a,b,k):
 return Enamel(*(mix(getattr(a,n),getattr(b,n),k) for n in
    ('face','dark','vein','light','eye','cheek','tongue')),blush_gap=9.,vein_inset=8.6)
FINAL=PLAYS[-1]
LOW=Enamel(0xff294683,0xff1e3a73,0xff4465a9,0xff4062a9,0xff1b3060,0xff284579,0xff284579)
BUD=Enamel(0xff678cd6,0xff4466ab,0xfff5eece,0xffbbdbff,0xff1d3a6d,0xfffc9773,0xfff1785a)
PEARL=Enamel(0xffffeabc,0xfff0bc74,0xffff9457,C,N,0xffff7950,0xfff46742)
def dye(q,t,j):
 a=S(t,143.389+j*.083,143.961+j*.138)
 b=S(t,143.809+j*.169,144.209+j*.213)
 c=S(t,144.093,144.425)
 if b==.0:q.col=colour(LOW,BUD,a)
 elif j:q.col=colour(BUD,q.col,b)
 else:q.col=colour(colour(BUD,PEARL,b),q.col,c)
 return a,b
def canopy(v,t,m,study=False):
 if t<=m.first:return
 k=S(t,m.first,m.first+.781)*lerp(m.dark,1.,S(t,m.rise,m.height))
 y=m.low*(1.-S(t,m.rise,m.height))
 with v.at(.0,y):
  if k<.999:v.c.saveLayerAlpha(None,round(k*255.))
  tree.cluster(v,t)
  for j in (0,1):
   q=tree.sprig(t,j)
   a,b=dye(q,t,j)
   # A backlit leaf that rolls into the light only has a vein at first.
   face=S(t,143.698+j*.091,144.07+j*.154)
   veins=S(t,143.343+j*.026,143.682+j*.03)
   if veins<1.:
    tree.paint(v,tree.Pose(**{**vars(q),"mood":None}))
    if veins<.001:continue
   if face>=1.:
    tree.paint(v,q)
    continue
   with v.at(*xy(q.p),q.sz,q.th,q.sz*q.yaw):
    if veins<1.:v.c.saveLayerAlpha(None,round(veins*255.))
    ornament(v,q.col,q.arc,q.flex)
    if veins<1.:v.end()
    if face>.0:
     with v.at(225.,-24.-2.8*q.flex,.943,-q.th*.781,1.035):
      v.c.saveLayerAlpha(None,round(face*255.))
      expression(v,q.col,*q.mood)
      v.end()
   stalk(v,q.pivot,q.p+turn(q.th)*8.*q.sz,q.col.face,14.3*q.sz,7.9*q.sz,22.7)
  tree.spine(v,t)
  if k<.999:v.end()
def stage(v,m=FINAL,meteors=True,subtitles=True,moon=True):
 t=v.t
 m.sky.draw_sky(v,t-141.266,moon)
 if meteors:stream.rain(v,t)
 m.puppy(v,t)
 canopy(v,t,m)
 if m is FINAL:stream.air(v,t)
 if meteors:stream.wish(v,t)
 if t>=stream.IMPACT:
  import stardrift
  stardrift.gold(v)
 if not subtitles:return
 if t<144.033:words(v,t-141.266)
 if t>143.588:tree.lyrics(v,t)

def diskpath():
 # Angles at the four junctions of the crescent. Match each tangent of
 # the circular disc to the arc at full moon, including the two horns.
 angles=(-133.777,-171.432,-210.867,-340.241,-493.777)
 out=[100.*turn(angles[0])]
 for a,b in zip(angles,angles[1:]):
  k=(4./3.)*np.tan(radians(b-a)*.25)
  out.extend([100.*turn(a)*(1.+1j*k),100.*turn(b)*(1.-1j*k),100.*turn(b)])
 return out
ROUND=diskpath()
HORN=[-69.-72.j,14.-81.j,65.-3.j,27.+50.j,-0.+87.j,-41.+93.j,-87.+52.j,
       -49.+144.j,80.+124.j,103.+37.j,132.-67.j,20.-142.j,-69.-72.j]
def wane(v,p):
 from nightreader import MOON
 t=v.t
 h=S(t,139.88,141.126)
 z=lerp(962.+461.j+399.*turn(267.+6.*p),MOON,h)
 g=S(t,140.095,141.131)
 pts=[lerp(x,y,g) for x,y in zip(ROUND,HORN)]
 stream.haze(v,z,148.,P,.142*h)
 with v.at(*xy(z),lerp(.32,.58,h),-14.):
  v.curve([xy(pts[0])]+[stamp(*pts[i:i+3])for i in (1,4,7,10)]+[()],P)
