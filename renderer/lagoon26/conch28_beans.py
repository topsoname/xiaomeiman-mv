"""Let the pads of the red print clear the palm, then follow the sunlight.
Append after rp_smile. The palm, yellow disk, smile iris and all the rest
of the running shot stay on their original animation.
"""
from paper import S,lerp,R,C,mix
import pawshine as iris
import imprint as im
from math import atan2,degrees,hypot

def toe(t,j,a,M,c,r):
 x,y,alpha=iris.TOES[j]
 lag=.006*j
 h=S(t,98.123+lag,98.255+lag)
 off=1.-S(t,98.213+lag,98.303+lag)
 delta=a+(x,y)@M-c
 d=hypot(delta[0],delta[1])
 angle=degrees(atan2(delta[1],delta[0]))
 # Inherit the expansion itself before adding the small outward drift.
 # The final radius is the old radius of the ray, r+76.
 rise=S(t,98.12,98.163)
 up=S(t,98.151+.002*j,98.246+.003*j)
 rad=d+rise*(r-83.)+up*(159.-d)
 rot=lerp(im.angle(t-im.ROOT)-11.66+alpha,angle+90.,h)
 # Pass from ink to light as the yellow rim actually reaches this seed.
 color=S(iris.WARM(t)-rad,-62.,69.)
 shine=S(t,98.186+.003*j,98.245+.003*j)
 scale=(1.-.64*h)*off*1.692
 height=50.+8.*h+50.*shine
 return c+delta*(rad/d),scale*35.,scale*height,rot,color

def install():
 old=iris.sun_ink
 if getattr(old,'_conch28',False):return
 def opening(v,a,M,c):
  t=v.t
  if t<98.104 or t>=98.321:return old(v,a,M,c)
  # Leave the existing shape interpolation of the pad exactly as is.
  r=lerp(iris.SEAL(t),488+58*iris.radiance(t),S(t,98.327,98.472))
  k=S(t,98.128,98.276)
  ink=lerp((iris.INK-(0,20))@M*r/83.,iris.TARGET@M*r/1.692,k)+c
  if k==1.:v.dot(*c,r,R)
  else:v.curve([tuple(ink[0]),*[tuple(q)for q in ink[1:].reshape(4,6)],()],R)
  for j in range(4):
   xy,w,h,rot,col=toe(t,j,a,M,c,r)
   if w<.01:continue
   with v.at(*xy,1.,rot):v.oval(0.,0.,w,h,mix(R,C,col))
 opening._conch28=True
 iris.sun_ink=opening
