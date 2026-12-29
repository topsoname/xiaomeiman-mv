"""Sailor yoke seen obliquely, with the cuffs drawn about the two arms.
The gathering at her neck stays on the torso as she scoops up the kitten.
"""
from nestline import *
import seaedge as sea
import hemline as hem
import softportrait
from stagebody import bend,align
from dataclasses import dataclass

# Three different attachment lines. Neck is held at the base of the skull,
# centre of the V at the sternum, cuff centred about the upper arm.
MILK=0xfffff5e5
BLUE=0xff162545
FIBRE=0xfffef0e0
GLOW=0xfffc543a
ORIGIN=local(593.,1006.,116.)

@lru_cache(1)
def twin():
 # A single seam carries two trims with their own easing-in at the ends.
 # Transport the normal of the first curve to its partner.
 t=np.linspace(.0,1.,61)
 s=1.-t
 p=(598.+963.j)*s**3+3.*(640.+909.j)*s*s*t+3.*(725.+895.j)*s*t*t+(827.+819.j)*t**3
 q=(827.+819.j)*s**3+3.*(923.+(819.-76.*96./102.)*1j)*s*s*t+3.*(976.+705.j)*s*t*t+(1037.+739.j)*t**3
 arc=np.concatenate([p,q[1:]])
 advance=np.r_[.0,np.cumsum(abs(np.diff(arc)))]
 normal=np.gradient(arc)
 normal=1j*normal/abs(normal)
 l=advance/advance[-1]
 strips=[]
 for i in range(2):
  center=arc+normal*(8.31*smooth(l,.30,.0)+i*20.36*(.706+.294*smooth(l,.0,.18)))
  a=6.69*(.47+.53*smooth(l,.0,.173))
  a=a*(1.-.96*smooth(l,1.-.165+.085*i,1.))
  if i==0:
   center=center[:112]
   h=normal[:112]*a[:112]*smooth(l[:112],l[111],l[97])
  else:
   center+=smooth(l,.812,1.)*complex(21.,-9.)
   h=normal*a
  h*=smooth(l[:len(h)],.0,.073)
  strips.append(np.array((center-h,center+h)))
 return strips

@lru_cache(1)
def fartrim():
 # The stripes turn over the other shoulder, still separated by the
 # same small interval. Do not follow the curve of the neck inside.
 t=np.linspace(.0,1.,82)
 s=1.-t
 arc=((581.+951.j)*s**3+3.*(488.+892.j)*s*s*t+
      3.*(409.+736.j)*s*t*t+(325.+785.j)*t**3)
 normal=np.gradient(arc)
 normal=1j*normal/abs(normal)
 l=np.r_[0.,np.cumsum(abs(np.diff(arc)))]
 l/=l[-1]
 strips=[]
 for i in range(2):
  center=arc+normal*(i*18.89*(.613+.387*smooth(l,.0,.232)))
  a=6.42*(.21+.79*smooth(l,.0,.167))
  a=a*(1.-.972*smooth(l,.818-i*.072,1.-.105*i))
  h=normal*a*smooth(l,.0,.041)
  j=len(t)-8*i
  strips.append(np.array((center[:j]-h[:j],center[:j]+h[:j])))
 return strips

class Wear:
 def __init__(self,q):
  self.q=q
  t=self.t=q.t
  self.rib=q.rib
  self.press=.64*q.squeeze
  self.chest=q.air
  self.bow=K(205.598,.6,205.82,-4.2,206.21,-3.87,206.522,2.1,
     206.766,-.84,207.262,-1.38,207.551,.92,208.6,-.46)(t)
  self.knot=sea.root(self)
  self.band=Plate(self.rib,116.+21.*self.chest)
  self.cover=Plate(q.rib,37.)
  self.shirt=Plate(self.jersey,34.)
  self.seam=Fabric(self.dress,73.)
  self.sleeve=Fabric(self.falls,45.)
  self.necklace=Plate(self.neck,43.)
  self.crest=Fabric(self.line,68.)
  self.bevel=Plate(q.upper,58.)
 def neck(self,p):
  x,y=project(p).T
  w=smooth(y,821.,683.)
  z=local(x,y,53.+63.*smooth(y,756.,949.)+8.*self.q.air)
  v=self.line(z)
  return lerp3(v,self.q.head(z),w)
 def jersey(self,p):
  x,y=project(p).T
  lead=smooth(x,692.,936.)*smooth(y,733.,990.)
  left=smooth(x,505.,291.)*smooth(y,751.,1029.)
  z=34.-39.*left+27.*smooth(x,772.,661.)+29.*lead
  z+=self.q.air*(13.6-4.4*left)
  base=local(x,y,z)
  V=self.q.rib(base)
  V[...,0]-=left*(12.*self.q.free+22.*self.q.bring)
  V[...,1]+=left*2.73*self.q.squeeze
  return lerp3(V,self.q.upper(base),.53*lead)
 def line(self,p):
  # The two white pipings and the skin inside the V share an edge.
  x,y=project(p).T
  u=smooth(x,650.,1001.)
  front=smooth(y,741.,1006.)
  z=18.+99.*front+21.*self.q.air
  T=local(x,y,z)
  return lerp3(self.q.rib(T),self.q.upper(T),.636*u)
 def dress(self,p):
  x,y=project(p).T
  return lerp3(self.line(p),self.falls(p),smooth(y,784.,919.)*smooth(x,785.,1068.))
 def falls(self,p):
  x,y=project(p).T
  a=smooth(y,718.,1174.)
  z=33.+79.*a-42.*smooth(x,846.,1073.)
  wear=local(x,y,z)
  w=.31+.69*smooth(y,706.,1093.)
  return lerp3(self.q.rib(wear),self.q.upper(wear),w)
 def behind(self,v):
  # Rear sleeve and body stay visible only through the gaps at the start.
  m=self.shirt
  m.paint(v,[(581.,720.),(492.,722.,370.,741.,316.,771.),
     (242.,826.,253.,917.,227.,1031.),(191.,1138.,156.,1228.,140.,1284.),
     (135.,1329.,233.,1374.,347.,1405.),(387.,1496.),
     (971.,1493.),(1018.,919.),(908.,744.),(731.,719.),()],MILK,6.)
  m.mark(v,[(115.,1283.),(159.,1257.,252.,1284.,373.,1364.),
     (351.,1399.),(217.,1398.,115.,1316.,115.,1283.)])
  m.paint(v,[(157.,1264.),(224.,1270.,300.,1294.,340.,1331.),
      (314.,1423.),(109.,1414.),()],WARM,5.)
  m.mark(v,[(298.,828.),(294.,929.,293.,999.,244.,1060.),
    (310.,1007.,300.,900.,298.,828.)])
  m.mark(v,[(388.,1111.),(394.,1014.,389.,966.,338.,841.),
    (394.,937.,410.,993.,388.,1111.)])
  m.mark(v,[(255.,935.),(264.,961.,267.,996.,265.,1024.),
     (262.,997.,253.,950.,255.,935.)])
  m.mark(v,[(223.,1094.),(266.,1064.,361.,1100.,379.,1163.),
      (340.,1100.,271.,1073.,223.,1094.)])
  m.mark(v,[(163.,1211.),(206.,1145.,289.,1135.,357.,1198.),
     (269.,1128.,171.,1174.,163.,1211.)])
  m.mark(v,[(406.,1014.),(413.,1071.,438.,1163.,463.,1201.),
    (454.,1164.,432.,1098.,406.,1014.)])
  m.mark(v,[(341.,1329.),(373.,1252.,401.,1216.,467.,1234.),
    (393.,1200.,364.,1254.,341.,1329.)])
 def yoke(self,v):
  m=self.seam
  m.mark(v,[(291.,798.),(320.,739.,402.,749.,470.,712.),
    (498.,696.,542.,678.,591.,676.),(694.,674.),
    (772.,686.,790.,717.,849.,715.),
    (881.,714.,919.,719.,960.,711.),(1041.,695.,1086.,749.,1089.,828.),
    (1091.,875.,1082.,913.,1030.,927.),
    (1023.,922.,1019.,917.,1011.,888.),(988.,802.,993.,789.,966.,803.),
    (904.,845.,849.,900.,820.,934.),(786.,981.,746.,1038.,633.,1049.),
    (519.,1047.,448.,1009.,375.,870.),(345.,819.,325.,789.,291.,798.)],BLUE)
  n=self.necklace
  n.paint(v,[(542.,639.),(575.,687.,579.,748.,555.,780.),
    (556.,841.,572.,930.,596.,970.),
    (635.,906.,725.,812.,800.,746.),(759.,712.,751.,683.,736.,606.),
    (542.,639.)],WARM,5.1)
  n.mark(v,[(582.,854.),(596.,853.,612.,867.,618.,884.),
    (605.,868.,591.,863.,582.,854.)],BLUE)
  n.mark(v,[(633.,881.),(646.,857.,668.,841.,690.,839.),
    (687.,845.,664.,841.,633.,881.)],BLUE)
  # Two stripes, narrowing to an identical angle at the centre.
  for p in twin()+fartrim():
   bent=project(m.form(p.real.ravel(),p.imag.ravel())).reshape(2,-1,2)
   v.path(sea.contour(*bent),MILK)
 def gusset(self,v):
  m=self.band
  m.paint(v,[(482.,918.),(515.,943.,566.,961.,588.,998.),(579.,1022.),
     (512.,1026.,480.,1003.,482.,918.)],GLOW,5.6)
  m.paint(v,[(608.,994.),(651.,948.,784.,913.,861.,844.),
     (806.,927.,766.,996.,706.,1004.),(676.,1011.,648.,1019.,611.,1019.),()],GLOW,5.6)
  m.mark(v,[(631.,995.),(671.,972.,699.,956.,740.,930.),(709.,962.,655.,994.,637.,1002.)])
  m.mark(v,[(581.,1024.),(574.,1088.,548.,1149.,614.,1241.),
    (559.,1180.,548.,1137.,581.,1024.)])
 def armhole(self,v):
  m=self.sleeve
  m.paint(v,[(648.,1242.),(637.,1176.,695.,1106.,779.,985.),
    (854.,877.,918.,788.,975.,781.),(1038.,775.,1059.,880.,1041.,976.),
    (1020.,1112.,1059.,1131.,1082.,1236.),
    (1086.,1254.,1072.,1258.,1057.,1251.),
    (1024.,1241.,988.,1247.,948.,1258.),
    (832.,1286.,710.,1274.,648.,1242.)],MILK,5.8)
  m.mark(v,[(656.,1237.),(631.,1182.,732.,1089.,845.,1169.),
      (889.,1200.,912.,1214.,950.,1240.),(925.,1264.,782.,1281.,661.,1255.)],BLUE)
  # A band of compressed folds at the short sleeve, a taut crease from
  # the armpit. Change the fold in space with the joint, not its colour.
  m.mark(v,[(1029.,957.),(995.,1042.,989.,1157.,961.,1233.),
     (973.,1156.,979.,1038.,1029.,957.)])
  m.mark(v,[(724.,1107.),(858.,1046.,910.,1127.,973.,1183.),
     (938.,1147.,866.,1037.,724.,1107.)])
  m.mark(v,[(970.,1172.),(1005.,1168.,1051.,1185.,1075.,1216.),
     (1045.,1189.,1002.,1177.,970.,1172.)])
  m.mark(v,[(787.,1011.),(869.,966.,951.,904.,974.,817.),
     (960.,908.,877.,971.,787.,1011.)])
  m.mark(v,[(712.,1081.),(802.,964.,903.,850.,929.,844.),
     (887.,857.,791.,964.,712.,1081.)])
  m.mark(v,[(984.,1251.),(993.,1234.,1062.,1228.,1071.,1249.),
     (1079.,1256.),(1054.,1245.,1003.,1245.,984.,1251.)])
  self.bevel.paint(v,[(702.,1166.),(771.,1122.,830.,1166.,856.,1202.),
     (789.,1343.),(778.,1468.),(628.,1497.),(603.,1323.),
     (640.,1276.,673.,1185.,702.,1166.)],WARM,6.)
 def wind(self,v):
  for i in (0,1):sea.paint(v,sea.sweep(self,i),i)
  with v.at(*xy(n.point(self.knot)),1.+self.q.air*.008,self.bow):
   with v.at(-593.,-1006.):hem.knot(v)
 def coat(self,v,wind=True):
  self.behind(v)
  self.yoke(v)
  self.gusset(v)
  self.armhole(v)
  if wind:self.wind(v)
