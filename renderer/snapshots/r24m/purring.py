"""Sea breeze, a twitch of an ear and the cat responding to her open hand."""
from paper import *
from acting_curves import Curve as K
from functools import lru_cache
INK=0xff142543
FUR=0xfffdf0df
@lru_cache(None)
def unhook():
 return shape((762,874),(852,878),(872,921),(951,969),(961,1217),
              (660,1217),(661,972),(769,960),(769,951),(764,923),())

# At the root there is a full radius. The coloured end tapers a little.
# Connect with fixed-length elements; the last ones lag by several frames.
FRACTION=np.linspace(0.,1.,81)
def spine(ph):
 a=np.radians(ph)
 h=.5*(a[1:]+a[:-1])
 u=np.stack((np.cos(h),np.sin(h)),axis=-1)
 center=np.zeros((len(ph),2))
 center[1:]=np.cumsum(u*218/(len(ph)-1),axis=0)
 center+=np.array((788.4,926.6))
 side=np.stack((-np.sin(a),np.cos(a)),axis=-1)
 width=22.-3.7*FRACTION**2+1.83*np.cos(2.49*FRACTION)
 return center,side,width
def tail(v,ph):
 p,n,w=spine(ph)
 def fill(radius,start,end,ink):
  # Two lobes meet at the colour change. The tip is one round cap.
  d=radius[:,None]*n
  left=p+d;right=p-d
  section=np.s_[start:end]
  v.poly(np.concatenate([left[section],right[section][::-1]]),ink,close=True)
  if end is None:v.dot(*p[-1],radius[-1],ink)
 fill(w,0,None,INK)
 fill(w-4.,0,62,FUR)
 i=61
 z=(w[i]-4.)*n[i]
 dx=np.array((n[i,1],-n[i,0]))*11.
 v.curve([tuple(p[i]-z),(*tuple(p[i]+dx),*tuple(p[i]+z)),tuple(p[i-1]+z),tuple(p[i-1]-z),()],FUR)
 # Blend the attachment into the rump with two tapering ink accents.
 v.dot(*p[0],w[0]-3.48,FUR)
 for s in [-1.,1.]:
  B=p[1]+s*w[1]*n[1]
  H=B+1.34*(p[0]-p[7])-s*2*n[1]
  G=p[1]+s*(w[1]-4.4)*n[1]
  K=H-s*3.8*n[0]
  D=(H+K)*.5-.6*(p[5]-p[0])-s*11.*n[1]+np.array((-6,-1))
  v.curve([tuple(B),(*H,*D),(*K,*G),()],INK)

def rump(v):
 # Continue the curve from the paws to the back before the tail crosses it.
 v.curve([(757,847),(819,836),(853,863),(863.4,879),(866,921,856,953,812,954),
          (764,954),(758,926),()],FUR)
 v.curve([(758,954),(790,954),(816,955,842,958,854,938),(865,922,868,901,866,879)],INK,4.4)
 v.curve([(748,937.2),(753,941.7,757,944.5,760.9,947.4),(766.3,951.8,761.4,957.4,753.7,955.3)],INK,2.6)

root=K(-.4,45,.14,24,.713,51,1.355,24,1.805,21,2.255,51,2.546,53,2.809,57,3.087,52,3.499,55,4.014,55,4.231,52,4.586,55.6,5.02,55)
curl=K(-.4,90,.31,85,.874,124,1.453,96,1.894,101,2.314,144,2.765,207,2.97,208,3.325,201,4.574,201)
high=K(.425,0,1.063,-7.,1.66,-1.,2.012,2.,2.496,4.,2.943,15.4,3.427,15.,4.554,15.)
low=K(-.4,-3,.18,-6,1.221,6,1.854,-11,2.536,-22,2.913,-20,3.54,-19,4.55,-19)
@lru_cache(None)
def rest():
 return wrap(4.66)
def nestled(u):
 # Night starts where the daylight shot ended. The tip folds toward
 # the fingertips just after the star touches the water, then relaxes.
 f=FRACTION
 q=u-2.53-.046-.084*f
 pressure=1.65*np.exp(-((u-.60-.29*f)/.44)**2)-1.32*np.exp(-((u-1.77-.17*f)/.69)**2)
 base=rest()+pressure*np.sin(7.6*(f-.15))+.6*f*np.sin(f*5.15)
 wave=15.*(np.exp(-(q/.122)**2)-.26*np.exp(-((q-.27)/.136)**2))
 h=np.clip((f-.644)/.291,0.,1.)
 return base+wave*h*h*(3.-2.*h)
@lru_cache(None)
def resting_line():
 from footwork import profile
 return profile([54.,100.,185.,234.,216.],20)
def daylight(u):
 f=FRACTION
 T=[u-.232*s for s in f]
 def sample(q):return np.array([q(t) for t in T])
 return sample(root)+sample(curl)*f+sample(high)*np.sin(pi*f)+sample(low)*np.sin(tau*f)

@lru_cache(None)
def quiet():
 return daylight(4.66)
def wrap(u,scene='day'):
 if scene!='day':return nestled(u)
 ph=daylight(u)
 if u<2.36:return ph
 # The black tip lies across the hand, with the fingers still visible.
 # Keep the same length through the unroll. Rest a beat before the camera cuts.
 f=FRACTION
 h=np.clip((u-2.364-.182*f)/.631,0.,1.)
 goal=resting_line()+.32*(ph-quiet())*S(u,2.97,3.39)
 return ph+(goal-ph)*h*h*(3.-2.*h)
@lru_cache(None)
def old_ear():
 return shape((721,576),(792,571),(802,605),(788,615),(738,625),(722,619),())
def ear(v,u,scene):
 # The near ear swivels towards the girl just before the base of the tail.
 t=u+.15 if scene!='day' else u
 a=-12*event(t,.592,.243)+7*event(t,.791,.209)-29*event(t,1.449,.68)-10*event(t,2.72,.338)
 q=-9*event(t-.058,.592,.243)+6*event(t-.084,.791,.209)-27*event(t-.067,1.449,.68)-9*event(t-.066,2.72,.338)
 if scene=='day':
  a+=14.*event(t,4.049,.276)-4.2*event(t,4.286,.179)
  q+=12.*event(t-.049,4.049,.276)-3.8*event(t-.039,4.286,.179)
 def m(x,y,lead=1.):
  d=radians(a*lead+q*(1.-lead))
  return (762.+(x-762)*cos(d)-(y-624)*sin(d),624+(x-762)*sin(d)+(y-624)*cos(d))
 v.curve([(733.5,628.),(739.1,616.2,767.2,610.6,787.5,619.),(789,636),(741,639),()],FUR)
 track=[(735.6,626.2),(739.2,610.9,*m(758.6,582),*m(770,579.7,.4)),
         (*m(779.,577.6,.3),785.,599.,788.,617.7)]
 v.curve(track+[(783.,636.),(741.,636.),()],FUR)
 v.curve(track,INK,4.52)
 # Profile of a close-lipped smile. Kept to the same small line as the cotton.
 s=S(t,2.35,3.36)
 v.curve([(357.1,250.7),(362.,250.8,366.8+s*4,249.2-s*1.7,369.8+s*3,246.1-2.1*s),
          (369.5+3*s,251.6-2*s,362.1+s*3,255.,357.1,253.9),()],INK)
