"""Short waves over the two ears. The bangs keep their part across the front.
Positive S is the left temple as seen from the audience, negative the right.
"""
from turnaround import *
def mark(v,k,*commands,ink=P):
 v.curve([k,*commands,()],ink)
def ear(v,t,a,left):
 # Left and right temple stay on their original sides of the head.
 s=1 if left else -1
 b=s*a
 if b<=-49. or b>=122.:return
 side=S(b,-4.,84.)
 near=S(b,-44,9)
 hidden=S(b,90,117)
 key=lambda *x:function(x)(max(b,0))
 x=key(-95,-84,-66,-46,-15,28,65,88)-12*S(b,-2,-58)
 corset=S(b,-46.,-6.)
 concha=(.57+.46*S(b,0,37))*(1.-.8*hidden)*S(b,-22,6)
 with v.at(0,0,s,0,1):
  if concha>.03:
   with v.at(x-4,47,concha,-21,1.-.081*hidden):
    v.curve([(17,-18),(-1,-43,-31,-32,-24,-4),
         (-21,15,-2,33,19,16),(23,3),(17,-18)],B)
    v.curve([(17,-18),(-1,-43,-31,-32,-24,-4),
         (-21,15,-2,33,19,16)],P,3.15)
    mark(v,(-17,-3),(-18,-23,4,-26,8,-5),(1,-12,-8,-23,-17,-3))
    mark(v,(7,-10),(-5,-10,-5,9,3,9),(-7,14,-16,-6,7,-10))
    mark(v,(-8,0),(-1,1,0,7,11,11),(5,7,3,-3,-8,0))
  # The root sits above the ear. Accelerated fringe nearer the cheek.
  wind=sin(5.92*t-.71*s)*.58+sin(3.81*t+1.45*s)*.62-.71*event(t,1.145,.32)
  loose=.82+1.56*sin(7.54*t+.6*s)
  kx=(.82+.392*side)*(.19+.81*corset)*(1.-.8*hidden)*S(b,-49.,-28.)
  lead=12.5*wind*s
  with v.at(x-3,42,kx,0,1):
   mark(v,(-40,-82),(-22,-136,19,-145,62,-133),
       (12,-115,22,-65,26,-52),(18,-75,22,-84,14,-87),
       (12,-46,37,-39,51,-38),(33,-36,22,-46,18,-50),
       (11,-34,41,-20,42,-6),(30,-20,15,-25,7,-45),
       (11,-6,-21,-31,-27,-14),(-55,-47))
   mark(v,(-5,-93),(2,-32,4,-21,13,4),(16,14,12,23,20,29),
      (3,24,3,-9,-12,-23),(-15,-36,-21,-65,-5,-93))
   mark(v,(-13,-97),(-29,-45,-17,-30,-31,-1),(-15,-18,-17,-54,-13,-97),ink=B)
   mark(v,(7,-110),(-4,-72,8,-57,14,-46),(5,-69,11,-86,7,-110),ink=B)
   # A long arc and one fine secondary line travel at different rates.
   curl=S(b,-23,21)*(1.-.33*side)
   spread=lerp(26.,56.,curl)
   n=spread+lead
   high=47.+wind*7.
   mark(v,(5,-73),(3,3,n-4,-3,n,high),
      (n+7,14,16,1,11,-24),(7,-37,6,-56,5,-73))
   mark(v,(5,-35),(12,13,n+17+loose,4,n+25,35+loose),
       (n+21,19+loose,n+4,6,n-4,7),(22,-1,11,-21,5,-35))
   mark(v,(8,-33),(11,11,n-8,34+lead,n-21,21+lead),
       (n,46+lead,13,5,8,-33))
   mark(v,(20,2),(30,16,n+lead*.25,28,n-1,49+lead),
       (n+3,33,n-2,21,20,2))
   mark(v,(7,-53),(4,-24,9,7,28,12),(10,7,9,-20,7,-53),ink=B)
   mark(v,(-11,-52),(-22,-38,-42,-21,-56,-23),
        (-22,-25,-20,-34,-11,-52),ink=B)
def fringe(v,t,a):
 # Centre part rolls across the crown, never mirrors.
 b=abs(a)
 scale=(1.-.425*S(b,21,92))*(1.-.53*S(b,91,129))
 peak=(95*sin(radians(a*.879))-12*cos(radians(a)))*(1.-.57*S(b,103,128))
 # Keep the surface between the part and the scalp.
 bank=.956-.079*S(b,23,46)-.217*S(b,51,113)
 tail=sin(t*4.817-.4)*6.3-3.25*sin(t*7.54-1.8)
 follow=sin(t*5.231+.183)*8.6+1.7*cos(3.1*t)
 tilt=.064*a
 if b>54:
  with v.at((1 if a>0 else -1)*12.,-87.,(1 if a>0 else -1)*S(b,54,99),0.,S(b,54,99)):
   mark(v,(-30,-1),(-1,-62,56,-36,77,28),(53,-3,34,15,4,5),(-14,-1,-30,-1))
 with v.at(peak,-114.+19*S(b,99,125),scale,tilt,bank):
  # Divide the hair just above the left eyebrow. Small islands of sky cut
  # into the larger band without breaking its contour.
  mark(v,(-107,100),(-114,21,-31,-37,16,-20),
       (73,-19,117,35,116,97),
       (94,74,92,35,41,49),(19,24,-67,11,-86,80),
       (-85,65,-88,61,-86,51),(-97,65,-106,86,-107,100))
  mark(v,(-20,3),(-55,38,-20,87,-14+tail,122),
       (-37+tail,97,-55,64,-50,54),(-69,81,-73,90,-75+tail,128),
       (-82,103,-80,71,-63,42),(-54,26,-38,9,-20,3))
  mark(v,(-34,11),(-17,69,2+tail,83,39+tail,98),
       (16+tail,98,2,87,-11,81),
       (-3,100,9+tail,107,21+tail,111),
       (0+tail,111,-34,78,-34,11))
  mark(v,(-21,29),(-10,72,24+follow,80,16+follow,116),
       (43+follow,78,-7,70,-21,29))
  mark(v,(3,18),(21,41,53,58,45+tail,99),
       (58+tail,77,48,60,42,47),
       (60,64,65+follow,77,58+follow,94),
       (78+follow,74,53,43,36,31),(16,6,3,18))
  mark(v,(37,21),(73,63,77,90,111+tail,81),
       (91,79,100,66,64,38),(46,24,37,21))
  mark(v,(-54,5),(-75,54,-79,79,-75+tail,101),
       (-69,74,-66,36,-54,5),ink=B)
  mark(v,(-29,12),(-24,28,-18,35,3,44),(-12,40,-25,36,-29,12),ink=B)
  mark(v,(-20,44),(-12,68,14,82,28,83),(6,74,-10,59,-20,44),ink=B)
  mark(v,(15,16),(43,27,63,50,71,60),(59,39,56,26,15,16),ink=B)
  mark(v,(-41,25),(-36,65,-46,91,-18+tail,126),(-38+tail,92,-21,62,-41,25))
  mark(v,(-31,-5),(-13,-13,12,-15,34,7),(10,-8,-12,-5,-31,-5),ink=B)
