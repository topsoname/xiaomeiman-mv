"""Fixed stars in the projection of the final drawing. The brightness
follows the vocal cue. At no point does a star relocate to meet the line."""
from starline import *
from indicate import keys
from canis import haze
from breezy import breath
from math import sqrt
HUSH=0xffb4cafa
# An ear tip is bright, the second point on a curve barely there.
POWER={0:.72,5:.57,11:.44,15:1.,19:.3,26:.62,30:.34,36:.687,
 43:1.,45:.451,48:1.,51:.31,55:.783,60:.35,63:.54,66:.0,73:1.,
 76:.314,81:.3,84:.476,91:.22,93:.296,97:.42,101:.875,107:.814,114:.47}
CURVES={'curl':(.145,.348),'tail':(.312,.536),'leg':(.613,.858),'shoulder':(.61,.816),
   'collar':(.594,.741),'bib':(.701,.763),'sing':(.708,.855),'near':(.453,.621)}
STRIDE=((.0,.242),(.145,.383),(.257,.543),(.349,.694),(.503,.834),(.678,.786),(.814,.603),(.937,.389),(1.,.243))
def bright_star(v,z,a,r,w,hue,c=1.,shimmer=.0):
 if a<=.001:return
 x,y=xy(z)
 if w>7.:
  haze(v,z,w*2.,hue,shimmer*.26*a)
  v.star(x,y,w,hue,a*.9,.0,1.176)
  v.star(x,y,w*.463,C,a,.0,1.136)
 v.dot(x,y,r,hue,a)
 if r>4.:v.dot(x,y,r*.57,C,a*.934)
def light(t,u):return S(u,t-.082,t+.023)
def play(v,u,z,g,eff,k,i,comp=1.):
 # eff controls the glow at the star that joins two lines.
 s=sin(u*(2.7+.19*(i%10))+i*51.2748)
 a=.53+.225*s
 new=light(g,u)
 flick=breath(u,g-.088,g+.006,g+.178)
 awake=breath(u,1.452+.041*(i%26),1.596+.041*(i%26),1.868+.041*(i%26))
 life=lerp(1.,comp,S(u,1.054,1.39))
 r=lerp(2.45,4.37+1.76*eff,new)+.496*s+.639*flick
 r*=k
 h=max(.0,eff*(16.91+10.2*flick+5.72*awake)+s*(.44+1.48*eff))*new
 hue=BEAD if i%6 in (0,1) else C
 bright_star(v,z,life*(a+(1.-a)*new),r,h*k,hue,1.,eff)
def segment(v,q,z,t0,t1,u,w,y,a=1.):
 if t1<t0:q,z,t0,t1=z,q,t1,t0
 # The neighbouring points first gleam, then the light bridges the gap.
 if u<t0-.071 or a<.002:return
 k=S(u,t0-.007,t1+.059)
 reach=S(u,t0-.065,t0+.017)
 h=breath(u,t0-.091,t1+.012,t1+.218)
 p=lerp(q,z,k)
 if abs(p-q)<.146:return
 v.line(*xy(q),*xy(p),mix(y,C,.146+.768*h),w*(.98+h*.109),a*(.91+.078*h)*reach)

@dataclass(frozen=True)
class Stitch:
 pattern:Pattern
 @cached_property
 def pts(self):return self.pattern.points[:-1]
 @cached_property
 def levels(self):
  p=self.pts
  d=abs(np.roll(p,-1)-p)
  width=np.minimum(d,np.roll(d,1))
  q=(np.cumsum(d)-d)/d.sum()
  ts=np.interp(q,[a for a,_ in STRIDE],[b for _,b in STRIDE])
  return [(t,.617+.383*sat((w-5.)/22.),POWER.get(i,0.))
     for i,(t,w)in enumerate(zip(ts,width))]
 @cached_property
 def starboard(self):
  path,eye,nose=self.pattern.curves
  return [(p,self.levels[j][0])for j,p in enumerate(self.pts)]+[(eye,.746),(nose,.718)]
 def part(self,v,u):
  # The drawn constellations in the curl, the collar and the raised
  # foreleg follow the seams between patches of coat.
  paths,eye,nose=self.pattern.curves
  f=1.-S(u,1.014,1.256)
  if f<=.004:return
  for i,(name,c)in enumerate(paths.items()):
   a,b=CURVES[name]
   if u<a-.12:continue
   cnt=len(c)
   for j,z in enumerate(c):
    t=lerp(a,b,j/(cnt-1))
    if j<cnt-1:
     h=min(.06,(b-a)/(cnt-1))
     segment(v,z,c[j+1],t,t+h,u,2.54,HUSH,f*.813)
    if name=='sing' and j==cnt-1:continue
    if name=='bib' and j==0:continue
    active=S(u,t-.082,t+.04)
    if active>.004:
     big=(name=='curl' and j==0)or(name=='bib' and j==1)
     bright_star(v,z,active*f,4.26+1.03*big,(21. if big else .0),BEAD if big else C,1.,.75)
  f=1.-S(u,1.116,1.284)
  a=S(u,.66,.803)*f
  bright_star(v,eye,a,6.35,20.+3.51*sin(19.*u),C,1.,.632)
  bright_star(v,nose,a*.974,4.2,0.,BEAD)
  m=self.pattern.model
  for i,(x,y) in enumerate(((-38.,-65.),(-14.,-84.),(13.,-81.),(34.,-61.),(.0,-39.))):
   q=S(u,.762+i*.016,.867+i*.016)*f
   z=m.view(m.foot.pad(x,y))
   bright_star(v,z,q*.955,3.97 if i!=4 else 4.8,12.93 if i==4 else 0.,BEAD if i==4 else C)
 def threads(self,v,u,width=1.):
  p=self.pts
  t=self.levels
  a=1.-S(u,1.029,1.398)
  if a>0.:
   for j,z in enumerate(p):
    segment(v,p[j-1],z,t[j-1][0],t[j][0],u,width*3.683,SNOW,a*.94)
  self.part(v,u)
 def beads(self,v,u):
  for j,z in enumerate(self.pts):
   t,k,val=self.levels[j]
   maintain=.067+.783*val
   if j in (55,60,45,51):maintain*=.14
   play(v,u,z,t,val,k,j,maintain)
 def silhouette(self,v,u,w=.63):
  if .538<u<1.51:
   a=S(u,.549,1.032)*(1.-S(u,1.31,1.511))
   self.pattern.model.silhouette(v,0xff395997,.0,a*w)
