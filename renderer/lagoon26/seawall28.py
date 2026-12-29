"""On the quay, one walk from the reflection through the widening iris.
The wall slides past her at the exact speed of every planted pad.
"""
from paper import *
from noon9_stride import clearance
from softstop26 import e
import windward as scene,throughtrain as inlet,seawalk26 as cat,gait
from dataclasses import replace,dataclass
from relay import pool
@dataclass(frozen=True)
class Stone:
 sill:float=.741
 corner:float=.689
 space:float=.84
 dusk:float=.793
 fill:float=.907
 blush:float=.923
 twist:float=.774
 eye:float=.547
 rim:float=.677
mode=Stone()
def look(t):
 u=t-4.388
 watch=e(t,5.764,6.241,7.468)
 follow=.526*event(u,1.42,1.35)+.971*watch
 return follow,watch
def rig(t,u):
 x=657.+u*180.;ph=u*342./(232.*1.08)
 aim,watch=look(t)
 r=clearance(gait.pose(x,939.,1.08,ph,look=aim))
 r=replace(r,turn=r.turn-2.94*watch,head=(r.head[0]+2.11*watch,r.head[1]-.66*watch))
 return r,ph
def actor(v,x,y,r,phase):
 t=v.t
 # The ear and whiskers are there before the glass uncovers her.
 sun=S(t,4.122,4.833)*mode.blush
 eye=1.-max(mode.eye*e(t,4.327,4.439,4.547),e(t,5.401,5.48,5.593))
 gait.draw(v,r,phase,N,R,eye,face=lambda v0,op:cat.reply(v0,op,sun))
 cat.loose(v,r,phase,sun)
 return r
def path(v,u,light):
 m=mode
 x,y,rad=scene.loc(v.t)
 h=m.sill
 v.box(-6.,914.,1932.,51.,mix(C,0xffa7c8e6,h*.721))
 v.box(-6.,917.,1932.,3.6,C)
 v.line(-3.,921.,1923.,921.,N,2.39,h*.827)
 v.box(-6.,922.,1932.,49.,C)
 v.box(-6.,956.,1932.,145.,N)
 v.box(-6.,958.,1932.,6.87,0xff08193c,.0,m.dusk*.847)
 v.line(-1.,954.7,1921.,954.7,J,2.61,.51)
 # Walkplane, projecting the near edge beyond its footing. Vertical joints
 # in the wall answer the inclined grout lines in the top of the coping.
 for i in range(14):
  xx=(i*174.-162.*u)%2436.-230.
  if not -173.<xx<1940.:continue
  k=e(xx,x-270.,x+22.,x+300.)
  face=(xx-960.)/1920.
  lean=lerp(-14.,face*29.32,m.corner)
  begin=xx+5.+lean
  v.line(begin,920.,xx+5.,955.04,J,2.06,m.space)
  v.line(xx+5.,961.,xx+5.+50.*(1.-m.corner)+face*10.,1081.,L,2.27,.297*m.space)
  v.bar(xx-75.,960.774,157.,0.,0xff79a4da,1.56,m.rim*(.41+.39*k))
  v.line(xx+6.,954.88,xx+169.,954.88,P,3.14,k*light*.73)
def pad(v,r):
 x,y=r.origin
 v.oval(x+8.,939.,311.,11.34,U,.121)
 for p in r.paws:
  # The ellipse follows the actual sole in the step above, including the
  # half-frame around the pitch change. Unweighted feet lose their ink.
  a=S(p.lift,27.,.0)
  px,py=p.contact
  side=.746+.254*p.side
  v.oval(px+4.5,940.,43.-10.*a,7.83+1.93*a,N,.334*a*side)
  v.oval(px+5.2,939.93,28.-1.5*a,4.16,N,.29*a*a*side)
def sill(v,u):
 if not (3.833<v.t<7.779):return prev(v,u)
 r,phase=rig(v.t,u)
 light=.941*mode.fill
 path(v,u,light)
 pad(v,r)
 inlet.backlit(actor,v,*r.origin,r,phase)
def install():
 global prev
 if getattr(scene,'_sea28',False):return
 cat.install()
 scene._sea28=True
 prev=scene.sill;scene.sill=sill
