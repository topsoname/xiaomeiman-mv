"""Two answers on the same eyeline. The last sparkle
becomes the drop on the type. The real one stays in the eye until #75.
"""
from paper import *
from indicate import keys,xy,turn
from graphics import heads
from cmath import phase
AT=189.587
# Midpoint, spacing and slope of the two iris centres at the join.
# Measured in screen units with the head rig enabled (study/wink/marks).
PUPILS=((591.088+403.118j,199.828,-16.99939),(460.542+495.531j,212.394,-4.4134))

def dolly(t,b):
 c,l,theta=PUPILS[b]
 k=1.-S(t,AT,190.733) if b else S(t,188.423,AT)
 pos=lerp(c,594.+496.j,k)
 q=lerp(1.,205./l,k)*turn(k*(-10.20-theta))
 h=complex(23.*S(t,189.661,190.522),41.*S(t,189.591,190.47)) if b else 0.
 return pos-c*q+h,q

def girl(v,t,b):
 d,q=dolly(t,b)
 with v.at(*xy(d),abs(q),degrees(phase(q))):
  if b:
   p=res(t,AT,191.076)
   v.art('tear',532+20*p,1146,1109+59*p,.47,1,1.6-1.4*ease(p))
  else:
   from heliograph import brooch,CENTRE
   p=res(t,188.063,AT)
   with v.at(*xy(brooch(t)[0]-CENTRE)):
    v.art('peace',602+31*p,1146,1096+30*p,.50,1,-3+4*ease(p))

# Convert one tip of the star to the tip of a drop. The two cubic
# segments at the bottom meet at a horizontal tangent.
LIGHT=((0,-100),(12,-24,24,-12,100,0),(24,12,12,24,0,100),
      (-12,24,-24,12,-100,0),(-24,-12,-12,-24,0,-100))
BEAD=((0,-83),(8,-35,55,-1,55,31),(55,66,27.5,83.5,0,83.5),
      (-27.5,83.5,-55,66,-55,31),(-55,-1,-8,-35,0,-83))
def pin(v,t):
 r=.396*fly(t,188.483,.31,1.17)
 if r<1.e-5:return
 e=S(t,189.153,189.648)
 w=S(t,189.784,190.39)
 x=1223.+15.*e+526.*w
 y=728.-29.*e-9.*event(t,189.153,.479)
 # Roll the four points into line before the bead takes the weight.
 a=keys(t,((188.483,16.,114.),(189.164,68.,54.),(189.787,90.,0.)))
 m=S(t,190.268,190.491)
 turn0=keys(t,((190.293,0.,0.),(190.365,-8.,0.),(190.49,17.,0.),
               (190.645,-7.,0.),(190.79,2.7,0.),(190.932,-.84,0.),(191.077,0.,0.)))
 d=1.+.126*event(t,190.352,.265)-.038*event(t,190.577,.183)
 ink=mix(N,U,S(t,189.443,189.943))
 f=tuple(tuple(lerp(a,b,m) for a,b in zip(row,other))for row,other in zip(LIGHT,BEAD))
 if w>0.:v.line(1238.,699.,x,y,N,3.)
 with v.at(x,y,r/d,a-90.+turn0,r*d):
  with v.at(0.,m*83.):
   v.curve([*f,()],ink)
   if m>.04:
    v.oval(-22.,26.,12*m,24*m,C)
    v.dot(-18.,48.,4*m,C)

def lyric(v,t,b):
 if b:
  v.sing('both',1528,530,176,[U,N,N],'m900',1.05,3,6,how='rise',lead=(.164,.173,.178),amplitude=.68)
 else:
  h=1.-S(t,189.427,AT)
  v.sing('both',1517,521,179,[R,N,N],'m900',1.09,0,3,r=-8,how='hit',lead=(.096,.164,.172),a=h,amplitude=.771)
  if h>.03:heads(v,1486,344,124,R,-91,arrive(t,188.063,.25)*h,9*h)

def pose(v,t,b):
 from i_close import borderframe
 v.all(C)
 p=res(t,188.063,AT)
 q=res(t,AT,191.076)
 c=mix(P,0xFFFFE5AF,S(t,189.317,AT)) if not b else mix(0xFFD6E6F6,L,S(t,AT,189.826))
 v.dot(657.-8.*p-12.*ease(q),537.-p,429.+32.*p+8.*q,c)
 borderframe(v,7)
 girl(v,t,b)
 lyric(v,t,b)
 pin(v,t)
