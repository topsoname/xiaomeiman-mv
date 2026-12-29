"""Countermovement between the advancing lens barrel and the opening view.
Focus passes from the fingers to the water in a single direction."""
from paper import *
import enamel as en
import diopter as ref
import sunfinder as s
import shutter,silhouette
from indicate import xy
from relay import tint,pool
MODE=0
MARK=15.097
TEND=16.095
def sizes(t,base):
 pct=ref.run(t,14.867,16.067,.265)
 zoom=(1.632,1.453,1.88)[MODE]
 case=base*exp(ref.log(zoom)*pct)
 # The sun and the horizon are on the farthest plane. The inner
 # bezel continues on the near side of the moving foreplane.
 u=res(t,MARK,16.076)
 w=.721*sc(u)**1.21+.279*S(u,.083,.765)
 front=lerp(case,1134.,w)
 d=S(t,14.971,15.974)
 far=lerp(base/s.SIGHT,1.,d)
 return front,case,far,d
def rim(v,t,edge,r):
 k=S(t,MARK,15.214)
 near=1.-S(t,15.583,15.972)
 if k*near<.007:return
 a=k*near
 f=S(t,15.112,15.489)
 # Allow the field to open inside the metal seat, past the engraved
 # ring and into its reflected light, with no extra snapping circle.
 w=lerp(13.,20.,f)
 v.dot(.0,.0,edge+.66*w,SHELL,a*lerp(.79,.94,f),w*1.45)
 v.dot(.0,.0,edge+.671*w,mix(L,0xffffe8b7,f),a*lerp(.43,.88,f),lerp(2.7,4.8,f))
 v.arc(.0,.0,edge+.83*w,-71.+38.*f,29.,P,3.45,a*.763)
 v.dot(.0,.0,edge+1.49,WH,.691*a,2.57)
SHELL=0xff223763
def glint(v,q):
 if v.t>=MARK:return
 ref.glint(v,q)
def slide(v):
 t=v.t
 if t<14.842 or t>=TEND:return ref.slide(v)
 p=s.Pose(t);q=p.q
 baseline=p.k*s.lens.scale(q)
 front,case,far,d=sizes(t,baseline)
 centre=p.focus
 x=centre.real;y=lerp(centre.imag,540.,d)
 if front<1104.:
  blur=11.*S(t,15.042,15.585)+25.*S(t,15.407,15.878)
  if blur>.11:
   out=sk.Paint(pm(WH))
   out.setImageFilter(sk.ImageFilters.Blur(blur,blur,sk.TileMode.kClamp))
   v.c.saveLayer(None,out)
  with v.at(x,y,case/baseline):
   v.c.translate(-centre.real,-centre.imag)
   v.all(U);v.dot(*p.orb,C)
   with v.at(*xy(p.h),p.k):
    s.lens.sunhands.act(v,q)
    s.lens.glass(v,q)
   s.marks(v,p)
  if blur>.11:v.end()
  if t>15.129:v.all(0xff3d6192,.238*S(t,15.129,15.846))
 if t>=MARK:
  with v.at(x,y):
   en.landscape(v,t,front,far,d,baseline)
   rim(v,t,front,case)
def shutter_angle(t):
 if 14.813<=t<15.184:return 5,.356
 if 15.184<=t<15.44:return 7,.39
 if 15.44<=t<15.915:return 7,.303
 if 15.915<=t<16.095:return 3,.223
 return ref.default_angle(t)
def install():
 global MODE
 MODE=int(os.environ.get('OPTICAL','0'))
 if getattr(s,'_near',False):return
 silhouette.install();en.install()
 s._near=True
 ref.surfaces=sizes
 s.opening=slide;s.glass=glint
 shutter.samples=shutter_angle
