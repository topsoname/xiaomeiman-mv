"""Roll the moon up to the watch. One lit hemisphere, one fixed limb.
The lit silhouette is a projection of SunBearA on MilkDial02's camera.
Only replace the old moving disc subtraction. Preserve the night thought,
the pupil and ears, the exposed hand, the dial's route, the lettering.
"""
from pathlib import Path
import hashlib,numpy as np
from hn_tint import *
from indicate import xy
import sandthought as day
import hn_hour as hour
stage=Path(__file__).parent/'blender'/'SunBearA-lunation.npz'
assert hashlib.sha256(stage.read_bytes()).hexdigest()=='033097de9b3a5eb9aa740bd277ded379230d57aa3f00d69d3b260a89fccdfc9e'
with np.load(stage,allow_pickle=False)as book:
 axis=np.array(book['axis'])
 assert book['error']<.001 and book['edge'].shape==(161,145,2)
 edge=book['edge']
 levels=book['light'];theta=book['theta']
pend=np.array([-axis[1],axis[0]])
D=.628*abs(.925+.38j)
past=np.stack([np.cos(theta)-D,np.sin(theta)],1)
START,FOLD,STOP=4905.43,4913.73,4932.61
# Begin on the paper crescent's measured surface area. The window's
# narrow reflection is left by the bright edge and ceases at the bezel.
prelit=(2.*np.arcsin(D*.5)+D*np.sqrt(1.-.25*D*D))/np.pi
def phasefoil(v,m,r,h,f):
 power,begin,mid,end,sw,slim=.536,4910.83,4920.87,4929.41,.11,.72
 alpha=S(f,begin,mid)*(1.-S(f,mid,end))
 if alpha<.002:return
 q=S(f,mid-4.4,mid+3.13)
 u=np.array([.89612,.44381])
 n=np.array([-u[1],u[0]])
 y=np.linspace(-1.16,1.16,len(h))
 turn=h[:,0,None]*axis+h[:,1,None]*pend
 slant=-.538*u+y[:,None]*n
 low=(1.-q)*turn+q*slant
 wide=sw*(1.+(1.-q)*.5)*(q+(1.-q)*(np.cos(theta)**slim))
 tab=low+wide[:,None]*axis
 apex=low+(.001+sw*.1) * (1.-q)*axis
 foil=(np.concatenate((apex,tab[::-1]),0)*r+np.array(xy(m)))
 with v.at():
  v.disc(*xy(m),r*(.958-.053*S(f,mid-4.,mid+3.)))
  v.poly(list(map(tuple,foil.tolist())),0xfffffff8,a=alpha*power)
def project(f):
 # Front light is parameterized by visible area on the sphere.
 # A small fraction of actual turn keeps the centre moving through
 # the quarter phase, timed to the descending tip of the cat's ear.
 q=sat((f-START)/(STOP-START))
 dissolve=S(f,START,FOLD)
 pulse=lerp(S(q,0.,1.),q,.04)
 turn=160.*(1.-102.576/117.*(1.-pulse))
 filling=lerp(prelit,1.,S(q,0.,1.))
 time=np.interp(filling,levels,np.arange(len(levels)))
 turn=lerp(time,turn,.22)
 i=min(159,int(turn))
 j=lerp(edge[i],edge[i+1],turn-i)
 h=lerp(past,j,dissolve)
 # Measurements are normalised against the common radius of the
 # enamel, the bevel, and the laboratory sphere, not the bubble.
 return h
def shadow(m,r,h):
 b=np.array(xy(m))
 p=np.vstack(([[-1.81,-1.43],[h[0,0],-1.43]],h,[[h[-1,0],1.43],[-1.81,1.43]]))
 pts=b+r*(p[:,0,None]*axis+p[:,1,None]*pend)
 path=sk.Path()
 path.addPoly(list(map(tuple,pts.tolist())),True)
 return path
def ring(v,t,h):
 f=t*60.
 z=S(t,81.831,82.294)
 q=S(t,81.888,82.413)
 bright=1.-S(t,83.893,84.379)
 r=lerp(51.,409.*350./431.,q)
 m=lerp(94.-154j,.0j,z)
 hue=mix(P,C,z)
 hline=project(f)
 with v.at(*xy(h.z),h.x/350.,h.angle):
  if t>81.82:
   with v.at():
    rim=q*q
    top=h.y*350./h.x
    p=sk.Path();p.addOval(sk.Rect.MakeLTRB(-350.,-top,350.,top))
    v.clipshape(p)
    a=S(t,81.82,82.044)*bright
    pool(v,*xy(m),2.418*r,2.418*r,0xffffe491,.253*a*(1.-rim))
    v.arc(.0,.0,341.,203.,41.,0xff8eb9ea,10.,.501*rim*a)
    v.arc(.0,.0,341.,247.,6.,0xffcadcf8,8.7,.613*rim*a)
    v.arc(.0,.0,341.,46.,32.,0xff84a9d5,3.7,.51*rim*a)
  # A faint blue trace of the unlit side keeps the limb round.
  earth=.362*S(f,START,FOLD)*(1.-S(f,4921.64,4930.83))
  v.dot(*xy(m),r,0xff7099d6,earth)
  v.arc(*xy(m),r-.74,139.,114.,0xffaccef9,max(1.41,.019*r),1.07*earth)
  with v.at():
   if f<STOP:
    # Let the last sliver clear the anti-aliased rim before we
    # retire the clip, including both poles of the lit hemisphere.
    margin=2.47*S(f,4929.30,4932.31)/r
    v.clipshape(shadow(m,r,(1.+margin)*hline),True)
   v.dot(*xy(m),r,hue)
   hour.crystal(v,t,m,r,bright)
   phasefoil(v,m,r,hline,f)
   if q>.12:
    with v.at(*xy(m),r/409.):hour.dial(v,t,bright)
def install():
 old=day.ring
 if getattr(old,'_silverface',False):return
 def act(v,t,h):
  if START<t*60.<STOP+.01:return ring(v,t,h)
  return old(v,t,h)
 act._silverface=True
 day.ring=act
