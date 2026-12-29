"""An opening print seen in the glass. The lobes unfold around
five separate hinges. Their tips run a little late to the brass ring."""
from floret30 import *
from math import acos,degrees
@dataclass(frozen=True)
class Bloom:
 delay:float=.023
 pitch:float=19.
 lean:float=11.
 give:float=10.5
 rest:float=2.0
 speed:float=.73
 gleam:float=.82
 shade:float=.587
 ghost:float=.83
 turn:float=1.
 twist:float=7.
 rim:float=.83
tests={
 1:Bloom(),
 6:Bloom(.021,20.4,12.1,11.6,3.6,.749,.893,.637,.966,.984,6.3,.92),
 2:Bloom(.041,28.,14.,18.,6.7,.84,.92,.762,.61,1.,10.2,.951),
 3:Bloom(.014,-19.,-11.,7.1,2.,.65,.74,.44,.91,.965,6.,.618),
 4:Bloom(.044,-36.,11.,11.4,3.1,.77,.85,.5,.9,.875,3.1,.82),
 5:Bloom(.054,23.,19.,11.4,6.1,.65,.78,.477,.91,.958,6.4,.71),
}
def style_is_smooth(st):return st==tests[6]
def unfold(t,j,st):
 # At the first exposure the head reads as a red dot. Each new lobe
 # lifts out behind the button, catches the sun and finds the plate.
 m=(.81,1.8,1.37,.45,0.)[j]
 at=t-m*st.delay*ramp(t,.142,.52)
 ext=.47+.53*ramp(at,.01,st.speed)
 f=degrees(acos(ext))
 f*=1.-ramp(at,st.speed-.121,st.speed+.033)*.873 if style_is_smooth(st) else 1.
 s=pulse(at,.338,.684,1.328)
 h=st.give*s*(.844+.221*sin(2.2*j-1.7))
 a=st.rest*pulse(at,.815,1.126,1.631)
 swing=st.twist*pulse(at,.14,.495,.836)*(1.-.16*m)
 # In the full-face pose the petal centres and width must agree with
 # those on the pin in the last shot before the dissolve.
 return -f+h-a,swing
def drift(t,style):
 # A single bank, no loop of alternating tilts.
 attack=pulse(t,.142,.55,1.06)
 passby=pulse(t,.387,.917,1.513)
 brace=pulse(t,.991,1.316,1.677)
 return style.pitch*(attack-.406*brace),style.lean*(-.513*attack+passby)
def spin(t):return 42.*t+48.*ramp(t,.76,1.35)
def channels(u,angle,sink,style):
 pitch,lean=drift(u,style)
 wind=1.+(style.turn-1.)*pulse(u,.14,.78,1.677)
 turn=ry(lean)@rx(pitch)@rz(-spin(u)*wind)
 fade=ramp(u,.125,.313)*(1.-ramp(u,1.205,1.686))
 for j in range(5):
  fold,twist=unfold(u,j,style)
  basis=turn@rz(-72.*j)@rx(fold)@ry(twist)
  centre=basis[:,1]*.48
  axes=np.array([.3475,.53,.014+.108*fade])
  yield centre,basis,axes
 yield turn[:,2]*(.15*fade),turn,np.asarray([.224,.224,.116])
def matrices(u,angle,sink,style):
 m=np.tile(np.eye(4),(6,1,1))
 for j,(centre,basis,axes) in enumerate(channels(u,angle,sink,style)):
  m[j,:3,:3]=basis*axes[None,:]
  m[j,:3,3]=centre
 return m
def light(t):
 h=ramp(t,.106,1.496)
 v=np.array([-.88+.954*h,.431+.458*h,1.364])
 return v/np.linalg.norm(v)
