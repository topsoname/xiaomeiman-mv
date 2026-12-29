"""Day one: extend the lens board, let the two winding dials clear the
front, then present a single red button just before the kitten can see it.
The deck locks to the original Lantern02 world space. Z is up.
"""
from dataclasses import dataclass,replace
import math
from softstop26 import S,e
@dataclass(frozen=True)
class Make:
 cock:float=2.112
 span:float=.234
 hold:float=.069
 overshoot:float=.0
 wind:float=2.155
 full:float=.184
 wlag:float=.017
 base:float=-.049
 stroke:float=2.161
 step:float=.0
 latch:float=.009
 tip:float=.0
 window:float=1.
 turn:float=.0
 snap:float=0.
 def new(self,**k):return replace(self,**k)
A=Make()
def shell(t):
 return 134.+190.*S(t,1.717,2.287),99.+91.5*S(t,1.774,2.227)
def run(t,beg,length,lag=.03):
 x=S(t,beg,beg+length)
 # One damped return to a mechanical stop.
 q=e(t,beg+length*.614,beg+length-lag*.36,beg+length+.094)
 return x,q
def pose(t,m):
 w,h=shell(t)
 ride,k=run(t,m.cock,m.span,m.latch)
 pop,_=run(t,m.cock+m.base,m.span*.845,.0)
 z0=h-12.311+(15.5+12.311)*pop
 z1=z0+23.4*ride+m.overshoot*k
 result=[w,h,z0,z1]
 for j in range(2):
  b=m.wind+j*m.wlag
  rise,hint=run(t,b,m.full)
  top=h-19.+39.5*rise+m.tip*hint
  result.extend([top,(1.-rise)*m.turn])
 return result
tests=[None,
 A.new(cock=2.133,span=.206,wind=2.038,full=.248,wlag=.042,base=-.073,turn=24.,window=1.,tip=.256,overshoot=1.),
 A.new(cock=2.102,span=.23,wind=2.049,full=.215,wlag=.046,base=-.051,turn=-14.,window=.782,tip=.787,overshoot=1.8),
 A.new(cock=2.107,span=.216,wind=2.032,full=.226,wlag=.073,base=-.047,turn=-17.,window=.907,tip=.591,overshoot=1.333),
 A.new(cock=2.131,span=.19,wind=2.076,full=.202,wlag=.023,base=-.075,turn=16.,window=.824,tip=.241,overshoot=2.88),
 A.new(cock=2.114,span=.195,wind=2.06,full=.203,wlag=-.027,base=-.067,turn=15.78,window=.864,tip=.754,overshoot=1.87),
 A.new(cock=2.14,span=.205,wind=2.042,full=.186,wlag=.044,base=-.085,turn=23.,window=.66,tip=.3,overshoot=.67),
 A.new(cock=2.142,span=.208,wind=2.054,full=.241,wlag=-.044,base=-.081,turn=-19.,window=.87,tip=.426,overshoot=1.186),
 A.new(cock=2.165,span=.184,wind=2.03,full=.253,wlag=-.035,base=-.09,turn=17.32,window=.864,tip=.216,overshoot=1.35),
 A.new(cock=2.137,span=.207,wind=2.052,full=.23,wlag=-.038,base=-.073,turn=11.4,window=.88,tip=.28,overshoot=1.371)]
def printdata(k):
 m=tests[k]
 return [[f]+pose(f/240.,m) for f in range(412,607)]
