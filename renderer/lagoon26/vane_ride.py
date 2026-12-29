"""A side-saddle contact pass. Model-space distances stay constant.
Project the moving ankles onto the same plane as their painted heels.
"""
from paper import *
from vane_flight import BEGIN,LAST,push,rise
from relay import pool
import rideleg
LC=0xff8db5de
SKY=0xff5574ac
def swing(u):
 pair=[]
 for side in (-1,1):
  s,bend,toe,yaw=rideleg.phase(side,u)
  # She lifts her heels just after the whale rises. The near ankle
  # comes back through neutral a little later than its partner.
  def wave(t):return push(t,.007,.491,1.099)+push(t,1.242,1.774,2.368)
  t=u-(.047 if side>0 else 0.)
  w=rise(u)
  if s<0:
   bend+=w*(.813+2.89*wave(t))
   toe+=w*(.612+1.21*wave(t-.072))
  else:
   bend-=w*(.471+.944*wave(t))
   toe-=w*(.431+1.39*wave(t-.079))
  pair.append(rideleg.leg(s,bend,toe,yaw))
 return pair
class Pair(list):
 def __init__(self,legs):
  super().__init__(legs)
  self.print=rideleg.studio().image(rideleg.cast(self),1.34,rideleg.WINDOW,rideleg.CAM)
 def paint(self,v,paint=None):
  v.c.drawImageRect(self.print,rect4(*rideleg.WINDOW),sampler('best'),paint)
 def reflection(self,v,t,k):
  # Over the rounded flank, the shade trails further from the sole
  # than from the knee. Draw the same contour that the depth pass saw.
  for factor,col,density in ((1.,0xff79a9d5,.151),(.749,0xff7aa6ce,.074)):
   with v.at(8.8*factor,861.+5.1*factor,1.,0.,1.+.052*factor):
    v.c.skew((.043+.0131*sin(t*2.31))*factor,0.)
    v.c.translate(0.,-861.)
    paint=sk.Paint(AntiAlias=True,ColorFilter=sk.ColorFilters.Blend(col,sk.BlendMode.kSrcIn))
    paint.setAlphaf(density*k)
    self.paint(v,paint)
def weight(v,q,u,pair):
 k=rise(u)
 x,y,r,s=rideleg.place(q,u)
 with v.at():
  v.clipshape(q.outline)
  with v.at(x,y,s,r):
   # A curved ledge under the pleats, with a narrow indigo contact at its centre.
   v.oval(-97.,57.,565.,80.,q.mid,.57-.102*k)
   v.oval(-126.,43.,467.,76.,q.ink,.12)
   if k<.001:return
   v.c.translate(-638,-852)
   pair.reflection(v,u,k)
   v.curve([(198.,885.),(359.,859.,574.,862.,738.,911.),
           (788.,926.,794.,947.,705.,953.),
           (646.,956.,641.,989.,600.,1000.),
           (539.,1015.,471.,994.,439.,985.),
           (353.,963.,264.,936.,198.,885.),()],LC,a=.31*k)
   v.curve([(251.,886.),(363.,864.,618.,881.,728.,925.),
           (679.,937.,646.,958.,615.,973.),
           (564.,998.,511.,979.,464.,974.),
           (393.,963.,276.,912.,251.,886.),()],SKY,a=.354*k)
   pool(v,528.,924.,223.,85.,N,.205*k)
def install():
 if getattr(rideleg,'_vane_swing',False):return
 rideleg._vane_swing=True
 prev=rideleg.sit
 normal=rideleg.show
 def sit(v,q,u):
  if not BEGIN<v.t<LAST:return prev(v,q,u)
  legs=Pair(swing(u))
  weight(v,q,u,legs)
  with v.at(*rider(q,u)):
   v.c.translate(-638.,-852.)
   rideleg.compose(v,legs)
 def rider(q,u):
  x,y,r,s=rideleg.place(q,u)
  return x,y,s,r
 def show(v,legs,*args,**kw):
  if not isinstance(legs,Pair):return normal(v,legs,*args,**kw)
  edge=sk.Paint(AntiAlias=True,ColorFilter=sk.ColorFilters.Blend(0xff152544,sk.BlendMode.kSrcIn))
  with v.at(.33,1.65):legs.paint(v,edge)
  legs.paint(v)
 rideleg.show=show
 rideleg.sit=sit
