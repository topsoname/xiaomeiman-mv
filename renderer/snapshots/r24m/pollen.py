"""Small bright shapes from the touch and from the surrounding sky."""
from paper import *
from offering import reach,place
from indicate import turn,xy
def constellation(v,u,p,safety):
 from voyage import noise,room
 # Keep the original sky parallax outside a moving window around the
 # subject. Its upper right is the space for the new glints.
 mx,my,mr=1412.-54*p,588.-177*p,401.+86*p
 for i,(x,y,z,h) in enumerate(noise(88,4,46)):
  x=x*2280-180+110*p*(.15+z*.76)
  y=y*1240-280+110*p*(.25+z*.76)
  if x<-30 or x>1950 or y<-40 or y>1130:continue
  pulse=.65+.35*cos(h*31+u*(2.7+z))
  r=(1.6+z*3.1)*pulse
  a=room(x,y,safety)*room(x,y,((550,0,940,348),))
  a*=S(hypot(x-mx,y-my)-mr*1.118,21.,58.)
  a*=S(min(x,y,W-x,H-y),6.,42.)*S(1228.-x,0.,76.)
  if i%6==1:v.star(x,y,4*r,C,a,h*13,1.3)
  else:v.dot(x,y,r,C,a*(.44+.56*h))
def jewels(u):
 tr,t,(x,y,r,h),arm=reach(u)
 res=[]
 for j in range(3):
  z=complex(x,y)+1.48*r*turn(h+120*j)
  d=r*(.14+.09*cos(radians(h)+j))
  k=1.
  if j==0:
   # A tiny part of the star can collide with the second finger even
   # when its center no longer touches the index.
   dist=abs(z-complex(*t))
   for g in arm.F[:2]:
    p=complex(*place(tr,g[-1]))
    q=complex(*place(tr,g[0]))
    s=sat(((z-p)/(q-p)).real)
    dist=min(dist,abs(z-lerp(p,q,s)))
   k=lerp(S(dist-d*1.2,20.,65.),1.,S(u,1.919,2.288))
  res.append((z,d,k))
 return res
def orbit(v,u):
 for z,d,k in jewels(u):
  v.star(*xy(z),d,P,k,9.,1.2)

# Delay, lifetime, impulse, initial direction, turn, fall, maximum radius
PLUME=(
 (.00,.622,171.,-41.,15.,52.,16.),
 (.028,.482,129.,-62.,22.,3.,5.2),
 (.061,.44,142.,-13.,17.,24.,4.05),
 (.139,.65,212.,144.,-6.,24.,11.35),
 (.187,.62,171.,154.,-33.,62.,4.34))
def throw(u,spec,ang=0.,mode=0):
 delay,span,L,w,q,y,r=spec
 start=1.014+delay
 t=(u-start)/span
 if t<=.0 or t>=1.:return
 p=complex(*reach(start)[1])
 c=(1.-(1.-t)**3)
 z=p+L*c*turn(w+ang+q*t)+y*t*t*1j
 k=S(t,.0,.277)*(1.-S(t,.337,1.))
 if mode==1:k=sin(pi*t)**.8
 if mode==2:k=S(t,.0,.12)*(1.-S(t,.15,.58))+.74*S(t,.39,.737)*(1.-S(t,.738,1.))
 return z,r*k,t
def spray(v,u,mode=0):
 for i,spec in enumerate(PLUME):
  item=throw(u,spec,mode=mode)
  if not item:continue
  z,d,k=item
  a=S(d,.43,1.38)
  if spec[-1]>7.:
   v.star(*xy(z),d,P,a,48.*k-14.,1.32)
  else:v.dot(*xy(z),d,C,a)
