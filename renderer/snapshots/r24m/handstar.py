"""She draws the cat closer and flicks a star on the guitar pickup.
The far arm is drawn in the camera plane. Each finger has its own
3-D pose and we use the same rounded ink taper as the laughing hands.
"""
from paper import *
from crownhand import vec,norm,perp,cubic,sine,cosine,inkfinger as nib
from types import SimpleNamespace as Pose
from acting_curves import Curve as K
INK=0xff162749
LENGTHS=np.array([[35.,23.,18.],[39.,25.,20.],[35.,24.,18.],[28.,18.,15.]])
ORIG=np.array([[66.,-27.,-2.],[72.,-9.,-4.],[66.,9.,-2.],[57.,26.,3.]])
def fingers(x):
 tilt,roll,slant,size=x[:4]
 u=vec(-cosine(tilt),-sine(tilt),0)
 n=vec(-sine(tilt),cosine(tilt),0)
 z=vec(0.,0.,1.)
 b=cosine(slant)*u+sine(slant)*z
 angle=cosine(slant)*z-sine(slant)*u
 w=cosine(roll)*n-sine(roll)*angle
 f=sine(roll)*n+cosine(roll)*angle
 origin=np.array([149.,230.,0.])
 base=origin+size*ORIG@np.stack([b,w,f])
 ph=np.deg2rad(x[4:20].reshape((4,4)))
 out=ph[:,0,None]
 dirs=np.cos(out)*b+np.sin(out)*w
 e=ph[:,1:,None]
 group=np.cos(e)*dirs[:,None,:]+np.sin(e)*f
 F=np.concatenate((base[:,None,:],base[:,None,:]+np.cumsum(group*size*LENGTHS[...,None],axis=1)),axis=1)
 a,c=np.deg2rad(x[20:].reshape(3,2)).T
 L=np.array([28.,26.,22.])*size
 Q=np.stack([np.cos(c)*np.cos(a),np.cos(c)*np.sin(a),np.sin(c)],axis=1)@np.array([b,w,f])
 v=origin+size*(b*16-w*12+f*8)
 T=v+np.vstack([np.zeros(3),np.cumsum(Q*L[:,None],axis=0)])
 return Pose(O=origin,b=b,w=w,f=f,F=F,T=T)
def project(p):
 o=(341.,310.)
 return (p[...,:2]-o)/(1.-p[...,2:]/4843.)+o
# The shoulder and wrist lead different parts of the arc. The last
# two fingers are still curling while the index is pointing up.
SHOULDER=K(145.14,-13.,145.393,-10.,145.81,-2.8,146.108,1.4,146.4,-3.,
           146.733,-10.,146.98,-6.,147.322,3.5,147.432,5.3,147.78,-.3,148.28,-9.)
ELBOW=K(145.2,-4.,145.597,-2.,145.987,3.,146.184,5.,146.569,.3,
        146.83,8.,147.141,2.,147.37,5.59,147.496,10.8,147.91,1.,148.32,-3.)
WRIST=K(145.17,-12.,145.66,-6.5,146.164,5.,146.55,-3.3,146.878,4.7,
        147.246,-6.3,147.365,-1.,147.533,16.,147.697,11.,148.086,-5.,148.46,-11.)
EXTEND=K(145.17,.19,145.91,.69,146.184,.79,146.72,.16,147.113,.46,147.333,.83,
         147.404,.72,147.513,1.,147.818,.44,148.274,.15)
SOFT=K(145.157,.14,145.937,.602,146.324,.54,146.87,.11,147.134,.28,
       147.453,.617,147.83,.51,148.266,.19)
def grip(t):
 k=SOFT(t)
 e=EXTEND(t)
 roll=56.2+5.6*sin(3.7*(t-145.66))
 push=3.68*event(t,147.35,.116)
 i=SOFT(t-.063);j=SOFT(t-.13)
 X=np.array([30.292,roll,-12.21,.921,
      -11.,-5.-5*e+3*k+.61*push,18.-11*e+.82*push,3.-14.*e+push,
      3.,28.-12.*k,60.-17.*k,54.-21.*k,
      8.,41.-8.*i,92.-26.*i,92.-23.*i,
      13.,37.-12.*j,99.-20.*j,111.-31.*j,
      -29.27,46.32-3*k,3.76,16.05,9.89,-5.37])
 q=fingers(X)
 # Retain a triangular interval between the middle and ring fingers.
 # The thumb turns out from its base and overlaps the ring finger.
 ang=-(5.64-4.11*k)
 base=q.T[0,:2].copy()
 q.T[:,:2]=np.array([base+spin(x-base,ang) for x in q.T[:,:2]])
 return q
def spin(q,a):
 x,y=q
 return np.array([x*cosine(a)-y*sine(a),y*cosine(a)+x*sine(a)])
W=np.array([149.,230.])
E=np.array([246.,292.])
A=np.array([396.,375.])
class Stroke:
 def __init__(self,t,angular=None):
  self.a,self.b,self.c=angular if angular else (SHOULDER(t),ELBOW(t),WRIST(t))
  self.elbow=self.upper(E)
  self.wrist=self.fore(W)
  self.bones=grip(t)
 def upper(self,p):return A+spin(p-A,self.a)
 def middle(self,r):return self.elbow+spin(np.array(r),(self.a+self.b)*.5)
 def fore(self,p):return self.elbow+spin(p-E,self.b)
 def hand(self,p):return self.wrist+spin(p-W,self.c)
 def fingertip(self):return self.hand(project(self.bones.F[0,-1]))
TONE=0xfffef1e1
def curves(f,i):
 z=2.27 if i in (2,3) else 2.22 if i!=-1 else 2.32
 a,b=nib(f*z,i)
 return [tuple(np.array(u)/z) for u in a],[tuple(np.array(u)/z) for u in b]
def blendarm(p):
 P=p.bones
 def tohand(Y):
  flat=project(Y).reshape(-1,2)
  return np.array([p.hand(y) for y in flat]).reshape((*Y.shape[:-1],2))
 F=tohand(P.F)
 T=tohand(P.T)
 fingers0=[curves(f,j) for j,f in enumerate(F)]
 a,b=curves(T,-1)
 i=fingers0[0][1]
 x1=p.hand(W+(10.,-16.))
 x2=p.hand(W+(-10.,16.))
 nh=norm(F[0,0]-F[0,1])
 high=np.array(i[-1][-2:])
 edge=np.array(a[2][-2:])
 little=np.array(fingers0[-1][0][1][-2:])
 m=p.middle((12.,-21.))
 n=p.middle((-13.,21.))
 uv=spin((46.,26.),.5*(p.a+p.b))
 tube=shape(tuple(p.upper((421.,352.))),
      cubic(p.upper((335.,316.)),m+uv,m),
      cubic(m-.72*uv,p.hand((174.4,222.25)),x1),
      cubic(p.hand((131.,199.)),high+nh*22.,high),
      cubic(high-nh*7.+(3.,4.),F[1,0]+(-12.,-8.),little),
      tuple(edge+spin((-2.,4.),p.c)),
      cubic(edge+spin((13.,9.),p.c),p.hand((117.,244.)),x2),
      cubic(p.hand((150.,247.)),n-.68*uv,n),
      cubic(n+uv,p.upper((351.,383.)),p.upper((398.,413.))),())
 return tube,fingers0,(a,b)
def taper(v,x,k,y,l=1.4):
 x,y=np.array(x),np.array(y);k=np.array(k)
 h=perp(norm(y-k))*l
 v.curve([tuple(x),(*tuple(k+h*.79),*tuple(y+h)),tuple(y-h),
               (*tuple(k-h*.79),*tuple(x)),()],INK)
def linework(v,p):
 form,edges,th=blendarm(p)
 for a,b in [*edges,th]:
  form=sk.Op(form,shape(*(a+b[1:]+[()])),sk.PathOp.kUnion_PathOp)
 v.path(form,TONE)
 # Small palm creases and a single seam under the reaching index.
 a,b=edges[1];A=np.array(a[0])
 taper(v,A+(2.,-1.),a[1][2:4],a[1][-2:],1.55)
 v.curve([a[1][-2:],a[2]],INK,2.9)
 a,b=edges[0];A=np.array(a[0])
 taper(v,A+(5.,4.),a[1][:2],a[1][-2:],1.65)
 v.curve([a[1][-2:],a[2]],INK,2.72)
 a,b=edges[2]
 v.curve([a[1][-2:]]+a[2:4],INK,3.06)
 a,b=th
 v.curve(a+b[1:]+[()],TONE)
 v.curve([a[3][-2:]]+a[4:]+b[1:4],INK,3.48)
 taper(v,np.array(a[3][:2])+spin((8.,1.),p.c),a[3][:2],a[3][-2:],1.65)
 taper(v,np.array(b[5][-2:])-(5.,.5),b[4][:2],b[3][-2:],1.6)
 v.path(form,INK,3.48)
 return form

NOSE=K(145.22,.22,145.585,.87,145.959,.37,146.28,.29,
       146.87,1.,147.279,.78,147.589,1.,147.815,.63,148.021,0.,148.32,.1)
@lru_cache(3)
def armhole(t=146.8):
 h=NOSE(t)
 return shape((-42.,38.),(203.,38.),(333.,250.),(350.,301.),
              (356.,312.),(373.,337.),(379.,375.),(382.,423.),(396.,431.45),
              (392.,439.-3*h,388.5,446.-4.9*h,382.,447.55-3.5*h),
              (367.,449.-3.8*h),(351.,420.),(274.,380.),(187.,364.),(-66.,310.),())
@lru_cache(None)
def opening():
 return shape((-127.,-95.),(344.,-95.),(344.,313.6),
              (363.,326.,371.,373.,367.,390.),
              (364.,407.),(341.,464.),(-250.,421.),())
def trace(v,p):
 # Keep the far lip visible when her elbow lowers. On the other side
 # the rim follows the back of the sleeve until it passes the arm.
 v.curve([(336.,333.),(336.,317.,342.,306.,351.,307.),
          (357.,307.,361.,310.,366.,312.),
          (373.,320.,383.,342.,385.,376.),
          (384.,398.,396.5,424.,400.,430.),
          (394.,433.,383.,434.,375.,430.),(361.,411.,338.,367.,336.,333.),()],TONE)
 v.curve([(336.,333.),(336.,317.,342.,306.,351.,307.),
          (356.,307.,361.,310.,366.,312.5)],INK,3.74)
 v.curve([(335.1,331.),(338.,315.,345.,309.,351.,317.),
          (366.,331.,383.7,385.,374.7,422.8),
          (359.7,415.7,353.7,396.,345.73,376.8),
          (341.,362.,335.,349.,335.1,331.),()],INK)
 v.curve([(343.4,370.),(356.,406.,364.3,426.8,375.2,432.7),
          (379.,434.6,388.,435.,399.62,431.6),
          (399.9,428.4),(390.,430.48,381.,430.84,378.5,428.9),(366.4,419.,353.,385.,352.,376.),()],INK)
 with v.at():
  v.clipshape(opening())
  return linework(v,p)
