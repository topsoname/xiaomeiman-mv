"""Two grips on the pleats. Follow each with the ticks of the facing tape.
The fitting rig owns the hands and hems; the lens receives their projection."""
from paper import *
import spool
import fitting as f
from stitch_stage import mount
A=117.311
B=119.266
class Ticks:
 def __init__(self,v):
  self.v=v
  self.gaze=[]
  bones=None
  for i,ts in enumerate(((117.325,117.606,117.907,118.249),
                         (117.837,118.138,118.545,119.165))):
   k=S(v.t,*ts[:2])*(1.-S(v.t,*ts[2:]))
   if k<.0001:self.gaze.append((.0,.0));continue
   if bones is None:bones=f.pose(v.t-spool.START-.03)
   xy_=f.project(bones[3+i][1]((f.LP,f.RP)[i]))
   p=complex(*xy_)*951./1536.+complex(960.-512.*951./1536.,1026.-951.)
   self.gaze.append((degrees(atan2(p.imag-537.,p.real-960.)),k))
 def __getattr__(self,k):return getattr(self.v,k)
 def line(self,x1,y1,x2,y2,ink,w):
  # The existing plate issues one line for each measured tick.
  focus,k=self.gaze[int(x2>960.)]
  if k>.0:
   angle=degrees(atan2(y2-537.,x2-960.))
   d=(angle-focus+180.)%360.-180.
   amt=k*exp(-(d/5.42)**2)
   if amt>.001:
    u=complex(x1-x2,y1-y2)
    n=10.7*amt*u/abs(u)
    x1+=n.real;y1+=n.imag;w+=2.73*amt
    ink=mix(ink,R,min(1.,1.44*amt))
  return self.v.line(x1,y1,x2,y2,ink,w)
def stage(v):
 t=v.t
 v.all(C)
 spool.first(v,t-spool.START)
 spool.plate(Ticks(v),t-spool.START,res(t,spool.START,spool.ZERO))
 spool.words(v)
 spool.girl(v)
def install():mount('fit',A,B,stage)
