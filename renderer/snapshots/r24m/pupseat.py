"""A seated shiba. One weighted shoulder, one free shoulder and
two fixed hocks. The white bib continues beneath both front legs."""
from nightcoat import *
from stagebody import align
from functools import cached_property

HAUNCH=((1101.,423.),(1097.,460.,1050.,490.,1033.,510.),(1051.,506.),
 (995.,574.,904.,597.,851.,668.),
 (819.,705.,811.,740.,807.,760.),(816.,750.),
 (804.,792.,806.,813.,813.,834.),(819.,820.),
 (824.,854.,837.,881.,853.,894.),
 (887.,933.,1005.,921.,1141.,913.),(1178.,786.),
 (1212.,752.,1229.,742.,1253.,697.),(1252.,712.),
 (1274.,692.,1287.,667.,1293.,638.),(1303.,655.),
 (1318.,619.,1319.,597.,1313.,565.),(1320.,576.),
 (1317.,541.,1287.,499.,1266.,473.),(1231.,419.),())
BIB=((1108.,463.),(1123.,489.,1154.,526.,1178.,546.),(1147.,536.),
   (1185.,566.,1191.,590.,1196.,632.),(1152.,790.),
   (1261.,782.),(1348.,632.),(1308.,464.),(1239.,398.),())
# Far hind foot visible between the foreleg and the cream breast.
HIND=((1077.,863.),(1161.,824.,1201.,784.,1241.,679.),
       (1251.,732.,1226.,810.,1182.,849.),
       (1214.,839.,1261.,854.,1265.,891.),
       (1269.,919.,1255.,925.,1176.,923.),(1064.,909.),())
ANKLE=((1172.,851.),(1221.,821.),(1235.,837.),(1280.,851.),
       (1280.,931.),(1092.,933.),())
HTOES=(((1220.,870.),(1247.,885.,1246.,906.,1244.,920.),
       (1239.,921.),(1240.,897.,1236.,884.,1220.,870.)),
       ((1196.,873.),(1212.,884.,1221.,906.,1215.,926.),
       (1209.,926.),(1210.,907.,1209.,890.,1196.,873.)))
HAUNCH_LIGHT=((1005.,843.),(1065.,761.),(1104.,812.),(1113.,935.),(971.,940.),())
SIT=((944.,677.),(1017.,638.,1096.,711.,1064.,805.),
     (1048.,849.,1017.,858.,1017.,858.),
     (1069.,865.,1086.,908.,1057.,927.),
     (1038.,944.,928.,934.,898.,931.),
     (867.,930.,850.,911.,843.,883.),
     (836.,856.,844.,814.,884.,776.))
HEEL=((864.,938.),(875.,893.,902.,880.,928.,868.),
     (975.,846.,1036.,837.,1052.,728.),(1168.,800.),(1101.,948.),())
HTOP=((951.,871.),(976.,854.,999.,849.,1029.,857.),
      (1046.,860.),(1044.,865.),(1015.,859.,985.,861.,951.,871.))
SOLE=(((1037.,883.),(1054.,895.,1056.,911.,1050.,931.),(1043.,932.),
 (1048.,911.,1047.,898.,1037.,883.)),((992.,889.),(1011.,899.,1015.,919.,1011.,938.),
 (1002.,938.),(1006.,919.,1005.,906.,992.,889.)))
# A planted foreleg seen over the near thigh.
POST=((1072.,631.),(1062.,743.,1081.,849.,1104.,911.),
 (1111.,933.,1125.,939.,1164.,939.),
 (1197.,939.,1219.,938.,1217.,910.),
 (1215.,890.,1201.,877.,1185.,870.),
 (1176.,757.,1214.,660.,1190.,612.))
CUFF=((1057.,780.),(1084.,818.,1106.,838.,1131.,819.),
      (1159.,793.,1174.,780.,1198.,799.),(1257.,937.),
      (1146.,981.),(1070.,950.),())
TOES=(((1146.,898.),(1166.,913.,1169.,927.,1164.,939.),(1157.,941.),
       (1161.,922.,1156.,913.,1146.,898.)),
      ((1184.,890.),(1204.,905.,1205.,924.,1199.,939.),(1192.,939.),
       (1199.,921.,1194.,904.,1184.,890.)),
      ((1173.,868.),(1184.,870.,1193.,876.,1203.,884.),(1199.,878.),
       (1191.,871.,1180.,865.,1173.,868.)))
COLLAR=((1078.,423.),(1141.,453.,1224.,441.,1271.,416.),
        (1285.,443.,1272.,477.,1264.,489.),(1254.,519.,1219.,521.,1170.,511.),
        (1125.,501.,1080.,480.,1067.,465.),())
TAIL=((882.,705.),(825.,711.,786.,687.,764.,642.),(780.,649.),
   (760.,628.,749.,598.,757.,563.),(765.,573.),
   (761.,546.,770.,513.,793.,490.),(791.,502.),
   (811.,462.,855.,430.,902.,435.),(891.,445.),
   (914.,438.,940.,439.,953.,453.),(943.,454.),
   (969.,463.,992.,484.,998.,509.),(988.,504.),
   (1009.,551.,979.,599.,949.,608.),
   (917.,617.,897.,604.,885.,581.),
   (888.,602.,898.,612.,916.,624.),(982.,616.),
   (952.,680.,916.,704.,882.,705.),())
FLAG=((940.,622.),(1005.,612.),(1062.,565.),(1026.,445.),(916.,394.),
      (715.,405.),(706.,674.),(825.,738.),(903.,706.),(914.,672.),
      (873.,674.,842.,669.,822.,644.),(843.,649.),
      (823.,637.,812.,617.,806.,580.),(816.,596.),
      (809.,557.,822.,525.,860.,511.),(888.,499.,929.,500.,941.,531.),
      (953.,557.,948.,580.,933.,592.),(931.,607.),())
TURNBACK=((884.,558.),(878.,581.,887.,609.,921.,629.),
         (927.,624.),(896.,611.,887.,578.,884.,558.))
def taperline(v,plate,ops,color,width=8.,start=.12,end=.16):
 # Change the line width along arc length for a planted foot.
 p=plate.path(ops)
 m=sk.PathMeasure(p,False,1.1)
 a=np.linspace(.0,1.,180)
 length=m.getLength()
 samples=[m.getPosTan(t*length) for t in a]
 z=np.array([complex(*pt) for pt,n in samples])
 n=np.array([complex(*n)for pt,n in samples])*1.j
 gain=np.ones(z.size)
 if start>0:gain*=np.minimum(1.,a/start)**.74
 if end>0:gain*=np.minimum(1.,(1.-a)/end)**.74
 w=width*.5*n*gain
 v.poly([xy(p)for p in np.r_[z+w,(z-w)[::-1]]],color,0.,1.,True)

class Seat:
 def __init__(self,u,g,style=DUSK):
  self.u=u
  self.g=g
  self.c=style
  self.face=Howl(g,style)
  hip=local(955.,802.,42.)
  self.spine=m=Bone(hip,Rxyz(.17*g.pitch,.47*g.yaw,.241*g.roll),hip+vec(.61*g.dx,.676*g.dy,.4*g.breath))
  self.body=Fabric(self.breath,63.)
  self.leg=Fabric(self.breath,98.)
  self.hip=Fabric(self.breath,86.)
  self.heel=Fabric(self.breath,-21.)
  self.throat=Fabric(self.high,109.)
  self.star=self.throat(1246.,493.)
  anchor=local(881.,659.,-27.)
  self.hook=self.breath(anchor)
  self.curl=Bone(anchor,Rxyz(5.27*sin(4.05*u),13.5*cos(5.17*u+.71),4.8*sin(6.5*u-.2)),self.hook)
  self.tip=self.curl.joint(local(849.,557.,-21.),Rxyz(1.32*cos(u*7.4),4.*sin(u*8.),-3.7*cos(u*6.47)))
  self.flag=Fabric(self.tail,-27.)
 def tail(self,A):
  x,y=project(A).T
  w=.84*smooth(y,727.,540.)+.16*smooth(x,837.,988.)
  return lerp3(self.curl(A),self.tip(A),w)
 def breath(self,A):
  x,y=project(A).T
  p=self.spine(A)
  amt=self.g.breath*5.413
  p[...,0]+=amt*smooth(x,1104.,1291.)
  p[...,1]-=amt*.51
  return lerp3(A,p,smooth(y,839.,524.))
 def high(self,A):
  return lerp3(self.spine(A),self.face.neck(A),.243)
 @cached_property
 def outline(self):
  return tuple(m.path(p)for m,p in zip((self.body,self.leg,self.hip,self.heel,self.flag,self.throat),
                            (HAUNCH,POST,SIT,HIND,TAIL,COLLAR)))
 def rear(self,v):
  col=self.c
  p=self.outline[3]
  weld(v,p,col.back,8.,col)
  with v.at():
   v.clipshape(p)
   self.heel.mark(v,ANKLE,col.face)
   for details in HTOES:self.heel.mark(v,details,col.line)
  v.path(p,col.line,7.)
  p=self.outline[4]
  weld(v,p,col.back,.0,col)
  with v.at():
   v.clipshape(p)
   self.flag.mark(v,FLAG,col.face)
  v.path(p,col.line,8.)
  self.flag.mark(v,TURNBACK,col.line)
 def weight(self,v):
  c=self.c
  m=self.body
  p=self.outline[0]
  v.path(p,c.back)
  with v.at():
   v.clipshape(p)
   m.mark(v,BIB,c.face)
   m.mark(v,HAUNCH_LIGHT,mix(c.back,c.face,.69))
  v.path(p,c.line,8.)
  # Thigh behind the long straight leg. Both edges end in the fur.
  p=self.outline[2]
  v.path(p,c.back)
  with v.at():
   v.clipshape(p)
   self.hip.mark(v,HEEL,c.face)
   for detail in SOLE:self.hip.mark(v,detail,c.line)
  self.hip.mark(v,HTOP,c.line)
  taperline(v,self.hip,SIT,c.line,8.8,.106,.145)
  p=self.outline[1]
  v.path(p,c.back)
  with v.at():
   v.clipshape(p)
   self.leg.mark(v,CUFF,c.face)
   for detail in TOES:self.leg.mark(v,detail,c.line)
  taperline(v,self.leg,POST,c.line,8.25,.121,.128)
 def medal(self,v):
  c=self.c
  v.path(self.outline[5],c.collar)
  v.path(self.outline[5],c.line,6.)
  x,y=xy(self.star)
  p=5.*sin(5.4*self.u)+1.6*self.g.roll
  with v.at(x,y,1.,p):
   v.dot(.0,.0,7.,c.bead)
   v.line(.0,.0,.0,12.,c.bead,4.5)
   sparkle(v,.0,38.,31.5,-.21*p,.956,c)
 def paint(self,v,rim=False):
  c=self.c
  if rim:
   for p in self.outline:v.path(p,c.shade,16.)
   v.path(self.face.outline(),c.shade,16.)
  self.rear(v)
  self.weight(v)
  self.medal(v)
  self.face.paint(v)
