"""Overlapping action on the two loose ends and the square shoulder flap.
The animated panels retain their original joint, lengths and printed hems.
"""
from pivot import *
import blouse
from celstage import rgb,FLOWER
from vane_turn import Turn
def mag(x):return np.linalg.norm(x,axis=-1,keepdims=True)
def unit(x):return x/np.maximum(mag(x),1.e-8)
def lay(start,delta):
 return np.concatenate((start[None],start[None]+np.cumsum(delta,axis=0)),axis=0)
def new_links(old,new):
 return lay(old[0],unit(np.diff(new,axis=0))*mag(np.diff(old,axis=0)))
def weight(t):
 return S(t,.465,.928)*(1.-S(t,1.734,2.114))
def turnback(s,V):
 t=s.t
 a=weight(t)
 if a<=.0:return V
 # The yoke is fixed to the existing shoulder seam, while the outer
 # edge is displaced by the air and then follows through during braking.
 x=(V-WA)@s.chest
 b=x.copy()
 m=np.linspace(.0,1.,V.shape[0])[:,None]
 u=np.linspace(-1.,1.,V.shape[1])[None,:]
 at=t-.123*m-.027*u
 lag=(smooth(at,.656,1.070)*(1.-smooth(at,1.424,1.903))
       -.287*smooth(at,1.581,1.779)*(1.-smooth(at,1.781,2.024)))
 phase=7.1*t-3.8*m+2.89*u
 flight=lag*m**2.17
 change=(np.cos(phase)+.41*np.sin(phase*1.65))*m**1.76
 b[...,0]+=a*(32.32*flight+3.14*change)
 b[...,1]+=a*(-9.4*flight+5.3*change-2.9*u*flight)
 b[...,2]+=a*(-31.4*flight-8.7*change+9.63*u*flight-3.21*m*m)
 # As the far sleeve passes behind the flap, tuck its free corner
 # towards the spine. Keep the hem well inside the cuff in profile.
 breath=smooth(t-.014*u,1.278,1.363)*(1.-smooth(t-.014*u,1.435,1.555))
 b[...,2]+=breath*m**1.66*(33.26+2.12*u)
 b[...,0]-=breath*m**2.13*(9.11+6.36*u)
 mesh=new_links(x,b)
 return mesh@s.chest.T+WA
def spin(s,V,j):
 # The scarf has its own wind clock. Let the freely moving material
 # flare away from the chest as it turns side-on. The two edges see
 # the same gust at different times. Their widths are preserved exactly.
 t=s.t
 a=weight(t)
 if a<=.0:return V,FLOWER
 Q=(V-WA)@s.chest
 p=Q[:,V.shape[1]//2]
 offset=.5*(Q[:,-1]-Q[:,0])
 length=mag(np.diff(p,axis=0))
 width=mag(offset)
 u=np.linspace(.0,1.,len(p))
 z=np.linspace(-1.,1.,V.shape[1])[None,:]
 late=t-(.119+.028*j)*u-.024*j
 gust=smooth(late,.705,1.066)*(1.-smooth(late,1.316,1.592))
 release=smooth(late,1.228,1.446)*(1.-smooth(late,1.535,1.973))
 h=7.4*t-6.33*u-.496*j
 theta=np.deg2rad(10.+(33.+4.*j)*gust+5.3*np.cos(h+1.13)+4.6*np.sin(.741*h)-9.4*release)
 angle=(-15.+28.81*j+8.74*np.cos(h-.312)+4.3*np.sin(.751*h)+4.91*gust)
 angle+=(-1.7+3.8*j)*u+3.4*release
 # Both hems travel in the gust. The top one lifts first, the lower one
 # drags slightly. A held vertical arc remains in profile at the crossing.
 bloom=smooth(late,1.198,1.387)*(1.-smooth(late,1.478,1.668))
 angle+=bloom*((-11.41 if not j else 1.47)+4.1*np.sin(4.62*u+.18*j))
 # The last gust arrives as the hands open. Let it travel from the knot,
 # leaving the tip a little behind and completely at rest at the handover.
 arrival=t-.087*u-.034*j
 tailwind=smooth(arrival,1.546,1.693)*(1.-smooth(arrival,1.874,2.023))
 phase=13.42*(t-1.579)-5.71*u-.97*j
 angle+=tailwind*(10.8*np.sin(phase)+5.21*np.cos(phase*1.34)-5.48*u)
 theta+=np.deg2rad(tailwind*(4.28*np.sin(phase+.8)+2.81*np.cos(phase*.78)))
 # Release the first fold while turning away. Here we see the fabric
 # edge-on a moment before it passes behind the sleeve.
 initial=smooth(late,.701,.959)*(1.-smooth(late,1.019,1.205))
 angle+=initial*(-10.33+8.86*j+1.83*np.cos(4.3*u))
 theta+=np.deg2rad(initial*(11.32-4.013*j))
 beta=np.deg2rad(angle)
 T=np.stack((np.cos(beta)*np.cos(theta),np.sin(beta),np.cos(beta)*np.sin(theta)),1)
 d=unit(np.diff(p,axis=0))
 vertex=smooth(t,.47,.969)*(1.-smooth(t,1.689,2.107))
 w=a*(.91+.09*vertex)
 curve=unit(lerp(d,unit(T[1:]+T[:-1]),w))
 mid=lay(p[0],curve*length)
 T=unit(np.gradient(mid,axis=0))
 broad=unit(Y-T*T[:,1,None])
 depth=np.cross(broad,T)
 curl=.397*np.sin(h+.339)+.227*np.cos(2.61*u-2.1*t)-.096*j
 # Material turns its broad face towards the eye. The half-turn takes place
 # behind the arm, then rolls out towards the free tip as the shoulders slow.
 local=s.chest.T@Z
 facing=unit(np.cross(local,T))
 theta=(1.-2.*j)*np.arccos(np.clip((facing*broad).sum(axis=1),-1.,1.))
 tilt=smooth(t-.052*u,1.269,1.395)*(1.-smooth(t-.027*u,1.494,1.659))
 curl=lerp(curl,theta,.828*tilt)
 initial=smooth(t-.027*u,.847,.992)*(1.-smooth(t-.032*u,1.061,1.173))
 twist=np.arctan2((facing*depth).sum(axis=1),(facing*broad).sum(axis=1))
 twist=np.clip(twist,-1.345,1.345)
 curl=lerp(curl,twist,.788*initial)
 aim=broad*np.cos(curl[:,None])+depth*np.sin(curl[:,None])
 side=unit(lerp(unit(offset),aim,w))
 side=unit(side-T*np.sum(side*T,axis=1,keepdims=True))
 side=unit(lerp(unit(offset),side,a))
 surf=mid[:,None,:]+z[...,None]*(width*side)[:,None,:]
 # Warm crest and cool underside on a single ruled strip.
 profile=S(t,.649,.964)*(1.-S(t,1.121,1.264))
 profile+=S(t,1.204,1.353)*(1.-S(t,1.464,1.632))
 high=(.35+.12*profile)*np.exp(-((z+.698-.13*np.sin(h)[:,None])/.206)**2)
 low=.353*smooth(z,.445,.712)
 shadow=.223*smooth(u[:,None],.28,.043)
 hue=rgb(FLOWER)+a*(profile*rgb(0x00000f08)+high[...,None]*rgb(0x00002916)
             -(low+shadow)[...,None]*rgb(0x00302712))
 return surf@s.chest.T+WA,hue
class Wardrobe:
 def __init__(self,w):self.base=w;self.s=w.s
 def __getattr__(self,n):return getattr(self.base,n)
 def fabric(self,V,col,group=0,pen=3.,uv=None,style=0):
  if group==47 and style==5 and V.shape[0]==48:
   V=turnback(self.s,V)
  if group in (50,51):
   V,col=spin(self.s,V,group-50)
   pen+=.47*weight(self.s.t)
  return self.base.fabric(V,col,group,pen,uv,style)
def install():
 if getattr(blouse,'_vane_cloth',False):return
 blouse._vane_cloth=True
 front=blouse.collar
 scarf=blouse.neckerchief
 def prepared(w):
  return Wardrobe(w) if isinstance(w.s,Turn) and .465<w.s.t<2.114 else w
 def cape(w):return front(prepared(w))
 def flap(w):return scarf(prepared(w))
 blouse.collar=cape
 blouse.neckerchief=flap
