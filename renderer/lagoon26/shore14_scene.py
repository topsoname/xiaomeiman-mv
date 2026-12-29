"""A small lift as she gathers the kitten close, then a held breath.
Append after shore9_scene in Braid02 and Braid03. Only the live hug changes.
"""
from functools import lru_cache
import numpy as np
from stagebody import Rxyz,local,project,smooth,bend,Bone
from acting_curves import C
import motion,sunday

BEGIN=124.036
END=126.672
GATHER=C(124.036,0.,124.259,-.077,124.36,-.069,124.85,.658,125.071,1.,
         125.267,.973,125.51,.84,125.633,.815,126.036,.298,
         126.351,.03,126.528,.0)
TIP=C(124.064,0.,124.291,-.021,124.69,.116,125.116,.391,125.304,.856,
      125.536,1.,125.727,.888,126.071,.342,126.306,.052,126.551,.0)

# Camera-space bones in the 1536 x 1024 drawing. The elbow lives just below it.
SH=(875.,652.,93.)
EL=(754.,1089.,202.)
WR=(391.,914.,233.)
S,E,W=(local(*p)for p in (SH,EL,WR))
def joint(roll,hold,up):
 s=local(SH[0]-5.*roll,SH[1]-6.7*roll,SH[2]+3.2*roll)
 end=local(WR[0]+11.8*hold,WR[1]-11.6*up,WR[2]-7.*hold)
 arm,fore,_,_,err=bend(S.copy(),E.copy(),W.copy(),s,end)
 assert err<.0001
 return arm,fore

def modes(f,s,h,u):
 upper,fore=joint(s,h,u)
 x=f.x.astype(float);y=f.y.astype(float)
 xy=np.stack((x,y),axis=-1)
 # The front sleeve ends high above the hand. The wrist points out of the
 # plane, so use the elbow as a shared depth on the short diagonal across it.
 za=SH[2]+(EL[2]-SH[2])*np.clip((y-SH[1])/(EL[1]-SH[1]),0.,1.)
 zw=WR[2]+(EL[2]-WR[2])*np.clip((x-WR[0])/(EL[0]-WR[0]),0.,1.)
 delta=project(fore(local(x,y,zw)))-xy
 clavicle=project(upper(local(x,y,za)))-xy
 # The upper sleeve flattens at the sailor collar and the left fold stays
 # close to the knot. The lower forearm, both hands and the kitten's hip share
 # a single pinned field so there is no slide at their contacts.
 j=smooth(y,548.,720.)*smooth(x,446.,862.)*smooth(x,1118.,945.)
 j*=1.-.66*smooth(y,745.,897.)*smooth(x,821.,642.)
 bendw=.5*(h+u)
 turn=fore.joint(W,Rxyz(.0,-.33*bendw,-1.31*bendw))
 near=project(turn(local(x,y,zw)))-xy
 delta+=(near-delta)*smooth(x,565.,367.)[...,None]
 glide=smooth(y,548.,788.)
 settle=glide*smooth(x-.69*(y-808.),736.,387.)
 return delta*settle[...,None]+clavicle*((1.-settle)*j)[...,None]

def bind(r):
 # The ordinary head, nose contact, paw and expression use their existing rig.
 motion._bind(r,'touch')
 motion.perform(r,'touch')
 # Blend three small rotations about the same two-segment arm. The shoulder
 # leads, the hand rises four frames later and settles inward on a shallow arc.
 f=r.patch((54,491,1131,1024),7)
 for a,b,z,lag in ((1.,0.,0.,0.),(0.,1.,0.,.144),(0.,0.,1.,.063)):
  points=modes(f,a,b,z)
  f.pose(lambda t,dt=lag:.903*GATHER(t-dt),points[...,0],points[...,1])
 f=r.patch((196,691,472,959),5)
 x=f.x;y=f.y
 # A small thumb rotation into the soft side happens after the lift.
 hinge=local(408.,880.,221.)
 thumb=Bone(hinge,Rxyz(.68,-.46,1.89),hinge)
 delta=project(thumb(local(x,y,236.)))-np.stack((x,y),axis=-1)
 m=smooth(y,706.,793.)*smooth(y,929.,849.)*smooth(x,218.,300.)*smooth(x,431.,342.)
 m*=smooth(y+.74*(422.-x),1026.,922.)
 f.pose(lambda t:.931*TIP(t),delta[...,0]*m,delta[...,1]*m)

def install():
 if getattr(motion,'_shore14',False):return
 previous=motion.draw_cel
 @lru_cache(1)
 def armature():
  return motion._Rig('touch',bind)
 def cel(v,name,img,w,h,p,sampling,mirrored=False):
  if name!='touch' or not BEGIN<v.t<END or (img.width(),img.height())!=(1536,1024):
   return previous(v,name,img,w,h,p,sampling,mirrored)
  armature().render(v.c,v.t,sunday.shirt(1),w,h,p,sampling,mirrored)
  return True
 motion.draw_cel=cel
 motion._shore14=True
