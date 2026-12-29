"""A folded spot opens. The black cat crosses just below the printed phrase.
All score and lettering data and the adjoining two edits remain the host's.
"""
from paper import *
import melody,pickup,bottlesong
import score6_cat as dash
import score6_wake as wake
import score6_fold as fold
from score6_words import Proof

A=101.137
B=104.414
Base=melody.Score
unroll=pickup.unspool
class Stage(Base):
 def __new__(cls,t):
  if not A<=t<B:return Base(t)
  return super().__new__(cls)
 def __init__(self,t):
  super().__init__(t)
  self.trail=wake.springs(self)
  self.adjust=wake.raised(t)
 def center(self,x):
  return super().center(x)-wake.lift(x,self.u,self.adjust)-wake.upper(self.t,x,self.adjust)
 def rail(self,x):
  y=super().rail(x)-wake.lift(x,self.u,self.adjust)
  for xx,mass in self.trail:y+=mass*exp(-((x-xx)/49.)**2)
  return y
 def lines(self,v):
  super().lines(wake.Threads(v))
  wake.lip(v,self)
 def lyric(self,v,i):
  super().lyric(Proof(v,self,i),i)
 def runner(self):return dash.sprint(self)
 def ink(self,v,r,q):dash.ink(v,r,q)
 def cat(self,v):
  r,q=self.runner()
  wake.ground(v,self,r,q)
  self.ink(v,r,q)

def open_sheet(v,m,n):
 if not isinstance(m,Stage) or m.t>=101.689:return unroll(v,m,n)
 unroll(fold.Opening(v,n),m,n)
 wake.lip(v,m)
def install():
 melody.Score=pickup.Score=bottlesong.Score=Stage
 pickup.unspool=open_sheet
 pickup.glint=fold.point
 pickup.note=fold.glide
