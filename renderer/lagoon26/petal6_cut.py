"""One tie with two ends. The longer point slips over the pillow.
The drawing lives below the sleeve wind and cat's waking ear tracks.
"""
from functools import lru_cache
from paper import *
from stagebody import matte
import daydoze

INK=0xff17274a
LINEN=0xfffef3e2
RUBY=0xffff5e41

def tucked(v):
 # Free the pillow corner. The crease in it turns toward the elbow.
 v.curve([(1007.,857.),(1058.,838.),(1165.,826.),
          (1188.,860.,1218.,915.,1183.,963.),
          (1177.,971.),(1169.,967.),(1145.,952.),(1100.,916.),
          (1041.,881.),(1014.,865.),()],INK)
 v.curve([(1013.,848.),(1118.,847.),(1159.,842.),
          (1189.,881.,1202.,913.,1173.,967.),
          (1168.,960.,1159.,947.,1151.,942.),
          (1161.,953.,1169.,969.,1164.,973.),
          (1098.,939.),(1059.,907.),(1022.,884.),(1013.,867.),()],LINEN)

def loose_end(v):
 # Cut out the superposed free end before rebuilding the exposed corner.
 aperture=shape((1020.,831.),(1092.,846.),(1205.,823.),(1266.,816.),
       (1318.,797.),(1360.,775.),(1400.,755.),(1450.,735.),(1539.,732.),
       (1539.,1029.),(1186.,1029.),(1182.,956.),
       (1156.,939.),(1058.,896.),(1025.,880.),())
 v.c.drawPath(aperture,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear))
 # Finish her short sleeve and the narrow armpit crease. Keep a little
 # air between the two sides of the elbow above the red cloth.
 v.curve([(1298.,799.),(1414.,751.),(1432.,726.),
          (1441.,748.,1450.,773.,1455.,795.),
          (1385.,823.),(1207.,872.),(1175.,850.),()],INK)
 v.curve([(1207.,815.),(1251.,807.),(1294.,790.),(1377.,754.),(1425.,726.),
         (1435.,748.,1445.,777.,1449.,800.),
         (1351.,831.),(1245.,872.),(1198.,821.),()],LINEN)
 v.curve([(1242.,837.),(1258.,807.,1266.,785.,1271.,761.),
         (1290.,765.),(1297.,781.),
         (1277.,798.,1260.,818.,1258.,837.),()],INK)
 v.curve([(1311.,801.),(1334.,768.),(1366.,738.),
         (1410.,737.),(1398.,757.),(1340.,807.),(1301.,812.),()],LINEN)
 v.curve([(1275.,825.),(1314.,788.,1358.,750.,1403.,746.),
         (1374.,755.,1330.,801.,1313.,827.),()],INK)
 v.curve([(998.,761.),(1026.,772.,1101.,819.,1142.,811.),
          (1181.,841.),(1024.,825.),()],LINEN)
 v.curve([(1116.,757.),(1131.,777.,1137.,802.,1122.,824.),
         (1157.,890.),(1223.,876.),(1243.,845.),(1193.,798.,1147.,765.,1108.,750.),()],INK)
 tucked(v)
 # Her kerchief rests on the pillow only up to the edge of the linen.
 v.curve([(1010.,851.),(1096.,872.),(1182.,888.),
         (1181.,910.,1124.,924.,1024.,887.),(1015.,868.),()],0xffb77d61,0.,.125)
 v.curve([(982.,750.),(1042.,780.,1089.,824.,1166.,831.),
         (1296.,843.,1399.,692.,1516.,823.),
         (1427.,783.,1381.,923.,1235.,912.),
         (1102.,902.,1014.,891.,982.,812.),()],INK)
 v.curve([(977.,754.),(1031.,780.,1084.,829.,1164.,837.),
         (1296.,847.,1397.,709.,1496.,812.),
         (1427.,796.,1365.,916.,1235.,906.),
         (1093.,897.,1017.,878.,984.,816.),(973.,785.),()],RUBY)
 v.curve([(975.,750.),(991.,770.,1024.,809.,1059.,824.),
          (1018.,813.,988.,780.,975.,750.)],INK)

def knotwork(v,img):
 v.c.drawImage(img,.0,.0)
 loose_end(v)

@lru_cache(1)
def knot():
 return matte(imagefile('snooze'),knotwork)

def rest(v,u,p):
 from motion import draw_cel
 h=794.+52.*p
 w=1.5*h
 with v.at(1305.-85.*p,1098.,1.,-4.+3.*p):
  v.c.translate(-.495*w,-h)
  draw_cel(v,'snooze',knot(),w,h,sk.Paint(AntiAlias=True),
          sampler('best' if h*v.k>1095.68 else 'linear'))

def install():
 daydoze.rest=rest
