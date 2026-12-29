"""A clean second key drawing for the turn toward the open window.
Separate white tape widths follow the fold over her shoulder. No correction
ever applied to pixels of the other cels. Each stroke retains its own rig.
"""
from arcface import *
from pathlib import Path
import json,hashlib
import arcface, paperform26 as form, nacre6_cut as ink
here=Path(__file__).resolve().parent
def braid(face):
 v=face.v
 # The white blouse can be seen through the fold at the base of the neck.
 inset=face.path('M1225 1095 C1247 1047 1258 997 1277 988 Q1307 975 1328 982 L1334 1001 Q1265 1081 1225 1095 Z',
  'M968 1188 C987 1131 992 1109 1009 1092 Q1048 1064 1113 1090 L1114 1116 Q1057 1152 968 1188 Z',
  face.coat,lift=-2.)
 v.path(inset,face.shirt)
 loops=[]
 def loop(a,b):
  p=face.path(a,b,face.coat,lift=-6.)
  loops.append(p)
 loop(
  'M1220 1081 C1346 1010 1463 857 1558 857 C1630 856 1660 906 1703 974 L1738 1039 C1816 995 1872 971 1912 988 Q1950 1003 2012 1010 L2016 1021 Q1948 1018 1907 996 C1871 983 1810 1007 1734 1053 L1695 982 C1653 915 1622 864 1558 867 C1466 867 1348 1019 1220 1090 Z',
  'M1141 1095 C1220 1039 1299 994 1390 994 C1416 994 1437 996 1457 1001 L1493 1012 C1517 1017 1552 1025 1586 1035 Q1683 1058 1899 1197 L1899 1202 Q1683 1067 1585 1037 C1550 1027 1516 1019 1492 1015 L1456 1007 C1436 1003 1417 1002 1390 1002 C1300 1002 1223 1051 1141 1110 Z')
 loop(
  'M1220 1096 C1347 1028 1464 876 1558 876 C1621 876 1652 925 1692 1002 L1728 1064 C1817 1009 1874 995 1907 1003 Q1960 1017 2014 1031 L2016 1041 Q1962 1034 1905 1013 C1873 1007 1816 1020 1723 1081 L1682 1006 C1645 932 1616 886 1557 887 C1473 888 1351 1038 1222 1108 Z',
  'M1140 1127 C1240 1050 1315 1011 1404 1008 C1419 1008 1432 1009 1446 1011 L1490 1018 C1527 1024 1569 1034 1601 1053 Q1700 1103 1907 1230 L1907 1238 Q1700 1112 1601 1060 C1568 1040 1526 1031 1490 1026 L1445 1019 C1433 1018 1419 1018 1405 1019 C1314 1025 1251 1055 1140 1143 Z')
 # The pair of inlaid tape strips sit on one continuous strip of cloth.
 # Its dark edge merges with the back of the collar at either end.
 for index,p in enumerate(loops):
  width=((27.8-10.*S(face.u,.69,.963)) if index==0 else 29.)
  v.path(p,face.dark,width)
 for p in loops:v.path(p,PAPER)
def expression(self):
 v=self.v;s=self.skin;n=self.dark;u=self.turn
 def k(a,b,c=n,w=0.,**kw):self.draw(a,b,c,w,f=u,**kw)
 # The glabella is outlined only once it is seen in three quarters.
 strike=S(self.u,.33,.538)
 nx=lerp(1076.,979.,u)+14.45*sin(pi*u)
 ny=lerp(537.,565.,u)-5.2*sin(pi*u)
 with v.at(nx,ny,max(.02,strike),lerp(-9.,.0,u)):
  v.curve([(.0,1.),(4.,4.,6.,17.,10.,28.),(-3.,13.,-5.,7.,.0,1.),()],n,a=strike)
  v.curve([(4.,-11.),(13.,-18.,17.,-22.,17.,-28.),(18.,-18.,14.,-13.,4.,-11.),()],n,a=strike)
 # Smooth the corner of the lips first. The middle line catches the light.
 k('M1114 619 Q1129 621 1138 619 Q1149 619 1162 614 Q1154 624 1139 624 Q1118 630 1114 619 Z',
   'M1003 650 Q1025 662 1046 666 Q1064 666 1089 658 Q1082 670 1046 669 Q1005 668 1003 650 Z',roundness=.386,lift=-6.)
 k('M1138 620 L1138 625 L1139 625 L1139 619 Z','M1040 662 L1043 673 L1049 673 L1046 661 Z',s,alpha=S(u,.48,1.),roundness=.386,lift=-6.)
 # Near eyelashes. The highest point stays just above her cheek throughout.
 k('M1143 473 C1176 454 1205 487 1233 491 Q1241 494 1256 501 C1226 506 1175 481 1143 473 Z',
   'M1113 483 C1155 442 1243 469 1277 512 Q1281 516 1293 517 C1265 522 1228 464 1113 483 Z',roundness=.233,lift=-1.5)
 k('M1202 481 Q1210 487 1225 473 Q1215 490 1208 492 Z',
   'M1243 492 Q1249 494 1258 480 Q1249 504 1247 501 Z',roundness=.233)
 k('M1216 486 Q1227 494 1246 483 Q1233 496 1225 498 Z',
   'M1259 501 Q1269 503 1281 493 Q1271 503 1268 510 Z',roundness=.233)
 k('M1153 466 Q1178 451 1208 470 Q1178 457 1153 466 Z',
   'M1124 473 Q1173 437 1234 477 Q1173 443 1124 473 Z',roundness=.248)
 k('M1154 420 Q1165 389 1231 441 Q1173 395 1154 420 Z',
   'M1125 464 Q1156 443 1207 466 Q1156 446 1125 464 Z',roundness=.422,lift=-3.,alpha=1.-S(u,.035,.497))
 k('M1124 360 C1162 328 1218 378 1285 389 Q1170 319 1124 355 Z',
   'M1074 354 C1136 336 1186 385 1248 408 Q1132 330 1074 346 Z',
   roundness=.147,lift=1.)
 # The far lash is hidden by her temple until the face turns.
 f=S(self.u,.197,.657)
 x=lerp(1096.,995.,u)-10.81*sin(pi*u)
 y=lerp(470.,484.,u)
 if f>.01:
  with v.at(x,y,f,.0,.67+.33*f):
   v.curve([(-6.,0.),(-33.,-26.,-99.,-14.,-119.,-8.),(-103.,-34.,-29.,-44.,-6.,0.),()],n)
   v.curve([(-102.,-15.),(-116.,-17.,-120.,-24.,-121.,-29.),(-116.,-21.,-103.,-18.,-98.,-23.),()],n)
   v.curve([(-90.,-21.),(-98.,-25.,-99.,-32.,-99.,-38.),(-94.,-30.,-90.,-24.,-82.,-23.),()],n)
   v.curve([(-68.,-26.),(-73.,-31.,-71.,-41.,-71.,-43.),(-69.,-33.,-67.,-31.,-60.,-27.),()],n)
   v.curve([(-21.,-22.),(-42.,-37.,-66.,-39.,-79.,-31.),(-62.,-42.,-39.,-39.,-21.,-22.),()],n)
   v.curve([(-7.,-122.),(-61.,-158.,-108.,-118.,-159.,-94.),(-107.,-135.,-45.,-158.,-7.,-122.),()],n,a=1.-S(self.u,.463,.841))
  with v.at(x-62.*f+8.*(1.-u),546.,max(.001,f*S(self.u,.613,.899))):
   for i in (-1,0,1):
    v.curve([(i*15.-10.,12.),(i*15.-7.,5.,i*15.+5.,-11.,i*15.+11.,-13.),(i*15.+8.,-6.,i*15.-4.,10.,i*15.-10.,12.),()],RED,a=.958)
 for i in range(4):
  nx=lerp(1172.+19.4*i,1126.+21.0*i,u)-6.*sin(pi*u)
  ny=lerp(570.-1.76*i,588.+.5*i,u)
  run=lerp(27.-(i==3)*3.,37.-(i==2)*2.,u)
  rise=lerp(27.-(i==3)*4.,29.-i*1.8,u)
  alpha=1.-S(self.u,.104,.59) if i==3 else 1.
  with v.at(nx,ny):
   v.curve([(0.,0.),(.19*run,-.32*rise,.72*run,-.91*rise,run,-rise),(.87*run,-.74*rise,.27*run,-.13*rise,.0,.0),()],RED,a=alpha)
def setup():
 if getattr(ink.Turn,'_braid',False):return
 ink.Turn._braid=True
 before=ink.Turn.draw
 old=ink.Turn.suit
 def suit(f):
  # Behind the chin, before the neck and the lock by the ear.
  key=f.path('M1229 680 L1280 658 L1336 665 L1278 740 Z',
         'M1043 784 L1095 758 L1174 747 L1084 825 Z',f.turn,.25)
  f.v.path(key,f.dark)
  return old(f)
 fringe=ink.Turn.fringe
 def loose(f):
  fringe(f)
  u=f.turn
  g=S(f.u,.197,.657)
  x=lerp(1096.,995.,u)-10.81*sin(pi*u)
  y=lerp(470.,484.,u)
  if g>.12:
   with f.v.at(x,y,g,.0,.67+.33*g):
    f.v.curve([(-7.,-122.),(-61.,-158.,-108.,-118.,-159.,-94.),(-107.,-135.,-45.,-158.,-7.,-122.),()],f.dark,a=S(f.u,.463,.841))
 ink.Turn.fringe=loose
 def draw(self,a,b,c=None,*args,**kw):
  if a.startswith('M1124 360') and b.startswith('M1057 354'):return
  if a.startswith('M1192 1120'):return
  if a.startswith('M1143 1105'):
   before(self,a,b,c,*args,**kw)
   return braid(self)
  return before(self,a,b,c,*args,**kw)
 ink.Turn.draw=draw
 ink.Turn.suit=suit
 arcface.Face.expression=expression
 form.install()
def keyposes(name,root=None):
 if name=='IndigoB3' and root is None:
  from carmine26 import read
  maps=[read(name+'-start.json','d30e8e7bf87f28ea188f996c49dec3a0660b723852f16d574e0504f4845fa690'),
        read(name+'-end.json','273903ead71e36d1520241c3a3fd779bd1c31ed91028435892b50a19c33bea06')]
 else:
  if root is None:root=here/'blender'
  maps=[]
  for suffix in ('-start','-end'):
   maps.append(json.loads((root/(name+suffix+'.json')).read_text('ascii')))
 curves={}
 for tag in set(maps[0])|set(maps[1]):
  a,b=(np.asarray(dic.get(tag,0.),float)for dic in maps)
  curves[tag]=a,b
 # Continue the outer shoulder under, well beyond the woven border.
 a,b=curves['a5c81430']
 a[9:12,1]=[42.,153.,291.]
 b[9:12,1]=[44.,96.,79.]
 # Both chevrons run out below the crop, including in the breakdown.
 for k,name in enumerate(('f3398391','10714151')):
  a,b=curves[name]
  a[0]=(-5.,18.+k*3.)
  a[-1]=(-5.,20.+k*3.)
  a[1]=(-8.,-18.+4.*k)
  a[-2]=(-8.,-18.+4.*k)
  b[0]=(-50.,58.)
  b[-1]=(-50.,58.)
  b[1]=(-28.,16.)
  b[-2]=(-28.,16.)
 form.setdrawing(curves)
def install():
 setup()
 keyposes('IndigoB3')
