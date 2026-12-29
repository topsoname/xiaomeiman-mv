"""Five articulated lobes seen at the greater distance of the second
contact. World coordinates are the same as in the portrait miniature.
Motion local to the pivot runs from port-side photograph to the crest."""
from floret30 import *
from dataclasses import replace
origin=173.39
start=-1.10
finish=2.50
touch=1.31
lift=1.452
idx=3
variants={
 0:Timbre(0.,0.,0.,0.,0.,0.,0.,0.,1,.0),
 1:Timbre(-27.,-8.7,6.1,-10.,.042,.845,1.,.0,1,.896),
 2:Timbre(38.,8.9,5.7,9.1,.05,.955,1.,.0,1,.974),
 3:Timbre(-47.3,-10.7,6.1,-14.,.048,.891,1.,.0,1,.951),
 4:Timbre(56.3,-17.6,8.7,-12.26,.047,.937,1.,.0,2,.97),
 5:Timbre(-41.,15.1,7.6,11.34,.044,.91,1.,.0,2,.964),
 6:Timbre(24.,-13.8,5.5,8.4,.026,.832,.46,.0,2,.86),
}
def air(t):return ramp(t,start,-.354)*(1.-ramp(t,2.061,finish))
def cascade(t,look):
 # A current up the inner limb carries the flower towards her hand.
 # Anticipate the push, show its full face then let it turn away.
 roll=hermite(t,((-1.10,0.,0.),(-.572,.391,0.),(.084,-.326,.0),
    (.686,.432,.0),(1.047,.0,-.92),(1.194,-.184,.0),(1.366,.121,.944),
    (1.472,.224,2.58),(1.796,1.,0.),(2.12,-.193,.0),(2.491,.0,.0)))
 nod=hermite(t,((-1.10,.0,.0),(-.412,.52,.0),(-.046,-.46,.0),
    (.571,.51,.0),(.829,-.177,.0),(1.279,-.421,.0),(1.419,.355,.0),
    (1.854,-.77,.0),(2.319,.29,.0),(2.445,.0,.0)))
 if look.ease==2:
  roll=hermite(t,((-1.10,.0,.0),(-.416,-.43,.0),(.38,.507,.0),
    (.945,-.291,.0),(1.293,.057,.0),(1.434,-.096,.0),
    (1.831,1.,.0),(2.153,.389,-2.32),(2.298,-.042,.0),(2.451,.0,.0)))
 return look.lean*roll,look.bow*nod
def channels(u,angle,sink,look):
 # sink is the fractional compression of petal IV.
 lean,pitch=cascade(u,look)
 turn=rz(-angle-216.)@ry(lean)@rx(pitch)@rz(216.)
 breath=air(u)
 for j in range(5):
  offset=min((j-idx)%5,(idx-j)%5)
  d=u-look.lag*offset
  lag=cascade(d,look)[0]-lean
  swing=pulse(d,1.256,1.395,1.511)-.348*pulse(d,1.413,1.574,1.842)
  pin=sink if j==idx else 0.
  flex=look.give*swing*(1.,.616,.212)[offset]
  fold=look.fold*breath*(.584+.373*sin(1.015*j+u*5.78))+lag*.244*breath
  twist=(.38*lag+look.fold*.372*sin(1.88*j-5.91*u))*breath
  basis=turn@rz(-72.*j)@rx(fold+flex)@ry(twist)
  s=1.-pin
  yield basis[:,1]*(.48*s),basis,np.array([.3475/s,.53*s,.122])
 yield turn[:,2]*(.082*breath),turn,np.array([.224,.224,.111])
def matrices(u,angle,sink,look):
 m=np.tile(np.eye(4),(6,1,1))
 for j,(centre,basis,axes) in enumerate(channels(u,angle,sink,look)):
  m[j,:3,:3]=basis*axes[None,:]
  m[j,:3,3]=centre
 return m
def light(t,x,y):
 s=ramp(t,-.1,.45)
 ax=960.-(22.+18.*t/3.03)*s
 ay=529.-(114.-28.*t/3.03)*s
 point=np.array([ax-x,-(ay-y),682.+137.*s])
 return point/np.linalg.norm(point)
