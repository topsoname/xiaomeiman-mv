"""Hand the gaze from her last smile to one tiny blue drop.
Spread the drift toward the centre across the gathering breath.
The mask has independent ink timing and never drives head or eyelid."""
from paper import *
import lowtide as l, tearglass as tg, bluehour as bh
from indicate import keys
original=l.carriage
during=l.sky
def carriage(t):
 if t<=200.443 or t>=201.519:return original(t)
 d,s=bh.pan(t)
 z=bh.mark(tg.JAW,t)
 a=d+s*z
 home=tg.HOME-1.j*tg.TETHER*tg.MAG
 # Begin the iris with the second breath. Let her smile remain in
 # view during the turn. Close on her chin as the droplet releases.
 xq=keys(t,((200.614,0.,0.),(200.933,.162,1.01),(201.086,.36,1.704),
                (201.26,.707,2.01),(201.361,.881,1.389),(201.507,1.,0.)))
 yq=keys(t,((200.60,.0,.0),(200.928,.096,.679),(201.095,.288,1.671),
                (201.203,.515,2.39),(201.342,.826,1.781),(201.511,1.,0.)))
 xq-=.012*event(t,200.71,.46)
 yq+=.028*event(t,200.711,.65)
 x=lerp(a.real,home.real,xq);y=lerp(a.imag,home.imag,yq)
 scale=lerp(s,tg.MAG,S(t,201.262,201.519))
 return x+1j*y-scale*z,scale
def sky(t,d,s):
 if t<200.328 or t>=201.515:return during(t,d,s)
 base=1288.+511.j
 hang=d+s*tg.head(t)
 radius=keys(t,((200.284,1107.,0.),(200.595,765.,-1376.),(200.815,531.,-655.),
   (201.075,441.,-335.),(201.269,333.,-1154.),(201.394,153.,-1540.),
   (201.515,30.,-362.),(tg.BREAK,14.,-652.)))
 radius-=27.*event(t,200.575,.657)
 shift=keys(t,((200.734,0.,0.),(200.955,-51.,-387.),(201.148,-154.,-642.),
       (201.339,-278.,-585.),(201.511,-328.,.0)))
 high=keys(t,((200.839,0.,0.),(201.028,-18.,-119.),(201.154,-30.,0.),
            (201.337,-1.,142.),(201.475,-9.,0.)))
 pos=base+shift+1j*high
 pos=lerp(pos,hang,S(t,201.376,201.498))
 w=S(t,200.722,201.49)
 return pos,radius,1288.-127.*w,511.-96.*w,578.+57.*w
def install():
 l.carriage=carriage
 l.sky=sky
