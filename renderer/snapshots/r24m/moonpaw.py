"""The sleeping cat rests on its chin and tucked paw. Only the free wrist swings."""
from paper import *
import cradlemotion as k
FUR=0xfffef3e4
def xy(z):return z.real,z.imag
def arm(v,m):
 # Creases, pad and wrist share the endpoint, including the fall-off in the fur.
 def hand(x,y):return xy(m.wrist+(complex(x,y)-k.WRIST)*k.turn(m.lower))
 def fore(x,y):return xy(m.wrist+(complex(x,y)-k.WRIST)*k.turn(m.upper))
 left=[(579.7,772.5),(561.5,799.,*hand(541,846),*hand(536,881))]
 bottom=[(*hand(530.5,915),*hand(538,946),*hand(569,948)),
         (*hand(585,955.2),*hand(599,951),*hand(608,941)),
         (*hand(631,943),*hand(647.2,914),*hand(651.4,877))]
 right=[(*hand(658.2,817),687.5,792.,724.5,772.5)]
 v.curve(left+bottom+right+[()],FUR)
 v.curve(left+bottom+right,N,8.49)
 for x,y,s,t in ((569,948,565,897),(608,941,602,897)):
  v.curve([hand(x-5,y+1),(*hand(s-7,t+33),*hand(s-4,t+7),*hand(s,t)),
           (*hand(s-1,t+16),*hand(x-5,y-9),*hand(x+5,y)),()],N)
def crop():
 return shape((563,775),(751,775),(739,810),(702,873),(714,1008),(433,1008),(490,818),(563,785),())
def kit(v,m):
 with v.at(k.CAT.real,k.CAT.imag,k.SCALE,6.):
  v.c.translate(*xy(-k.BASE))
  with v.at():
   v.clipshape(crop(),True)
   v.art('mooncat',0,0,1024,0,0)
  arm(v,m)
def wire(v,m,bead,a,look=0):
 # Draw beneath the hand. Warm thread over the illuminated moon, warm white
 # under its lower edge. The hand covers the first few px of the thread.
 u=k.ribbon(a)
 x=m.anchor-8.*u
 y=bead-34.*u
 if look==0:
  v.line(*xy(x),*xy(y),C,2.68)
  with v.at():
   v.disc(*xy(m.hub),371.)
   v.line(*xy(x),*xy(y),R,3.5)
 elif look==1:
  v.line(*xy(x),*xy(y),R,3.65)
 elif look==2:
  v.line(*xy(x),*xy(y),N,3.4)
  with v.at():
   v.disc(*xy(m.hub),371.,True)
   v.line(*xy(x),*xy(y),P,3.4)
 if look!=3:
  v.dot(*xy(bead-u*58.),5.4,R)
  v.dot(*xy(bead-u*58.),2.55,C)
def lantern(v,bead,a,r=45.):
 v.star(*xy(bead),r,P,1.,-degrees(a),1.108)
 v.star(*xy(bead),.331*r,C,1.,-degrees(a),1.108)
