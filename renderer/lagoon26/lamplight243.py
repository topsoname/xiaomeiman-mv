"""Light on the whale's shoulder, from the actual two flippers.
All new ink follows surface tangents and remains under the existing ink lines.
"""
from paper import S
from voyage_whale import Whale,pathxy
import flippers243 as cage
import cv2,numpy as np
from pathlib import Path
from functools import lru_cache,wraps
from copy import copy
from hashlib import sha256
from math import sin,cos,pi
SEAL='c41c31b5f7c0779dcc4299284a4217a6923290cbdd5957ecdac3002a50462643'
look='N'
@lru_cache(None)
def geometry():
 p=Path(__file__).parent/'blender'/'MoonArc01-bounce.npz'
 assert sha256(p.read_bytes()).hexdigest()==SEAL
 with np.load(p)as z:
  assert z['precision']<.008
  fr=z['frames'];assert np.array_equal(fr,np.arange(9987,10166,2))
  return z['body'].astype('f'),z['fins'].astype('f'),z['moon'],z['ref']
@lru_cache(1)
def surface():
 file=Path(__file__).parent/'blender'/'PorcelainSky01-key.npz'
 assert sha256(file.read_bytes()).hexdigest()=='7fcac27c81bf243e817c4d74858f44ac1ecc20496b5d889ef8a184f675c13543'
 with np.load(file)as z:
  assert z['source']==SEAL
  x=z['key'].astype('f')
  assert x.shape==(90,64,145)
  return x
@lru_cache(140)
def profile(component,frame,field):
 if component==2:
  field=surface()[frame]
  return cv2.GaussianBlur(field,(0,0),1.206,borderType=cv2.BORDER_REPLICATE)
 d=geometry()[component][frame,field]
 occupied=(d>.0).astype('f')
 return cv2.GaussianBlur(occupied,(0,0),1.037,borderType=cv2.BORDER_REPLICATE)
def phase(f):
 return S(f,9987.72,10005.7)*(1.-S(f,10122.2,10153.41))
def sample(component,field,f):
 k=.5*(f-9987.)
 i=int(k);t=k-i
 z=[profile(component,min(89,max(0,j)),field)for j in (i-1,i,i+1,i+2)]
 a,b,c,d=z
 return b+.5*t*((c-a)+t*(2.*a-5.*b+4.*c-d+t*(3.*(b-c)+d-a)))
def uv(P,pts):
 h,w=P.shape[:2]
 x=np.clip(pts[:,0],0.,w-1.);y=np.clip(pts[:,1],0.,h-1.)
 u=np.minimum(x.astype(np.int32),w-2);v=np.minimum(y.astype(np.int32),h-2)
 dx=(x-u)[:,None];dy=(y-v)[:,None]
 return (P[v,u]*(1.-dx)+P[v,u+1]*dx)*(1.-dy)+(P[v+1,u]*(1.-dx)+P[v+1,u+1]*dx)*dy
def cut(v,P,z,gate,color,a):
 if a<.001:return
 h,w=z.shape
 zoom=3 if w>50 else 6
 layer=cv2.resize(z,(w*zoom,h*zoom),interpolation=cv2.INTER_CUBIC)
 paths,_=cv2.findContours(np.uint8(layer>gate),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
 y,x=np.gradient(z)
 solve=np.stack((z,x,y),axis=-1)
 for c in paths:
  area=cv2.contourArea(c)/zoom**2
  if area<.037:continue
  xy=(c[:,0].astype(float)+.5)/zoom-.5
  xy[xy[:,0]<0.,0]=0.;xy[xy[:,1]<0.,1]=0.
  border=(xy[:,0]<=0.)|(xy[:,1]<=0.)|(xy[:,0]>=w-1.)|(xy[:,1]>=h-1.)
  val=uv(solve,xy)
  amt=(gate-val[:,0])/(.0001+val[:,1]**2+val[:,2]**2)
  shift=amt[:,None]*val[:,1:3]
  xy+=np.clip(shift,-.49,.49)*(~border)[:,None]
  # Keep arcs reversible while the grazing shadow turns.
  for _ in range(6):
   xy=(np.roll(xy,1,axis=0)+2.*xy+np.roll(xy,-1,axis=0))*.25
  crv=uv(P,xy[::2])
  v.path(pathxy(crv,True),color,0.,a*S(area,.11,4.31))
def belly(m,f,which,k):
 if k<.001:return
 z=sample(2,which,f)
 front=cage.torso(m,np.linspace(-285.,314.,145),np.linspace(.21,1.,64),True)
 surface=cage.coordinates(m,front);v=m.v
 with v.at():
  v.clipshape(m.outline)
  cut(v,surface,z,.186,0xff406fbc,.081*k)
  cut(v,surface,z,.454,0xff314f94,.249*k)
def knots(m,i,x,y):
 x=np.array(x);y=np.broadcast_to(y,x.shape)
 r=y[:,None]
 a=cage.bern([(-21,11,0),(-43,121,63),(260,305,-7),(314,260,-42)],x)
 b=cage.bern([(4,-19,-8),(117,-6,-19),(248,217,-11),(314,260,-42)],x)
 side=cage.bern([(4,-19,-8),(-8,-17,-6),(-18,-11,-8),(-21,11,0)],y)
 k=(1.-x[:,None])**3
 q=b*(1-r)+a*r+k*(side-((1.-r)*[4.,-19.,-8.]+r*[-21.,11.,.0]))
 q[:,2]+=y*(1.-y)*37.*(1.-x**3)
 return cage.coordinates(m,cage.finbase(m,i,q))
def slip(m,i,vline,inner,outer,c,a):
 if a>.002:m.v.path(pathxy(np.r_[knots(m,i,vline,outer),knots(m,i,vline,inner)[::-1]],True),c,.0,min(1.,a))
def light_area(channel,f):
 # Interpolate only the exposed fraction. Smooth over a millimetre
 # of travel to avoid shimmer in the last row of the tangent.
 return np.clip(sum(w*float(sample(1,channel,min(10165.,max(9987.,f+j))).mean())for j,w in
  ((-2,.142),(-1,.176),(0,.364),(1,.176),(2,.142))),0.,1.)
def shadow(m,f,key,k,mirror):
 v=m.v
 occ=light_area(key,f)
 # Keep the optical path length while thinning the shadow into one cel.
 # A longer arc runs down the underwater edge. Pin both ends off the ink.
 q=float(np.clip(occ,.08,.994))
 y=np.linspace(.0,1.,86)
 boost=1.-np.clip((q-.69)*2.16,.0,.981)
 shape=.301+.082*np.sin(.94*pi*y)-.688*y**.92
 curve=np.minimum(1.,q+boost*shape)
 x=np.r_[curve,np.linspace(curve[-1],.0,52),np.zeros(15),np.linspace(.0,curve[0],51)]
 yy=np.r_[y,np.ones(52),np.linspace(1.,.0,15),np.zeros(51)]
 v.path(pathxy(knots(m,1,x,yy),True),0xff1c4288,0.,.415*k)
 # Sky seen along the narrow edge. Match the thickness of the stripe
 # on her collar and don't add another line around the whole figure.
 u=np.linspace(.071,.998,108)
 b=np.sin((u-.071)*pi/.927)**2
 a=1.-b*(.059+.071*u)
 slip(m,1,u,a,1.089,0xff9bc8eb,.416*k)
 if mirror:
  breath=1.-S(f,10072.,10121.)
  tc=.44*q+.128
  h=np.linspace(tc,.991,90)
  l=np.sin(pi*(h-tc)/(.991-tc))
  slip(m,1,h,.032-.024*l,.032+.014*l,0xfffee7bc,.817*k*breath)
def silver(m,f,k):
 p=light_area(6,f)
 r0=.019+.92*np.clip(p,.0,.99)
 r=np.linspace(r0,.998,72)
 x=(r-r0)/(.998-r0)
 a=np.maximum(.0,np.sin(x*pi))**.588
 P=knots(m,-1,r,.888)
 i=int((f-9987.)*.5)
 near=((f-9987.)*.5)-i
 moon=geometry()[2]
 c=(moon[i]*(1.-near)+moon[i+1]*near)[:2]
 ray=np.exp(-np.maximum(.0,np.linalg.norm(P-c[None],axis=1)-74.)**2/346.**2)
 d=a*(.086+.185*ray)
 cold=1.-S(f,10081.,10130.)
 rim=0xfff8d488
 slip(m,-1,r,1.-d,1.065,rim,.712*k*cold)
 slip(m,-1,r,1.-d*.65,1.063,0xfffef8df,.914*k*cold)

def install():
 base=Whale.fin
 if getattr(base,'_pearl243',False):return
 @wraps(base)
 def light(m,i):
  f=m.v.t*60.
  k=phase(f)
  if look=='0'or type(m)is not Whale or k<.0003:return base(m,i)
  if i<0:belly(m,f,0,k*.957)
  q=copy(m);q.v=copy(m.v)
  orig=m.v.path
  def pen(path,c,sw=0.,a=1.):
   if sw==q.stroke and c==q.ink:
    with m.v.at():
     m.v.clipshape(path)
     if i==1:shadow(m,f,0,k*.876,True)
     else:silver(m,f,k)
   return orig(path,c,sw,a)
  q.v.path=pen
  return base(q,i)
 light._pearl243=True
 Whale.fin=light
