"""The first response to the mirror. Both soles stay put. Fabric is carried by
the waistband and by two independently timed grips. Behind the moving hem the
knees are extended to allow the dress to clear them without stretching the legs.
"""
from stagebody import *
from acting_curves import Curve
WAIST=local(491,635,4)
NECK=local(483,302,-2)
LS,LE,LW,LP=(local(*p) for p in [(359,381,44),(348,595,-28),(247,768,77),(191,829,97)])
RS,RE,RW,RP=(local(*p) for p in [(584,398,-32),(600,618,-113),(726,765,-5),(795,804,11)])
SKIN=0xfffdf2e1
HAIR=0xff152545
# A hold is a deliberate acting beat. The feet arrive before the hands.
shift=Curve(-.24,11,.163,9,.72,-22,1.123,-32,1.422,-32,2.20,12,2.56,8,3.26,-10,3.68,-10)
nod=Curve(-.21,.17,.13,.143,.74,.953,1.39,1.02,1.54,.98,2.042,-.127,2.344,.043,2.76,-.035,3.44,.126)
look=Curve(-.17,-1.3,.21,-1.66,.797,-4.36,.938,-3.8,1.26,1.6,1.42,2.3,1.91,-.35,2.87,2.65,3.43,-.3)
lift=Curve(-.416,.01,.222,.045,.331,0,.921,1.06,1.144,.95,1.53,.957,2.198,.271,2.39,.355,2.88,.089,3.39,.144)
rise=Curve(-.416,.05,.431,0,1.17,.918,1.397,1.09,1.764,1.017,2.449,.314,2.616,.365,3.162,.134,3.45,.155)
def pose(t):
 w=shift(t);down=nod(t)
 H=WAIST+vec(w,9*down-4*event(t,1.7,1.07),3.7*sin(t*3))
 pelvis=Bone(WAIST,Rxyz(1.76*down,-.119*w,-.088*w),H)
 chest=Bone(WAIST,Rxyz(-2.93*down,.153*w,.059*w-.58*down),H)
 head=chest.joint(NECK,Rxyz(-11.6*down,look(t),10.15*down-2.17*sin(2.88*t)))
 left,right=lift(t),rise(t)
 # The wrists describe circular arcs toward the folds. The far grip
 # lifts a few drawings later and recedes further into perspective.
 L=LW+vec(.622*w-25*left,-33.5*left+.1*w+4*down,20*left)
 Rw=RW+vec(.497*w+27*right,-52*right+.081*w+4*down,28*right)
 A= bend(LS,LE,LW,chest(LS),L)
 B= bend(RS,RE,RW,chest(RS),Rw)
 return pelvis,chest,head,A,B

def edges(v,img):
 # The upper layer includes the two little pleat breaks at the front.
 path=shape((0,0),(1024,0),(1024,1175),(579,1171),(563,1151),
    (552,1145),(521,1156,485,1165,461,1162),
    (444,1161,432,1157,427,1154),(426,1149),
    (412,1147,392,1151,361,1149),(350,1167),(0,1176),())
 v.clipshape(path)
 v.c.drawImage(img,0,0)
def legs(v,img):
 # These two bands can be revealed under the moving double hem.
 # Each contour continues its own tangent and stroke width into the calf.
 for xa,xb,xc,xd,xe,xf,xg,xh,wa,wb in [
   (378,374,366.1,361.06,451,448,438.9,432.90,4.13,4.89),
   (455,471,486.1,492.42,527,543,555.8,568.34,4.14,4.42)]:
  back=(xc,1152,xb,1100,xa,1043)
  front=(xf,1100,xg,1152,xh,1182)
  q=shape((xa,1043),(xe,1043),front,(xh+2,1193),(xd-2,1193),(xd,1182),back,())
  v.path(q,SKIN)
  v.path(shape((xd,1182),back),HAIR,wa)
  v.path(shape((xe,1043),front),HAIR,wb)
 with v.at():
  v.clip(0,1182,1024,354)
  # Replace everything below this point with the two finished stocking cels.
  v.c.drawImage(img,0,0,sk.SamplingOptions(),sk.Paint(BlendMode=sk.BlendMode.kSrc))
def response():
 # A softly damped pendulum under the folds. Drive it only from the
 # measured anchors. The solver runs independently of display framerate.
 a=1/320
 pos=[];drives=[]
 for t in np.arange(-.8,4.1,a):
  pelvis,chest,head,l,r=pose(t)
  drivers=np.stack((pelvis(WAIST)-WAIST,l[1](LP)-LP,r[1](RP)-RP))
  if not pos:b=drivers.copy();vel=b*0
  omega=np.array((8.25,11.55,10.73))[:,None]
  vel+=a*((drivers-b)*omega**2-2*.626*omega*vel)
  b+=vel*a
  pos.append(b.copy());drives.append(drivers)
 return np.stack(pos),np.stack(drives)
@lru_cache(maxsize=1)
def dynamics():return response()
def waves(t):
 sway,root=dynamics()
 f=min(len(root)-1.1,max(0,(t+.8)*320))
 i=int(f)
 return lerp(sway[i]-root[i],sway[i+1]-root[i+1],f-i)
def anchor_map(x,y):
 # Any point on the pleat pinched by the fingertips is carried rigidly
 # by the forearm until the cloth leaves the small contact patch.
 gripL=np.hypot(.94*(x-193),.92*(y-829))
 gripR=np.hypot(.93*(x-796),.88*(y-805))
 return smooth(gripL,247,71),smooth(gripR,255,82)
def arm_gaps(y):
 return (np.interp(y,[553,575,604,637,667,697,726,763,792,813,822],[405,393,384,388,366.5,345,322,297,278,254,233]),
         np.interp(y,[550,585,610,625,633,643,655,673,695,715,739,767,793,808,816],[594,589,581,572,571,573,578,590,602,620,640,663,684,701,712]))
def channels(alpha,V):
 # The negative space between sleeve and dress narrows to 9 texels.
 # Two dedicated mesh lines down each gap keep the skin on one side and
 # cotton on the other. All of that movement is in transparent material.
 if V is None:
  alpha[490:904,123:881]=255
  return
 x,y=V.T
 midx=116+np.array([0,12,18,20,21,22,25,36,44,52,58,61,62,63,64,67,76,83,87])*(902-116)/87
 for row in np.unique(y[(y>490)&(y<1015)]):
  keep=y==row
  first,second=arm_gaps(row)
  targets=[116,first*.78+116*.22-17,first-28,first-10,first-2,first+2,first+24,
           *[lerp(first+24,second-38,m) for m in (.31,.56,.79)],
           second-38,second-11,second-2,second+2,second+10,second+43,second*.56+902*.44,second*.25+902*.75,902]
  k=S(row,490,560)*(1.-S(row,819,1015))
  x[keep]=lerp(x[keep],np.interp(x[keep],midx,targets),k)
class Top(Material):
 def __init__(self,img):
  super().__init__(matte(img,edges),(116,0,902,1184),9,channels)
  self.faceset=Expression('fitting',self.image)
  x,y=self.x,self.y
  head=.88*((x-469)/117)**2+.90*((y-179)/160)**2
  self.skull=local(x,y,-12+104*np.exp(-head))
  self.neck=smooth(y,334,277)
  self.curls=smooth(abs(x-471),77,191)*smooth(y,333,257)
  self.hair_delay=smooth(abs(x-464),71,219)
  self.chest=local(x,y,np.clip((503-x)*.264,-33,44)+18*np.sin(y*.008))
  self.pelvis=local(x,y,4)
  self.mid=smooth(y,553,689)
  self.chignon=smooth(y,364,300)
  self.breeze=smooth(x,624,808)*smooth(y,367,405)*smooth(y,497,470)
  self.air=smooth(y-.22*(x-546),385,418)
  self.limb=[]
  # Each sleeve belongs to the upper arm. At the cuff it is held
  # by the elbow joint rather than by the turning chest.
  for sign,xs,ys,rig in [
   (-1,[396,404,389,378,362,341,305,273,233],[400,526,571,616,661,699,748,787,822],(LS,LE,LW,LP)),
   (1,[566,578,568,564,574,586,605,631,664,711],[437,520,580,622,658,682,710,741,779,813],(RS,RE,RW,RP))]:
   sh,el,wr,hand=rig
   wide=np.interp(y,[401,522,575,614,640,677,745,814],[74,42,26,26 if sign>0 else 12,19,11,14,15])
   gap=arm_gaps(y)[0 if sign<0 else 1]
   Kgap=smooth(y,565 if sign<0 else 622,599 if sign<0 else 650)*smooth(y,856,810)
   off=(x-np.interp(y,ys,xs))*sign
   k=lerp(smooth(off,-wide,wide),smooth((x-gap)*sign,-1.95,1.95),Kgap)
   k*=smooth(y,sh[1]+16,sh[1]+165)
   if sign==1:k*=1.-.9*smooth(y,554,491)*smooth(x,594,671)
   elbow=smooth(y,el[1]-51,el[1]+45)
   depth=np.interp(y,[sh[1],el[1],wr[1],hand[1]],[sh[2],el[2],wr[2],hand[2]])
   self.limb.append((local(x,y,depth),k,elbow))
  self.handL,self.handR=anchor_map(x,y)
  # The grip lies at the same coordinates on the skin and on the skirt.
  self.pin=smooth(y,689,766)
  self.drape=smooth(y,660,1128)
  self.fall=smooth(y,853,1075)
  self.scores=smooth(abs(x-492),76,310)
  self.side=smooth(x,394,554)
  self.left=smooth(x,426,201)
  self.right=smooth(x,544,793)
  rad=(x-490)/(97+np.maximum(0,y-608)*.53)
  self.pitch=rad
  self.fold=np.sin(rad*15+.58)
  depth=34+65*self.drape-(35+74*self.drape)*np.minimum(1,rad*rad)+self.fold*(5+26*self.drape)
  self.cloth=local(x,y,depth)
  edge=np.interp(x,[122,245,327,357,424,546,585,650,736,889],[836,828,788,733,661,658,709,759,809,834])
  self.dress=smooth(y,edge-40,edge+31)
  self.dress=np.maximum(self.dress,smooth(y,602,746)*(1-smooth(abs(x-490),62,153)))
  # The blue slot between forearm and dress is air. Interpolate there.
  self.dress*=1.-np.maximum(self.limb[0][1],self.limb[1][1])*smooth(y,844,811)
  self.legswing=smooth(abs(rad),.103,1.)
 def place(self,t):
  x,y=self.x,self.y
  pelvis,chest,head,A,B=pose(t)
  T=lerp3(chest(self.chest),pelvis(self.pelvis),self.mid)
  # Head inclination and a little asymmetric follow-through in the ends.
  H=head(self.skull)
  phase=5.2*t-2.62*self.hair_delay+.0045*y
  k=self.curls
  H[:,0]+=k*(7.3*sin(4.9*t)+3.3*np.sin(phase))
  H[:,1]+=k*(8.4*np.sin(phase)-5*sin(3.8*t))
  H[:,2]+=k*12*np.cos(phase+.47)
  T=lerp3(T,H,self.neck)
  arms=[]
  for (V,k,elbow),(upper,fore,*_) in zip(self.limb,[A,B]):
   move=lerp3(upper(V),fore(V),elbow)
   arms.append(move)
   T=lerp3(T,move,k)
  # The anchored end of the red scarf stays on the knot.
  angle=5.41*t-.0143*(x-590)-self.air*.79
  T[:,0]+=self.breeze*5.13*np.sin(angle-.85)
  T[:,1]+=self.breeze*(12.5*np.sin(angle)+4.2*np.sin(9.49*t-.022*x-self.air*.84))
  T[:,2]+=self.breeze*18*np.cos(angle)
  # In the skirt the out-of-plane movement of the narrow pleats reaches
  # its peak only after the wrists have stopped lifting.
  k=self.drape;fall=self.fall;near=self.side
  lag,lagl,lagr=waves(t)
  pelvisBase=pelvis(self.cloth)
  center=pelvisBase-self.cloth
  D=lerp3(center, .385*center+.52*(pelvis(WAIST)-WAIST),k)
  pullL=A[1](LP)-LP;pullR=B[1](RP)-RP
  D=lerp3(D,pullL,self.left*smooth(y,653,822))
  D=lerp3(D,pullR,self.right*smooth(y,653,814))
  D+=.74*lerp3(np.broadcast_to(lag,D.shape),lerp3(lagl,lagr,near),self.scores)*k[:,None]
  D[:,1]-=k*(7.14*lift(t)+8.1*rise(t))*(1.-self.scores)
  D[:,0]+=fall*(7*np.sin(4.08*t-2*self.pitch)+2.6*np.sin(5.67*t+3.43*self.pitch))
  D[:,2]+=k*(21.8*np.sin(4.08*t-1.51*self.pitch)+13.2*self.fold*sin(3.05*t))
  P=lerp3(T,self.cloth+D,self.dress)
  for arm,hand in zip(arms,[self.handL,self.handR]):
   P=lerp3(P,arm,hand*self.pin*(1.-.92*self.fall))
  return P
class Lower(Material):
 def __init__(self,img):
  super().__init__(matte(img,legs),(270,1024,771,1536),12)
  x,y=self.x,self.y
  self.raw=local(x,y,np.where(x<465,13.,-24.))
  self.weight=smooth(y,1374,1060)
  self.side=smooth(x,470,439)
 def place(self,t):
  V=self.raw.copy()
  V[:,0]+=self.weight*(shift(t)*(.33-.09*self.side)+nod(t)*.8)
  V[:,1]+=self.weight*(4.1*nod(t)+.12*shift(t)*(1.-self.side))
  V[:,2]+=self.weight*(19*nod(t)+self.side*6.04*sin(t*2.17))
  return V
@lru_cache(maxsize=1)
def materials():
 from seamstress import drawn
 im=matte(imagefile('fitting'),drawn)
 return Lower(im),Top(im)
def put(v,w,h,paint,sampling):
 t=v.t-116.917
 lower,upper=materials()
 with v.at(0,0,w/1024,0,h/1536):
  lower.draw(v.c,lower.place(t),lower.image,paint,sampling)
  upper.draw(v.c,upper.place(t),upper.faceset(v.t),paint,sampling)
