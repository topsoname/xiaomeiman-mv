"""Two scarf ends drawn from the same fold. The interval in s is material
distance. Wind and the turn travel through it at slightly different rates."""
from pivot import *
from celstage import FLOWER
from footwork import profile
def roll(t,a,b):
 w=sat((t-a)/(b-a))
 return (4*w*(1.-w))**3
def hold(w):
 s=w.s
 R=s.chest
 c=WA+R@vec(-.6,-173,146.8)
 # Folded under the outer edge, with a broad shoulder and a tapered lower fold.
 w.form(c,R,(1,0,2),profile([(-19,.01,.01),(-17,14,11),(-11,21.,18.),
    (-4,22.,18.8),(7,19.8,17.9),(15,15,12),(19,1.,1.)],7),FLOWER,53,3.38)
 return c
def scarf(w):
 s=w.s
 t=s.t
 R=s.chest
 c=hold(w)
 u=np.linspace(0.,1.,85)
 for k in [0,1]:
  length=261.+k*16.
  # A single shallow S, strongest on the outer strip.
  q=t-(.144+.012*k)*u
  curl=6.48*t-7.7*u-.95*k
  signal=np.array([swing(a) for a in q])
  energy=roll(t,.758+.014*k,1.19+.019*k)
  lag=np.array([roll(tm,.68,1.133) for tm in q])
  heading=signal+3.2*np.sin(curl+1.75)+k*4.-6.*np.exp(-u*9.)
  heading-=lag*(23.6+22.*smooth(u,.32,.88)-7*k+7.2*np.sin(u*3.))
  turn=np.deg2rad(heading)
  rise=14.4*np.sin(curl-2.7)*(.26+.74*u)+6.6*np.cos(curl*.687+.55)
  rise+=(-23.8 if not k else 5.4)+5.3*np.sin(5.771*q)
  rise+=np.array([wake(tm) for tm in q])
  rise-=np.exp(-u*5.9)*((-4.2) if not k else -9.)
  rise+=energy*((17.7 if not k else 0.)-8.3*(u-.31))
  rise=rise*(1.-.49*energy)+energy*(15.62 if k else 2.7)
  # The forearm lifts in front of the knot. A delayed downward wave
  # carries both ends clear, with the shorter end arriving first.
  moment=t-(.092+.011*k)*u
  drop=smooth(moment,.965,1.099)*(1.-smooth(moment,1.321,1.519))
  rise+=(15. if k else 23.2)*drop
  beta=np.deg2rad(rise)
  T=np.stack([np.cos(beta)*np.cos(turn),np.sin(beta),np.cos(beta)*np.sin(turn)],-1)
  dt=T[1:]+T[:-1]
  ds=dt/np.linalg.norm(dt,axis=-1,keepdims=True)*(length/len(dt))
  mid=np.vstack([np.zeros(3),np.cumsum(ds,axis=0)])+vec(4.,12.7*(k-.5),-4.7+3.2*k)
  # Twist the band smoothly between the cloth normal and the image of its edge.
  up=Y-T*T[:,1,None]
  up/=np.linalg.norm(up,axis=-1,keepdims=True)
  out=np.cross(up,T)
  alpha=.32*np.sin(curl+.2)-.36*np.cos(pi*u)
  alpha=(alpha-.184*energy)*(1.-.52*energy)
  # Show the broad face of the fabric through the edge-on instant.
  windup=S(t,1.196,1.383)*(1.-S(t,1.432,1.612))
  sw=smooth(t-.046*u+.022*(1.-k),1.29,1.381)
  alpha-=windup*(.22+.65*sw)*(.41+.59*smooth(u,.04,.47))
  side=up*np.cos(alpha[:,None])+out*np.sin(alpha[:,None])
  width=8*(1.-u)+20.1*np.sin(pi*u)**1.07*(1.-.084*np.cos(curl+.7))
  wide=np.linspace(-1.,1.,9)[None,:,None]
  surf=mid[:,None,:]+width[:,None,None]*wide*side[:,None,:]
  w.fabric(surf@R.T+c,FLOWER,50+k,3.25)
swing=K(-.28,9,.26,15.6,.644,8.73,.972,26.,1.114,14.,1.255,5.,1.39,2.,1.54,-4.2,1.877,12.4,2.07,18.,2.65,8.3)
wake=K(-.33,5,.482,-1.,.75,3.,.97,-1.6,1.14,-7.3,1.41,6.,1.711,-1.9,1.978,3.,2.41,1.3)
