"""A distant answering gesture for the passenger. The same finger
lengths and tapers as the close-up, aligned with the tip and wrist in
the original exposure. Build the wrist, palm and contour in one pass."""
from paper import *
from dataclasses import dataclass
import indicate as ind
import handstar as bones
from handstar import norm,perp,taper,cubic
from floret30 import pulse
from types import SimpleNamespace
INK=ind.INK
SKIN=ind.SKIN
old=ind.draw
@dataclass(frozen=True)
class Pose:
 roll:float=65.
 slant:float=-12.
 others:tuple=(1.,34.,78.,99.,5.,43.,99.,118.,12.,48.,124.,139.)
 thumb:tuple=(-36.,31.,-18.,12.,.0,1.)
 scale:float=1.
 slim:float=1.
 follow:float=1.
 index:tuple=(-7.,-6.8,4.4,-4.5)
profiles={
 1:Pose(),
 2:Pose(50.,-10.,(2.,24.,66.,76.,8.,31.,92.,109.,12.,43.,101.,122.),(-37.,31.,-16.,7.,-2.,-4.),.99,1.),
 3:Pose(70.,-11.,(2.,36.,99.,135.,4.,35.,107.,145.,8.,44.,118.,149.),(-31.,34.,-8.,22.,-1.,6.),.97,1.05),
 4:Pose(52.,-7.,(1.,42.,101.,117.,8.,43.,103.,139.,12.,48.,118.,154.),(-37.,23.,-11.,7.,6.,-4.),1.,1.),
 5:Pose(62.,-17.,(3.,28.,65.,95.,7.,36.,91.,106.,11.,45.,124.,144.),(-33.,26.,-10.,15.,-3.,-3.),.98,1.04),
 6:Pose(54.,-14.,(1.,34.,75.,110.,6.,38.,99.,133.,13.,43.,116.,149.),(-41.,21.,-15.,6.,-13.,-6.),1.,.96),
 7:Pose(67.,-6.,(-3.,17.,53.,64.,3.,29.,71.,89.,12.,44.,91.,119.),(-29.,22.,-13.,15.,-3.,-6.),1.01,1.04),
 8:Pose(68.,5.,(-1.,27.,71.,91.,4.,38.,83.,119.,8.,39.,86.,140.),(-31.,26.,-4.,14.,-2.,-9.),.99,1.1),
}
fits={9:[65.6477,-8.2454,8.7496,56.7159,153,188,11.8851,52.587,148.5035,188.2788,11.9904,58.3448,162.9388,189.1055,-53.6823,36.1563,-37,32.3146,22,-12.4102,-9.0271,3.0607,7.1831,1.4134],10:[64.4048,-7.7726,-0.2041,41.4282,119.6423,167.9223,5.2242,42.8034,123.3165,153.6215,14.202,55.3426,135.1726,169.5853,-39.8907,35.9652,-23.4573,13.8217,4.3789,15.4571,-9.2009,0.8504,6.3209,0.1345],11:[74,-9.413,3.0699,45.9413,140.0069,169.2021,4.3246,51.4599,143.3716,159.0636,9.1271,54.1528,149.4458,177.3808,-49.0534,24.1505,-37,34.3698,22,0.6137,-9.4103,5.2837,8.8003,3.1926],12:[74,-10.0323,3.6651,48.1766,132.5043,175.5953,7.558,50.7343,129.1331,180.6488,7.9856,50.6318,148.4234,163.0166,-44.8316,24.333,-27.7783,21.165,9.3821,6.9943,-10.0648,1.7235,7.1528,1.4007],13:[71.8135,-10.4867,0.3883,31.7229,111.075,116.3346,3.3035,39.0444,117.5443,145.4792,6.505,51.482,129.7122,159.6875,-43.2768,27.9825,-29.3588,7.8046,21.848,3.6802,-10.8158,-0.4782,5.8128,0.242],14:[72.5393,-9.0292,-0.5312,20.2651,92.0312,112.2359,0.7916,33.3493,101.4654,121.973,14.9864,43.8175,128.245,161.5307,-50.4008,27.7571,-28.1362,13.2004,3.6903,-1.7946,-10.3974,-1.6914,5.4152,-0.3663],15:[72.9316,-8.503,-0.2791,23.002,96.345,92.5014,2.9825,30.3317,94.4743,107.3678,9.4498,44.3093,118.9773,148.5297,-55.02,30.6089,-22.5285,14.7177,7.6871,0.3908,-10.0942,-0.3437,5.9441,0.2805],16:[68.5916,-7.7482,-3.2761,20.6278,81.0733,90.6159,1.2713,20.1124,86.7153,96.8911,8.341,38.8945,105.9464,111.2654,-42.5344,37.1907,-20.6481,8.9796,8.0226,6.6919,-9.2444,1.199,6.6281,0.6111]}
fits.update({25:[71.8658,-12.5299,8.2314,40.0277,124.2056,164.1824,8.3423,48.7028,125.7955,173.2015,11.4234,53.8038,142.8475,183.9849,-49.7245,30.6031,-33.1244,22.666,22,-3.2815,-10.9368,1.3819,6.9086,1.2193],26:[66.7515,-8.2669,5.3966,36.7194,120.8912,153.2889,6.6832,43.5827,127.5825,168.979,11.65,53.9864,157.0793,164.9855,-42.3841,34.5863,-31.2146,22.4488,6.0115,-4.6499,-9.272,1.565,6.7024,0.6891],27:[71.4212,-9.4027,11.4191,41.4692,130.6698,154.7515,1.3891,52.8446,131.8202,166.3653,10.0667,59.7912,157.0591,181.2159,-47.2129,35.5243,-37,18.3325,22,-10.7046,-9.9386,1.3489,6.7601,1.0183],28:[70.9272,-9.798,1.566,43.2825,113.4533,154.2138,9.4231,53.0852,127.7846,156.3483,15.8708,57.5263,157.9267,183.2551,-50.9864,26.8332,-37,26.7052,3.1298,-5.1969,-9.9969,1.5891,6.8649,1.1198],29:[71.7366,-13.3954,7.4351,30.718,119.7156,139.9853,7.3807,46.4573,131.6104,160.8,11.8103,50.1757,147.2728,189.3254,-58,20.3291,-37,26.3796,22,-1.9173,-12.3671,-0.1647,5.7533,0.5835],30:[74,-13.1463,3.2788,29.0762,106.7433,110.5813,3.8424,30.3562,109.7391,116.4303,13.2803,40.774,123.6772,151.8081,-51.1063,27.3491,-37,15.3668,-1.6678,4.2907,-11.5897,0.2169,6.3357,0.8393],31:[74,-10.8198,1.8041,34.1009,111.1676,126.0838,0.8441,39.3384,112.7122,136.2876,9.8793,50.8529,117.6476,147.3692,-44.2657,29.7901,-24.1559,18.1068,1.2177,-0.815,-10.8946,-0.2002,6.0552,0.537],32:[74,-10.123,7.6849,22.5239,106.7795,96.7578,0.3939,35.4446,99.7321,125.4828,11.1921,45.7047,116.6428,155.6961,-44.6916,33.113,-21.7078,11.9604,-4.879,2.8838,-10.5906,-0.9731,5.8268,0.1221],33:[73.006,-10.3599,2.6412,23.5686,96.3426,108.3268,-0.0423,31.671,95.8629,124.4362,15.0203,39.0346,122.1425,157.07,-46.3743,26.8219,-19.8722,12.792,-3.39,4.6263,-10.5282,-1.0753,5.8412,0.0051],34:[68.4771,-7.9089,0.045,27.0402,99.1512,116.245,0.9164,34.6799,102.5983,119.4132,11.5144,44.2321,132.0682,151.2308,-39.282,35.0435,-21.0362,10.2762,-2.0836,-7.0321,-10.069,-1.5831,5.2865,-0.6602],35:[69.7176,-10.7914,0.9529,23.5004,84.63,98.7037,3.3855,29.3623,97.5049,103.7799,9.2205,40.6906,100.6477,149.3071,-41.5126,29.1591,-20.1374,13.8746,-4.8217,6.3922,-10.1962,0.5691,6.5368,0.5536],36:[70.4581,-13.5852,4.0352,22.1201,91.7248,106.7772,5.4069,29.6435,100.3348,120.0978,11.5584,32.0654,136.1402,163.7522,-46.4978,32.1474,-20.493,9.0027,1.6389,11.4799,-11.6044,-0.3764,6.0282,0.3469]})
for key,pick_ in fits.items():
 profiles[key]=Pose(*pick_[:2],tuple(pick_[2:14]),tuple(pick_[14:20]),1.,1.036,.78,tuple(pick_[20:]))
from dataclasses import replace
profiles.update({
 17:replace(profiles[11],roll=66.3,others=(1.,36.,107.,139.,4.,45.,118.,146.,11.,49.,133.,154.),thumb=(-41.,25.,-15.,14.,1.,4.)),
 18:replace(profiles[12],roll=69.1,others=(-2.,28.,89.,116.,1.,35.,104.,136.,7.,42.,112.,148.),thumb=(-41.,28.,-14.,13.,-4.,-2.)),
 19:replace(profiles[12],roll=57.6,others=(-2.,36.,109.,145.,4.,42.,122.,152.,11.,47.,129.,165.),thumb=(-38.,28.,-11.,18.,1.,2.)),
 20:replace(profiles[13],roll=63.1,others=(3.,30.,93.,127.,7.,41.,108.,143.,14.,49.,120.,151.),thumb=(-45.,25.,-17.,9.,-2.,-3.)),
 21:replace(profiles[13],roll=58.,others=(3.,35.,119.,139.,5.,41.,124.,145.,11.,45.,142.,158.),thumb=(-44.,28.,-19.,24.,-2.,10.)),
 22:replace(profiles[14],roll=62.,others=(3.,24.,81.,123.,6.,36.,101.,131.,9.,48.,114.,141.),thumb=(-41.,26.,-14.,7.,-8.,-4.)),
 23:replace(profiles[15],roll=58.,others=(-5.,26.,72.,89.,4.,32.,87.,112.,9.,49.,106.,142.),thumb=(-42.,26.,-14.,9.,-6.,-5.)),
 24:replace(profiles[15],roll=69.3,others=(4.,21.,78.,125.,4.,37.,84.,115.,10.,43.,127.,159.),thumb=(-41.,28.,-11.,16.,1.,-3.)),
})
blend={
 37:(31,26,35,.87,.91,.63,1.,.87),
 38:(31,29,33,.66,.83,.62,.81,.66),
 39:(32,25,35,.811,.88,.57,1.2,.74),
 40:(31,27,16,.72,.87,.79,.84,.42),
 41:(33,26,35,.88,.933,.56,.72,.85),
 42:(31,12,15,.621,.792,.814,.761,.443),
 43:(31,26,35,.87,.91,.63,1.,.87),
 44:(32,25,35,.811,.88,.57,1.2,.74),
 45:(31,25,35,.716,.76,.744,1.11,.641),
 46:(31,26,33,.849,.726,.662,1.08,.76),
 47:(32,27,35,.79,.714,.721,.9,.721),
 48:(31,26,35,.868,.685,.574,.91,.938),
 49:(32,25,35,.811,.88,.57,1.2,.74),
 50:(31,25,35,.716,.76,.744,1.11,.641),
 51:(31,26,35,.87,.91,.63,1.,.87),
 52:(31,26,33,.849,.726,.662,1.08,.76),
 53:(32,25,35,.77,.79,.63,1.03,.65),
 54:(31,26,35,.848,.831,.751,.982,.68),
}
# Final variations of the opening of the hand.
for k,n in [(55,49),(56,54),(57,53),(58,50),(59,54),(60,49)]:
 blend[k]=blend[n]
for k,n in [(61,49),(62,54),(63,53),(64,50),(65,54),(66,49)]:
 blend[k]=blend[n]
for k,n in [(67,49),(68,54),(69,53),(70,50),(71,54),(72,49)]:
 blend[k]=blend[n]
for k in range(73,85):
 blend[k]=blend[k-6 if k<=78 else k-12]
for k in range(85,103):blend[k]=blend[67+(k-85)%6]
for key,(n,*_) in blend.items(): profiles[key]=replace(profiles[n],follow=.0,scale=key)
def play(t,opt,w):
 n,b,c,bias,release,hold,delay,thumb=blend[opt.scale]
 hand=np.array([profiles[n].others,profiles[b].others,profiles[c].others])
 th=np.array([profiles[n].thumb,profiles[b].thumb,profiles[c].thumb])
 def pressure(u):
  # Her hand wraps up as she reaches. First the near knuckle opens,
  # only then do ring and little fingers follow the petal.
  close=(.22+.729*pulse(u,.165,.931,1.31)+hold*pulse(u,1.223,1.381,1.577)+.47*pulse(u,1.977,2.65,2.98))
  front=pulse(u,-.352,.121,.819)*.21+pulse(u,1.372,1.861,2.487)
  return np.array([1.-close*bias-front*release,close*bias,front*release])
 for j in range(12):
  a,b=divmod(j,4)
  tt=t-delay*(.015+.061*a+.022*b)
  w[8+j]=pressure(tt)@hand[:,j]
 tt=t-delay*.05
 w[20:]=th[0]+thumb*(pressure(tt)@th-th[0])
 if opt.scale>=55:
  variant=(int(opt.scale)-55)%6
  off=((-2.9,-1.,-2.,-.5,-3.,0.),(2.,2.,2.,2.,3.,0.),(.4,3.,1.6,3.,2.,1.),(-1.,-2.,-1.,-2.,-2.,.0),(2.5,3.,-1.,.5,2.,.5),(-.3,-1.5,.4,-1.,1.,-.5))[variant]
  w[20:]+=np.array(off)*(.71+.39*pulse(t,1.473,1.85,2.616))
 return bones.fingers(w)
def grip(t,opt):
 w=np.array([36.,opt.roll,opt.slant,1.,*opt.index,*opt.others,*opt.thumb],float)
 if opt.scale in blend:return play(t,opt,w)
 for j in range(3):
  u=t-(.048,.10,.155)[j]
  hold=3.11*pulse(u,.124,.842,1.17)-5.77*pulse(u,.869,1.247,1.527)
  push=(8.67*pulse(u,1.137,1.382,1.657)-14.77*pulse(u,1.438,1.818,2.452)+4.2*pulse(u,1.94,2.614,3.091))
  w[8+4*j:12+4*j]+=opt.follow*(hold+push)*np.array([.083,.45,.92,1.11])*(1.-.09*j)
 w[20:]+=np.array([1.1,-1.78,-3.21,3.3,-1.71,2.])*opt.follow*(pulse(t,1.11,1.406,1.732)-pulse(t,1.414,1.811,2.567))
 return bones.fingers(w)
def vec(z):return np.array((z.real,z.imag))
def complex2(x):return complex(*x)
def mat(z):
 return np.array(((z.real,-z.imag),(z.imag,z.real)))
def curves(joints,i,width=1.):
 a,b=bones.curves(joints/width,i)
 return [[tuple(np.asarray(e)*width)for e in pts]for pts in (a,b)]
def mid(b):
 e,c1,c2,f=np.vstack([b[0],np.reshape(b[1],(3,2))])
 return (e+3.*(c1+c2)+f)*.125
def local(opt):
 # Rigid similarity for the local lens. Index and wrist anchors do not
 # move when the other three phalangeal chains open at different times.
 m=grip(0.,opt)
 start=bones.project(m.F[0])-bones.W
 a,b=curves(start,0,opt.slim)
 anchor=complex2(mid(b))
 tip=ind.I+.91*ind.turn(38.)
 return (tip-ind.W)/anchor
def hand(t,p,opt):
 q=grip(t,opt)
 scale=local(opt)
 frame=mat(scale*ind.turn(p.c));o=vec(p.wrist)
 F=(bones.project(q.F)-bones.W)@frame.T+o
 T=(bones.project(q.T)-bones.W)@frame.T+o
 edges=[curves(f,j,abs(scale)*opt.slim)for j,f in enumerate(F)]
 thumb=curves(T,-1,abs(scale)*opt.slim)
 return SimpleNamespace(F=F,T=T,o=o,p=p,view=frame,scale=scale,edges=edges,thumb=thumb)
def paperarm(h):
 p=h.p
 upper,under=ind.sweep(None,p)
 a=np.asarray(upper[0]);b=np.asarray(under[0])
 x=h.edges[0][1][-1][-2:]
 y=h.edges[3][0][0]
 first=norm(h.F[0,1]-h.F[0,0])
 last=norm(h.F[-1,1]-h.F[-1,0])
 ray=vec(ind.turn(p.c+38.))
 e=np.asarray(under[2][-2:])
 # One tangent on either side of each wrist. Let the outside
 # transition bend gently towards the pinky without a sharp notch.
 if pick>=43:
  # Slightly fuller at the joint on the little finger side. The
  # forearm starts to turn while the finger still glides upward.
  b+=vec(ind.turn(p.c)*complex(-.67,1.93))
  a+=vec(ind.turn(p.c)*complex(1.7,-.18))
  upper[0]=tuple(a)
  upper[1]=tuple(a+ray*37.)+upper[1][2:]
  tangent=norm(np.asarray(under[3][:2])-e)
  under=[tuple(b),cubic(b+ray*39.,e-42.*tangent,e),*under[3:]]
  last=norm(.544*last-.456*ray)
 else:
  upper[1]=tuple(a+ray*39.)+upper[1][2:]
  under=[under[0],cubic(b+ray*26.,e-(16.,13.),e),*under[3:]]
 path=shape(*upper);path.lineTo(*under[-1][-2:])
 for j,z in reversed(list(enumerate(under[1:]))):
  path.cubicTo(*z[2:4],*z[:2],*under[j][-2:])
 if pick>=49:
  heel=h.thumb[0][1]
  Y=np.array(heel[-2:]);tangent=norm(Y-heel[2:4])
  direction=norm(b-Y)
  f=norm(.826*ray+.174*direction)
  path.cubicTo(*(b-f*17.3),*(Y-tangent*17.1),*Y)
  path.cubicTo(*h.thumb[0][2])
  path.lineTo(*y)
 elif pick>=43:path.cubicTo(*(b-ray*19.4),*(np.array(y)-last*15.8),*y)
 else:path.cubicTo(*(b-ray*29.),*(np.array(y)-last*24.),*y)
 for i,k in ([(3,.64),(2,.693),(1,.726),(0,.24)] if pick>=67 else [(3,.36),(2,.34),(1,.32),(0,.27)]):
  path.lineTo(*lerp(h.F[i,0],h.F[i,1],k))
 path.lineTo(*x)
 path.cubicTo(*(np.asarray(x)-first*29.),*(a-ray*36.),*a)
 path.close()
 for j,(a,b) in enumerate([*h.edges,h.thumb]):
  if pick>=49 and j==4:a=[a[1][-2:]]+a[2:];b=b[:-1]
  path=sk.Op(path,shape(*(a+b[1:]+[()])),sk.PathOp.kUnion_PathOp)
 if pick>=73:
  path=sk.Op(path,turnweb(h)if pick>=85 else crease(h),sk.PathOp.kUnion_PathOp)
 return path
def crease(h):
 # Round the skin between the straight index and folded second finger.
 a,b=h.edges[0][0],h.edges[1][1]
 u=np.asarray(a[2][-2:]);v=np.asarray(b[-2][-2:])
 t0=norm(u-a[2][2:4]);t1=norm(b[-1][:2]-v)
 j=(pick-73)//6
 c=1.13 if j else 1.33
 l=norm(u-h.F[0,0]);r=norm(v-h.F[1,0])
 p0=np.asarray(a[0]);p1=np.asarray(b[-1][-2:])
 # The contour is turned from the web towards the knuckle.
 k0=min(23.75,np.linalg.norm(v-p0)*.648)
 k1=min(20.6,np.linalg.norm(u-p1)*.471)
 return shape(tuple(v),cubic(v+c*t1*k0,u-c*t0*k1,u),tuple(p0),tuple(p1),())
def turnweb(h):
 # Round the interdigital space between the first two fingers.
 # A pair of handles runs into the tangents on either side.
 a,b=h.edges[0][0],h.edges[1][1]
 end=np.array(a[1][-2:])
 start=np.array(b[-2][-2:])
 u=norm(end-a[1][2:4]);v=norm(np.array(b[-1][:2])-start)
 dist=np.linalg.solve(np.stack([v,u],axis=-1),end-start)
 j=(pick-85)//6
 wa,wb=((.953,.784),(.883,.717),(.841,.636))[j]
 at=start+v*dist[0]*wa
 to=end-u*dist[1]*wb
 return shape(tuple(start),cubic(at,to,end),tuple(h.F[0,1]),tuple(h.F[0,0]),tuple(h.F[1,0]),tuple(h.F[1,1]),())
def cuff(v):
 v.path(ind.inside(),0xff162745)
 # The far side of the cuff is uncovered when the arm lowers.
 v.curve([(362,374),(361,338,363,318,379,310),(386,306,390,306,395,310),
          (395,317),(382,313,369,317,362,374),()],SKIN)
 v.curve([(362,374),(361,338,363,318,379,310),(386,306,390,306,395,310)],INK,3.48)
 v.curve([(367,343),(369,325,376,311,387,316),(398,321,401,360,389,403),()],INK)
 v.curve([(367,343),(369,325,376,311,387,316),(398,321,401,360,389,403)],INK,3.3)

def finish(v,h,k):
 path=paperarm(h)
 v.path(path,SKIN)
 if k>=43:
  with v.at():
   v.clipshape(path)
   under=ind.sweep(v,h.p)[1]
   root=vec(ind.turn(h.p.a)*complex(3.8,-6.1))
   elbow=np.asarray(under[2][-2:])
   wrist=h.o+vec(ind.turn(h.p.c)*complex(-11.,17.))
   tangent=vec(ind.turn(.5*(h.p.a+h.p.b)+46.))
   v.curve([tuple(wrist),cubic(wrist+vec(ind.turn(h.p.c+39.))*53.,elbow+root-tangent*31.,elbow+root),
      cubic(elbow+root+tangent*37.,np.asarray(under[3][2:4])+1.7*root,np.asarray(under[3][-2:])+1.9*root),
      (369.,501.),(114.,357.),()],0xffee965d,a=.214)
   v.curve([(352.,278.),(389.,348.,329.,395.,311.,411.),(408.,472.),(456.,346.),()],0xffd87651,a=.212)
   v.curve([(382.,323.),(401.,349.,376.,413.,348.,429.),(416.,469.),(449.,365.),()],0xffd38151,a=.284)
 for i in (3,2,1,0):
  a,b=h.edges[i]
  v.curve(a+b[1:]+[()],SKIN)
  if i==3 or (i==0 and k>=85):continue
  u=np.asarray(a[0]);q=np.asarray(a[1][-2:])
  if k<55:taper(v,lerp(u,q,.38),a[1][2:4],q,1.61)
  elif i==1 and k>=61:
   r=h.thumb[1][0];s=np.array(a[2][-2:]);d=norm(s-a[2][2:4]);z=norm(r-s)
   v.curve([r,cubic(np.array(r)-z*3.2,s-d*5.,s)]+a[3:]+b[1:3],INK,3.03)
   continue
  elif i==1:
   taper(v,lerp(u,q,.848),lerp(u,q,.926),q,1.52)
  elif i==0:
   j=.953 if k>=73 else .72 if k>=61 else .507
   taper(v,lerp(u,q,j),lerp(u,q,.851),q,1.56)
  else:
   taper(v,lerp(u,q,.494),a[1][2:4],q,1.49)
  if i==0:v.curve([a[1][-2:],a[2],a[3]],INK,3.11)
  else:
   v.curve([a[1][-2:]]+a[2:]+b[1:3],INK,3.04)
 a,b=h.thumb
 if k>=43:
  with v.at():
   v.clipshape(path)
   with v.at(-1.06,3.25):v.curve([a[1][-2:]]+a[2:]+b[1:5]+[()],0xffee8c63,a=.37)
  g=pulse(v.t-173.39,1.092,1.381,1.591)
  if g>.0:
   ea,eb=h.edges[0]
   c=mid(eb);d=norm(h.F[0,3]-h.F[0,2])
   with v.at():
    v.clipshape(path)
    with v.at(*c,1.,degrees(atan2(d[1],d[0]))):
     v.curve([(-29.,-6.),(-18.,-8.,-6.,-8.,1.,-.69),(-9.,-4.,-14.,-4.,-29.,-6.),()],0xffffbd61,a=g*.879)
     v.oval(-9.3,-3.18,8.,1.89,WH,a=.976*g)
 with v.at():
  v.clipshape(path)
  v.curve(a+b[1:]+[()],SKIN)
 if k<61 or k>=67:v.curve([a[2][-2:]]+a[3:]+b[1:4],INK,3.34)
 else:
  v.curve([a[2][-2:]]+a[3:]+b[1:3],INK,3.34)
  taper(v,b[5][-2:],b[3][2:4],b[2][-2:],1.69)
 taper(v,lerp(np.asarray(a[1][2:4]),np.asarray(a[2][-2:]),-.39),a[1][2:4],a[2][-2:],1.6)
 if k<55:taper(v,b[5][-2:],b[4][:2],b[3][-2:],1.64)
 elif k<61 or k>=67:
  taper(v,lerp(np.array(b[5][-2:]),np.array(b[4][-2:]),.319),b[4][:2],b[3][-2:],1.58)
 v.path(path,INK,3.87 if k<43 else 3.99)
 return path
def draw(v,p):
 t=v.t-173.39
 if not -.146<t<3.11:return old(v,p)
 cuff(v)
 h=hand(t,p,profiles[pick])
 with v.at():
  v.clipshape(ind.exit_edge())
  return finish(v,h,pick)
def test(k):
 global pick
 pick=k
 ind.draw=draw if k else old
def install():test(1)
