"""Travelling holdouts for ink registered at the two ends of the turn.
Use the crease of a lock (or unprinted paper) for the edge of a moving matte.
Never deform the cels. Every visible stroke belongs to a single drawing."""
import shutter,slantstep as body
from slantstep import *
from sunblink import portrait
import cv2
cv2.setNumThreads(1)
MODE=int(os.environ.get('PASSAGE','1'))
RATIO=.4
W0=524
H0=324
def phases(t,b):
 a,h=189.4857,189.6811
 k=res(t,a,h)
 at=round(t*60.)
 if b:
  a1={11380:979,11381:822,11382:518,11383:279}
  row=a1.get(at,-1 if at>11383 else 1440)
  when=stamp(max(189.72,t),1)
  when=lerp(when,189.613,S(row,114.,747.))
 else:
  a1={11368:221,11369:381,11370:663,11371:982}
  row=a1.get(at,-1 if at<11368 else 1440)
  when=stamp(min(189.47,t),0)
  when=lerp(when,189.557,S(row,192.,395.))
 return row,k,when
def template(t,b,k,native):
 # Reduced ink proofs are used exclusively to place the edge of the holdout.
 s=sk.Surface(W0,H0)
 c=s.getCanvas()
 c.scale(RATIO,RATIO)
 v=Paper(c,t,RATIO)
 c.clear(C)
 far(v,native,b)
 a=np.array(s.makeImageSnapshot())
 c.clear(C)
 portrait(v,k)
 z=np.array(s.makeImageSnapshot())
 return cv2.cvtColor(a,cv2.COLOR_RGBA2GRAY),cv2.cvtColor(z,cv2.COLOR_RGBA2GRAY)
def direction(a,d,row,mode):
 # No holdout ever divides an eyelid or a petal in the middle.
 yy,xx=np.ogrid[:H0,:W0]
 x0=xx/RATIO;y0=yy/RATIO
 stop=np.zeros_like(a,dtype=np.float32)
 for x,y,w,h in [(363,347,68,80),(485,505,73,39),(697,490,71,36),(620,636,64,36),(605,561,41,25)]:
  stop+=((((x0-x)/w)**2+((y0-y)/h)**2)<1.19)*180.
 def grad(img):
  ks=np.ones((3,3),np.uint8)
  return cv2.morphologyEx(img,cv2.MORPH_GRADIENT,ks)
 delta=cv2.absdiff(a,d)
 outline=np.maximum(grad(a),grad(d)).astype(np.float32)
 # A stroke shared by two drawings costs almost nothing. A newly exposed
 # edge carries a much larger penalty even when surrounded by blank skin.
 cost=(delta.astype(np.float32)*2.83+cv2.GaussianBlur(delta,(7,7),1.45)*2.3+
       outline*.15+np.maximum(grad(delta),delta)*1.03+stop)
 drift=.0 if mode==1 else 29.*np.sin(y0*.009+row*.004)
 cost+=np.float32(((x0-row-drift)/102.)**2*(22. if mode==1 else 12.))
 # Let a contour follow a brow or a curl, subject to a slope bound.
 lo=max(0,int((row-274.)*RATIO));hi=min(W0,int((row+277.)*RATIO))
 lane=np.asarray(cost[:,lo:hi],np.float32)
 steps=np.asarray([-4,-2,-1,0,1,2,4],np.int16)
 back=np.empty_like(lane,dtype=np.int16)
 c=lane[0].copy();v=np.arange(hi-lo)
 stride=4
 penalty=np.float32(steps*steps*.76)
 for j in range(1,H0):
  pad=np.pad(c,(stride,stride),constant_values=1.e7)
  scores=np.stack([pad[4+i:4+i+len(c)] for i in steps])+penalty[:,None]
  k=scores.argmin(0)
  back[j]=steps[k]
  c=lane[j]+scores[k,v]
 u=int(np.argmin(c));pts=[]
 for j in range(H0-1,-1,-1):
  if j%2==1:pts.append(((u+lo+.5)/RATIO,(j+.5)/RATIO))
  if j:u+=int(back[j,u])
 return polygon([(-200.,-150.),(-200.,1000.),(pts[0][0],1000.),*pts,(pts[-1][0],-150.)])
@lru_cache(20)
def matte(i):
 t=i/60.
 b=t>CUT
 r,k,m=phases(t,b)
 return direction(*template(t,b,k,m),r,MODE)
def head(v,t,b):
 r,k,m=phases(t,b)
 if r>1350:return portrait(v,k)
 if r<0:return far(v,m,b)
 p=matte(round(t*60.))
 with v.at():
  v.c.clipPath(p,sk.ClipOp.kDifference,False)
  far(v,m,b)
 with v.at():
  v.c.clipPath(p,sk.ClipOp.kIntersect,False)
  portrait(v,k)
def install():
 if getattr(body,'_tack',False):return
 body._tack=True
 body.install()
 body.head=head
 original=shutter.samples
 def open_time(t):
  if 189.289<t<189.831:
   return (7 if 189.47<t<189.735 else 5,.178 if t<189.534 else .276)
  return original(t)
 shutter.samples=open_time
