"""Look up from the arm, dip a chin into the forepaws and stay there.
The chain, bob, dial, moon and the contact pad share their original pivot.
A pose study in the kitten's own painted coordinates.
"""
from math import sin,cos,pi
from paper import S,event,sat,lerp,mix,N,shape
import moonpendant as cradle
import sleepingpaw as cat
from functools import wraps
plans={
 # Position of the chin relative to the tie. Head pitch in the local moon.
 'A':(-41.,13.,-23.,.23,.0),
 'B':(-44.,13.,-32.,.53,.0),
 'C':(-29.,31.,-28.,.56,.0),
 'D':(-12.,16.,-32.,.9,.0),
 'E':(-11.,24.,-37.,1.24,.0),
 'F':(-18.,30.,-41.,1.42,.0),
 'G':(19.,21.,-24.,1.13,.543),
 'H':(17.,19.,-32.,1.26,.785),
 'I':(23.,19.,-36.,.79,1.),
 'J':(28.,21.,-42.,.71,.855),
 'K':(24.,22.,-49.,1.43,.934)}
pick='H'
zoom=1.
def later(frame):
 # Avoid the hand-off to the much larger girl, and to the next dial.
 # The moon keeps more of its size when it swings down into place.
 up=S(frame,148.179*60.,148.976*60.)
 down=1.-S(frame,8987.52,9026.92)
 return up*down
def act(t,param):
 dx,dy,pitch,fold,stir=param
 f=t*60.
 # The lower paw carries the chain. Only the head and loose ear follow it.
 ease=S(f,8910.8,8945.7)
 frombehind=S(f,8913.6,8947.65)
 yield_=S(f,8937.1,8947.9)*(1.-S(f,8948.,8958.5))
 sleep=event(t,149.282,.991)
 breath=event(t,148.61,1.313)-.32*event(t,149.923,.636)
 tilt=-7.7*S(t,148.177,148.553)+4.44*breath-2.25*event(t,148.445,.373)
 ear=event(t,148.321,.317)-.35*event(t,148.638,.258)
 ear+=.44*event(t,149.296,.294)
 x=297.+dx*ease-3.07*yield_
 y=383.+lerp(-6.6*breath+3.47*event(t,148.491,.315),dy-3.98*sleep,frombehind)+5.*yield_
 turn=lerp(tilt,pitch+1.035*sleep,ease)-1.26*yield_
 ear=ear*(1.-ease)+fold*S(f,8918.,8949.)+.29*event(t,149.183,.285)
 return x,y,turn,ear,ease,frombehind,breath,yield_,sleep
def back(v,k,e):
 # The nape that was hidden by the lower jaw emerges over the kerchief.
 # Stay behind the dark line on the high ear and keep both ends inside fur.
 if k<=0.:return
 c=mix(cat.FUR,0xfff7ceab,e*.42)
 p=[(243.,378.),(272.,288.,356.,265.,395.,276.),
    (422.+14.*k,315.,461.,380.,468.-5.*k,427.),
    (402.,476.,295.,456.,270.,440.),()]
 lit=S(k,0.,.086)
 v.curve(p,c,0.,lit)
 v.curve(p[:3],N,10.,lit)
def warmth(v,k):
 if k<=.001:return
 # Soft slivers below the cheek, following the closed eye.
 for j in range(2):
  x=188.+j*13.
  v.curve([(x+4.,246.+4.*j),(x,249.+4.*j,x-5.,254.+4.*j,x-7.,258.+4.*j)],0xfff57661,5.9,.91*k)
def play(v,t,q):
 x,y,turn,ear,k,down,b,rest,slow=act(t,plans[pick])
 weight=plans[pick][-1]
 cat.far(v)
 if weight:back(v,k,k*weight)
 lag=S(t,148.18,148.573)
 cat.silk(v,.81*lag+.146*event(t,148.432,.46)-.207*b+.083*event(t,149.764,.444))
 if weight:
  with v.at(207.,589.,1.,-1.67*down,1.-(.046*down+.032*rest)):
   v.c.translate(-207.,-589.)
   cat.near(v)
 else:cat.near(v)
 lean=S(t,148.177,148.553)
 with v.at(x,y,1.+weight*rest*.011,turn,1.-weight*(.032*rest+.016*k)):
  v.c.translate(-297.,-383.)
  cat.head(v,ear,.6*lean+.38*b)
  if weight:warmth(v,weight*k)
def install():
 before=cat.relax
 if getattr(before,'_dolce231',False):return
 @wraps(before)
 def relax(v,t,q):
  if pick and 8910.74<60.*t<9029.15:
   return play(v,t,q)
  return before(v,t,q)
 relax._dolce231=True
 cat.relax=relax
 old_rock=cradle.rocking
 def rocking(t):
  c,r,k=old_rock(t)
  if not (pick and zoom):return c,r,k
  h=zoom*later(60.*t)
  return c+14.7j*h,r,k+27.4*h/152.724
 cradle.rocking=rocking
 cradle.pose.cache_clear();cradle.weight.cache_clear()
