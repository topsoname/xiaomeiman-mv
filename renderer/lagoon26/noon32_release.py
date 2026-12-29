"""When the hair clip catches, open the hand and let the wrist follow.
Append to the two TypeInSun reels. The pose ends under the mirror wipe.
"""
from dataclasses import replace
from functools import wraps
from stagebody import Rxyz, Bone, local
from paper import S
import barrette as pin

def hinge(joints,anchor,x,y,z):
 # Change local pitch without changing the common joint or link lengths.
 basis=joints[0]
 Q=basis.r@Rxyz(x,y,z)@basis.r.T
 p=basis(anchor)
 return tuple(Bone(j.p,Q@j.r,p+Q@(j.o-p))for j in joints)

def ease(f,a,b):
 s=max(.0,min(1.,(f-a)/(b-a)))
 return s*s*s*(10.+s*(6.*s-15.))

def let_go(r,f):
 # The index is already off the flower. Let the thumb support it a
 # fraction longer, then allow it to open in depth on a continuous arc.
 index=S(f,6933.53,6955.65)
 elbow=S(f,6938.43,6988.71)
 spring=ease(f,6942.51,6971.3)
 turn=ease(f,6942.89,6968.73)
 wrist=S(f,6947.73,6993.63)
 curl=S(f,6954.28,6980.87)
 rest=S(f,6964.17,6992.75)

 r.arm,palm,*others=hinge((r.arm,r.palm,*r.first,*r.last),pin.ELBOW,
                           -24.91*elbow,-.44*elbow,1.26*elbow)
 # Counter-pitch about the wrist keeps the nail legible in the mirror.
 r.palm,a,b,c,u,w=hinge((palm,*others),pin.HUB,17.99*wrist,-1.4*wrist,.174*wrist)
 r.last=hinge((u,w),local(245.,496.,-24.),-9.03*turn,-25.61*turn,12.07*spring-1.11*rest)
 a,b,c=hinge((a,b,c),local(157.,408.,51.),.0,-.3*index,-1.58*index+.46*rest)
 b,c=hinge((b,c),local(190.,341.,53.),.0,-.44*index,-4.8*index+.65*curl)
 c,=hinge((c,),local(269.,316.,69.),-.28*curl,.42*index,3.86*curl)
 r.first=a,b,c
 r.g=replace(r.g,curl=r.g.curl+1.93*curl-.31*rest)

def install():
 old=pin.brace
 if getattr(old,'_noon32',False):return
 @wraps(old)
 def sleeve(v,r):
  f=v.t*60.
  if 6933.53<f<7008.5:let_go(r,f)
  return old(v,r)
 sleeve._noon32=True
 pin.brace=sleeve
