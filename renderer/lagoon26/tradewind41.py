"""One five-petal clip, carried across the cut from one stage to another.
The intrinsics track each drawing, then become the receiving lens. No
second flower behind it. All folds are relative to a single moving root."""
from pathlib import Path
import numpy as np
from functools import lru_cache
from dataclasses import dataclass
import claspfield41 as f
from floret30 import rx,ry,rz,ramp,pulse
D=f.D
dress=f.forms[22]
@dataclass(frozen=True)
class Roll:
 yaw:float
 pitch:float
 tw:float
 size:float
 air:float
 flatten:float
 tilt:float
 span:float
 shine:float=.17
 tuck:float=1.
styles=[
 Roll(16.3,-16.5,-11.85,67.69,.92,.87,6.5,.57),
 Roll(8.7,-22.3,-9.1,66.89,.77,.65,7.5,.695,.37),
 Roll(-9.23,-23.1,-9.78,67.29,.77,.67,9.3,.565,.254,.88),
 Roll(12.4,-18.9,-13.,67.7,.98,.63,4.25,.652,.21,.96),
 Roll(19.,-17.,-7.,67.12,.75,.71,9.6,.574,.1,.81),
 Roll(6.13,-20.2,-11.2,66.37,1.18,.55,5.86,.621,.463,1.08),
 Roll(-6.3,-20.1,-9.,67.1,.842,.463,8.75,.649,.234,.866),
 Roll(-7.6,-19.8,-8.67,67.4,.781,.541,8.35,.691,.37,.984),
 Roll(-2.6,-21.51,-8.3,66.98,.82,.563,7.93,.657,.29,.986),
 Roll(2.95,-22.3,-9.03,66.7,.886,.553,7.4,.687,.269,1.03),
 Roll(-3.81,-15.88,-10.53,66.64,.812,.74,6.44,.686,.309,.985),
 Roll(6.54,-20.42,-10.18,67.4,.924,.54,8.37,.673,.29,1.11)]
@lru_cache(1)
def plate():return np.load(Path(__file__).resolve().parent/'blender/TradeWind41.npy')
def sample(t):
 x=np.clip((t-64.)*240.,0.,len(plate())-1)
 j=min(int(x),len(plate())-2)
 return (1.-x+j)*plate()[j]+(x-j)*plate()[j+1]
def turn(t,k):
 x=np.clip((t-66.778)/k.span,0.,1.)
 return x*x*x*(10.+x*(-15.+x*6.))
def phase(t,k):return pulse(t,66.743,67.071,67.397)*k.flatten
def blend(x,a,b):return a+x*(b-a)
def align(x,a,b):
 if x<1.e-8:return a
 if x>1.-1.e-8:return b
 m=blend(x,a,b)
 u,s,h=np.linalg.svd(m)
 return u@h
def bearing(t,k):
 raw=sample(t)
 h=raw[-5]
 j=turn(t,k);u=phase(t,k)
 a,b,c,d,e,y,w=raw[13:20]
 d1=float(sample(t-.103)[16])
 force=(a*.62+c*.23+d*.32-.241)*k.air
 p0=D@(raw[1:4]-f.base)/60.
 r=D@raw[4:13].reshape(3,3)@D
 r0=r@ry(k.yaw+2.148*force)@rx(k.pitch-.774*force+1.116*y)@rz(k.tw-1.77*force-.582*(d-d1))
 p1,r1=f.mount(h,dress)
 p=blend(j,p0,p1)
 R=align(j,r0,r1)
 M=align(u,R,rz(k.tilt-8.641))
 return p,M,p1,r1,raw
def mount(t,k):return bearing(t,k)[:2]
def pose(t,k):
 p,R,p1,r1,raw=bearing(t,k)
 a=f.pose(raw[-5],dress)
 size=blend(turn(t,k),k.size,dress.height)/dress.height
 a[:,:3,3]=p+size*(a[:,:3,3]-p1)@r1@R.T
 a[:,:3,:3]=size*R@r1.T@a[:,:3,:3]
 return a
def lamp(t,k):
 d=sample(t)
 j=turn(t,k)
 L=np.array([-.281-.096*pulse(t,64.765,65.47,66.62),.662-.093*d[14],1.476])
 l=blend(j,L/np.linalg.norm(L),f.lamp(d[-5],dress))
 return l/np.linalg.norm(l)
def lens(t,k):
 p,R,a,b,raw=bearing(t,k)
 centre=f.screen(p)
 s=blend(turn(t,k),raw[-2],raw[-1])
 z=raw[-4:-2]
 return z-centre*s,s
def model(t,k):
 p,r=mount(t,k);m=pose(t,k);l=lamp(t,k)
 return m,l,f.shade(m,l,p,r[:,2])
def strength(t,k):
 return 1.-(1.-k.shine)*pulse(t,66.489,67.019,67.451)
def shadelevel(t,k):
 return 1.-ramp(t,66.505,66.821)+ramp(t,67.257,67.514)
