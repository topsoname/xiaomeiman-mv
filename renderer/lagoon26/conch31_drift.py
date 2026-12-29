"""The printed pair remains on the advancing pale field for an extra beat.
Install after earlytext28 on Rainletter01. All layouts use the existing cue.
The leading pair has gone before the first navy circle starts, at 106.207.
"""
import stitch_tide as tide
import earlytext28
from paper import S,N

_base=tide.label

# Thresholds relative to second 106. The final pair clears before the next
# sung word. Both pairs ride the same gentle dilation and retain their gap.
def label(v):
 u=v.t-106.
 if u<.145 or u>=.277:return _base(v)
 if u>=.254:return
 lean=S(u,.145,.247)
 with v.at(448.,588.+6.*lean,1.-.041*lean):
  v.c.translate(-448.,-588.)
  if u<.216:
   with tide.fade(v,1.-S(u,.153,.216)):
    v.sing('collect',376,398,178,N,'m900',1.17,0,2,r=-3,how='bloom')
  for i,a,b in ((2,.153,.206),(4,.201,.254)):
   if u>=b:continue
   x=492.+(i-3)*151.*1.14
   with tide.fade(v,1.-S(u,a,b)):
    v.sing('collect',x,633.,151,[N,tide.COLOR],'m900',1.14,i,i+2,
           how='hit',lead=earlytext28.cue.drop[i-2:i],amplitude=.77)

def install():
 tide.label=label
