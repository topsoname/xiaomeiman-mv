"""An orthographic garden. All five petals open from the same small receptacle.
The loose blue flower must be back on its old hinge before the existing turn.
Coordinates here are relative to each moving stem, not to the screen.
"""
from math import pi,radians,sin,cos
from functools import lru_cache
from paper import S,lerp
from rosedrift31 import rx,ry,rz
from conch22_blossom import phase
from stitch_bloom import FOCUS
import numpy as np
# Bend, tip, stagger, small oscillation as a petal settles, fill, shine, shadow.
variants={
 'A':(43.,8.,.071,3.65,.112,.47,.061),
 'B':(57.,15.,.113,5.52,.158,.76,.087),
 'C':(68.,19.,.086,6.71,.203,.91,.123),
 'D':(62.,12.,.140,7.58,.05,.665,.082),
 'E':(49.,16.,.081,5.94,.21,.819,.109),
 'F':(52.,14.,.117,5.51,.185,.78,.105),
 'H':(54.,13.5,.115,6.06,.13,.831,.088),
 'J':(50.5,12.2,.092,5.94,.139,.937,.083)}
@lru_cache(1024)
def clock(f,i):
 t=f/60.;stamp=phase(t);u=stamp-FOCUS
 offset=abs((20.*i+270.)%360.-180.)/180.
 at=107.793+.161*offset
 bud=S(stamp,at+.035,at+.393)
 a=S(stamp,at+.203,at+.203+.359)
 wave=sin(pi*min(1.,max(.0,(stamp-at-.203)/.359)))**2
 k=bud+.064*wave
 z=283.+160.*k
 turn=i*15.+u*37.-8.*(1.-bud)+3.3*wave
 radius=(69.+7.*sin(3.*u+i))*k
 rail=20*i+7.*(t-FOCUS)
 return bud,offset,z,radius,turn,rail
def wave(f,a,b,c):return S(f,a,b)*(1.-S(f,b,c))
def drift(f,i,key):
 pressure,tilt,lag,settle,idle,gloss,shade=variants[key]
 bud,offset,z,r,spin,rail=clock(f,i)
 gate=S(f,6480.1,6486.42)*S(r,.8,9.)*(1.-S(f,6556.,6570.6 if i==8 else 6593.))
 u=gate*S(bud,.02,.19)
 a=6505.1+30.7*offset
 phase=wave(f,a-8.,a+1.,a+15.)
 echo=wave(f,a+6.,a+15.,a+26.5)
 # Light reaches the left of the ring last; it hands off to the pin.
 flash=wave(f,6539.,6558.,6571.)*max(.0,-cos(radians(rail)))**4
 focus=max(phase,flash*.861,1.-S(bud,.35,.99))
 ink=u*(idle+gloss*.78*focus+.09*echo)
 return u,phase,echo,flash,ink
def pose(f,i,key):
 pressure,tilt,lag,settle,idle,gloss,shade=variants[key]
 bud,offset,_,r,spin,rail=clock(f,i)
 u,step,echo,ray,ink=drift(f,i,key)
 lean=tilt*u*(.274+step*.84-.50*echo+.54*ray)
 # Screen wind favours the flower at ten o'clock. The base is pinned.
 heading=rz(-rail)@ry(-.84*lean)@rx(.64*lean)@rz(rail)
 shell=np.zeros((6,3,4),'d')
 h=np.array([.0,.0,.441])
 for j in range(5):
  angle=spin+j*72.
  x=cos(radians(angle+rail-18.))
  tau=(1.+x)*lag*.5
  start=.135+tau
  egg=pressure*(1.-S(bud,start,.883+tau))
  impulse=(step*(.64+.35*x)-.65*echo+.355*ray)
  bend=(egg+settle*(.48+impulse*1.79))*u
  roll=(3.7*step-2.0*echo)*x*u
  root=heading@rz(angle)
  m=root@rx(-bend)@ry(roll)
  joint=h+root@np.array([.0,-.086,.0])
  center=joint+m@np.array([.0,-.394,.0])
  mat=m*np.asarray([.3475,.53,.097])
  shell[j]=np.column_stack((mat,center))
 shell[5]=np.column_stack((heading*np.asarray([.224,.224,.118]),h+heading@np.array([0.,0.,.215])))
 return shell
