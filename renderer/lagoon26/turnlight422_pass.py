"""Re-ink the 20 inbetweens as the portrait turns away from the kitten.
Use the original actor, timing, pins and armature. All coordinates are
on the 1920-unit drawing board before the live camera transform.
Install after glance303_pass for the SeaPhoto family.
"""
from paper import shape, S
from math import pi,sin
from functools import wraps
import nacre6_cut as nc
import numpy as np
def four(raw):
 return np.array([a for r in raw for a in r],np.float64).reshape((-1,2))
def ghost(curve,t):
 # Divide the return at t and shrink the third arc into the future fork.
 a,b,c,d,e,f,g=four(curve)[::-1]
 j,r,k=[p+(q-p)*t for p,q in ((d,e),(e,f),(f,g))]
 l,m=j+(r-j)*t,r+(k-r)*t
 low=l+(m-l)*t
 return np.array([a,b,c,d,j,l,low,low,low,low,m,k,g])
ROOT=four([[1527,499],[1585.9,554,1694.5,730.1,1575,779],[1622.2,768.3,1649.3,732.1,1643,684],[1668,732.2,1654,789,1594,803],[1769,785,1589.7,549.3,1527,499]])
REST=four([[1468,638],[1493.3,689.6,1499.3,763.1,1450,803],[1469.1,789.9,1489.1,772.2,1493,748],[1491.6,790.9,1459.8,829.7,1420,844],[1525.6,815.2,1514.2,713.5,1468,638]])
SMALL=ghost([[1471.,480.],[1512.,510.,1569.,580.,1566.,643.],[1557.,581.,1505.,516.,1471.,480.]],.363)
FORK=four([[1472,495],[1520.4,541.3,1558.2,642.3,1515,703],[1541.7,670.8,1545.3,627.8,1538,588],[1552.3,610.1,1556,635.2,1556,661],[1564.7,595.7,1517.9,535.5,1472,495]])
INNER=ghost([[1445.,619.],[1471.667,679.667,1456.333,723.333,1399.,750.],[1445.667,722.667,1461.,679.,1445.,619.]],.343)
FLICK=four([[1362,705],[1366.8,754.4,1330.3,804.3,1283,818],[1314.3,810.2,1338.7,798.8,1355,769],[1352.2,786.4,1347,800,1331,818],[1362,799,1372.9,741.3,1362,705]])
willow=np.array([0.,.42,.84,1.,.74,.56,.52,.75,.99,1.,.78,.26,.0])[:,None]
def key(pts):
 matrix=pts.reshape((-1,2))
 p=matrix[1:].reshape((-1,6))
 return shape(tuple(matrix[0]),*p.tolist(),())
def stretchmark(ta,base,target,wind):
 # Interpolate both sides of the fork in their own moving tangent space.
 # Never turn the two middle cubics backwards through one another.
 u=np.clip(ta,0.,1.)
 ii=lambda a:a[:,0]+1j*a[:,1]
 p=ii(base)
 q=ii(target)
 a=p+u*(q-p)
 for idx in (0,3,6,9,12):
  if idx==12:continue
  j=(idx-1)%12
  k=(idx+1)%12
  if idx==6 or idx==9:continue
  for h in (j,k):
   old=p[h]-p[idx];new=q[h]-q[idx]
   a[h]=a[idx]+old*(1.-u+u*abs(new/old))*np.exp(1j*u*np.angle(new/old))
 v=q[10]-q[9];v1=p[10]-p[9]
 d0=np.angle(v1/v)
 # Move the return as a unit with the developing tine.
 r=np.exp(1j*d0*(1.-u))
 a[10]=a[6]+v*r*(u+(1.-u)*abs(v1/v))
 a[5]=a[6]+(p[5]-p[6])*(1.-u)+(q[5]-q[6])*u
 d=(q[7:10]-q[6])*r*u
 a[7:10]=a[6]+d
 a[10]+=d[-1]
 return np.stack((a.real,a.imag+wind*sin(pi*u)),axis=-1)
def trail(t,p,q,g,delay):
 w=sin(pi*t)
 if p is INNER:return stretchmark(t,p,q,3.)+np.array([4.75*sin(pi*t),0.])
 r=p+t*(q-p)
 r[:,1]+=g*w
 return r
from contextlib import contextmanager
def stretch(fig):
 x=fig.lag
 w=sin(pi*x)
 flare=trail(x,ROOT,REST,6.45,.011)
 small=stretchmark(x,SMALL,FORK,6.)
 s1,s2,s3=waves=tuple(sin(j*pi*x) for j in (1.,2.,3.))
 # The highlight narrows as the lock rotates past the stroke behind it.
 dx=-9.91*s1-5.62*s2-2.87*s3
 dy=-14.8*s1-1.103*s2+.62*s3
 v=1.-.53931*s1-.0708*s2-.01695*s3
 t=pi/180.*(.862*s1+.288*s2)
 from math import cos
 ax,ay=cos(t),sin(t)
 pos=small[0].copy()
 small=(small-pos)@np.array([[ax,ay],[-ay,ax]])*v+pos+(dx,dy)
 return flare,small
def gap(p,origin,delta,w):
 if w<=0.:return None
 coords=np.array(p,dtype=float).reshape((-1,2))
 return key(origin+(coords-origin)*w+delta)
def clip(v,p):
 if p is not None:v.clipshape(p,True)
def hollow(f,coat=False):
 k=1.-S(f.u,.027,.483)
 # Negative space visible below the two moving tips.
 if k>.003:
  d=f.lag*np.array([-211.,108.])
  if not coat:clip(f.v,gap([1519,740,1516,760,1507,771,1500,784,1506,788,1514,790,1518,791,1531,780,1528,759,1519,740],
    np.array([1519.,748.]),d,k))
  clip(f.v,gap([1490,789,1492,797,1491,797,1490,808,1496,806,1503,804,1511,799,1503,796,1498,793,1490,789],
   np.array([1499.,799.]),d,k))
def throat(f):
 x=f.lag;w=S(f.u,.534,.964)
 if w<.001:return
 v=f.v
 rot=(1.-x)*np.array([192.,-62.])
 # A sliver of sky is visible through the last S before the hair settles.
 ww=S(f.u,.686,.973)
 if ww>.004:
  clip(v,gap([1585,770,1590,789,1584,822,1578,828,1584,802,1584,787,1585,770],
      np.array([1584.,805.]),(1.-x)*np.array([92.,29.]),ww))
 # The slot grows from under the bob as the shoulder falls away.
 clip(v,gap([1368,818,1360,829,1346,838,1320,845,
             1344,844,1361,832,1368,818],np.array([1360.,826.]),rot,w))
# Anchor matching follows the *negative space* of the bob. Each deep
# notch lies between corresponding locks throughout the turn.
A=[
 [1772,696],
 [1818,726,1888,758,1889,807],
 [1890,847,1856,862,1818,868],
 [1873,853,1870,819,1845,793],
 [1849,829,1825,840,1798,847],
 [1873,825,1816,766,1750,729],
 [1807,803,1766,860,1661,841],
 [1717,849,1759,818,1726,776],
 [1729,836,1687,825,1648,820],
 [1646,820,1644,821,1635,824],
 [1625,832,1588,835,1555,833],
 [1571,832,1580,827,1586,822],
 [1560,835,1528,835,1506,820],
 [1519,824,1530,820,1535,816],
 [1502,819,1494,821,1476,814],
 [1464,818,1443,818,1428,808],
 [1437,811,1444,812,1455,812],
 [1453,811.5,1452,811,1450,810],
 [1466,810,1475,810,1478,808],
 [1477,807,1477,806,1476,804],
 [1476,804,1475,803,1475,802],
 [1475,801,1474,800,1474,800],
 [1466,785,1458,763,1453,746],
 [1412,769,1366,770,1339,753],
 [1394,766,1416,719,1411,669],
 [1395,733,1347,749,1310,733],
 [1414,743,1402,627,1393,610],
 [1280,365]
]
B=[
 [1671,596],
 [1699,637,1818,663,1852,721],
 [1867,743,1874,772,1863,798],
 [1871,755,1852,735,1835,720],
 [1873,803,1823,831,1797,835],
 [1877,794,1797,704,1737,674],
 [1833,809,1723,933,1632,891],
 [1729,930,1733,782,1653,724],
 [1693,829,1638,862,1590,862],
 [1675,851,1677,775,1584,683],
 [1617,814,1587,886,1510,867],
 [1570,877,1593,799,1572,746],
 [1555,825,1474,944,1407,886],
 [1470,924,1512,860,1515,796],
 [1491,866,1432,872,1412,870],
 [1389,878,1361,885,1330,862],
 [1353,874,1378,875,1392,867],
 [1384,867.4,1366,867.3,1352,865],
 [1387,867,1411,854,1416,806],
 [1373,878,1320,830,1305,887],
 [1301,877,1303,861,1309,858],
 [1293,865,1291,887,1292,895],
 [1284,879,1280,863,1283,852],
 [1268,858,1232,859,1218,842],
 [1245,857,1262,850,1274,823],
 [1259,820,1241,816,1233,804],
 [1312,829,1342,726,1344,697],
 [1253,331]
]
def outline(u):
 a=four(A[:-1]);b=four(B[:-1])
 h=sin(pi*u)
 d=a+(b-a)*u
 weights=np.interp(np.arange(len(d))/3.,[0.,3.,6.,9.,12.,17.,20.,23.,26.],[-13.,0.,-3.,13.,15.,10.,-1.,-4.,-12.])
 d[:,0]+=10.*h;d[:,1]+=h*weights
 d[19,1]-=8.*h
 d[29:32,0]+=np.array([19.,29.,21.])*h
 d[29:32,1]-=np.array([6.,7.,8.])*h
 d[38:41,1]+=np.array([8.,12.,6.])*h
 d[43:48,0]+=np.array([4,12,20,11,4])*h
 d[43:48,1]+=np.array([4,9,13,4,1])*h
 d[47,1]+=1.5*h
 d[70:73,0]-=np.array([1.5,3.,2.])*h
 return d
# The forelock passes in front of the upper gust. These are two locks,
# not one piece of negative space that can flip inside out.
W0=four([
 [1503,177],
 [1611,160,1728,225,1745,347],
 [1760,390,1808,468,1875,486],
 [1901,493,1981,509,2031,490],
 [2024,502,2013,511,1998,514],
 [1926,541,1844,506,1799,478],
 [1838,539,1904,585,1979,595],
 [2030,609,2041,681,2001,727],
 [2001,708,1972,651,1930,637],
 [1925,634,1921,630,1916,627],
 [1931,651,1967,712,1986,715],
 [1941,752,1825,729,1772,696]])
W1=four([
 [1437,76],
 [1561,99,1570,287,1617,358],
 [1632,429,1709,514,1766,537],
 [1823,526,1914,506,1970,576],
 [1966,575,1962,574,1958,572],
 [1925,529,1848,513,1783,545],
 [1857,581,1913,615,1927,672],
 [1931,687,1926,712,1911,739],
 [1923,694,1895,651,1870,627],
 [1777,541,1709,591,1620,546],
 [1638,566,1658,584,1665,590],
 [1668,592,1669,594,1671,596]])
V0=four([
 [1553,147],
 [1657,165,1737,216,1740,326],
 [1807,409,1885,430,1916,547],
 [1928,590,1930,639,1885,678],
 [1943,603,1857,456,1807,415],
 [1763,378,1708,348,1690,284],
 [1677,243,1606,192,1553,147]])
V1=four([
 [1480,120],
 [1545,137,1591,215,1616,299],
 [1660,356,1764,382,1802,425],
 [1829,453,1846,489,1816,503],
 [1857,474,1797,413,1731,393],
 [1655,382,1628,369,1586,330],
 [1549,296,1522,191,1480,120]])
def fan(f,lo,hi,n):
 u=f.lag;h=sin(pi*u)
 d=lo+(hi-lo)*u
 if n:
  d[1:,0]+=h*np.interp(np.arange(1,len(d))/3.,[.0,1.,2.,3.,4.,5.,6.,8.,9.,11.],[0.,14.,16.,7.,8.,13.,4.,-4.,-1.,10.])
  d[1:,1]+=h*np.interp(np.arange(1,len(d))/3.,[.0,1.,2.,3.,5.,7.,9.,11.],[0.,-19.,-11.,-5.,-8.,-4.,-16.,-13.])
 else:
  d[:,0]+=h*14.
  d[:,1]-=h*19.
 return d
def boundary(f):
 u=f.lag
 a=fan(f,W0,W1,1)
 d=outline(u)
 # Both reset points move along a single path.
 a[-1]=d[0]
 return shape(a[0],*a[1:].reshape((-1,6)),*d[1:].reshape((-1,6)),
     np.array(A[-1])+(np.array(B[-1])-A[-1])*u,())
LOWER=('M1619 141','M1730 421','M1715 536','M1555 178','M1423 195','M1702 547','M1526 663','M1624 644','M1588 672','M1625 713','M1515 705')
GLIMMER0=ghost([[1666.,245.],[1666.,295.,1698.,355.,1766.,418.],
          [1706.,375.,1657.,304.,1666.,245.]],.337)
GLIMMER1=four([[1506,162],[1533,227,1574,302,1619,341],[1605,321,1597,309,1588,294],
               [1605,311,1638,331,1658,345],[1602,297,1541,230,1506,162]])
def bright(f):
 t=f.lag
 stroke=stretchmark(t,GLIMMER0,GLIMMER1,7.)
 stroke[7,0]+=7.25*t*(1.-t)**2
 k=sin(pi*t)
 return stroke+np.array([-11.1*k-11.6*k*k,-32.1*k*k])
def canopy(f,p):
 import skia as sk
 h=.46+.54*sin(pi*f.lag)
 pts=p.getPoints(p.countPoints())
 for j,dx,dy in [(8,-14.,0.),(9,-74.,-44.),(10,-31.,-23.)]:
  pts[j]=sk.Point(pts[j].x()+dx*h,pts[j].y()+dy*h)
 return sk.Path.Make(pts,p.getVerbs(),[],p.getFillType())
def steer(path,controls,amount):
 import skia as sk
 pts=path.getPoints(path.countPoints())
 for i,x,y in controls:
  old=pts[i]
  pts[i]=sk.Point(old.x()+amount*x,old.y()+amount*y)
 return sk.Path.Make(pts,path.getVerbs(),[],path.getFillType())
def graft(self,p,a):
 u=self.u
 # The hand-drawn hold has a short triangular cheek shadow which
 # lengthens under the turning chin, then recedes with the foreshortening.
 leave=1.-S(u,.017,.402)
 if a.startswith('M1215 674'):
  return steer(p,[(3,-61.,73.),(4,-55.,21.),(5,-31.,-18.),(6,-10.,6.)],leave)
 if a.startswith('M1252 685'):
  self.neck=steer(p,[(0,7.,-5.),(1,-6.,-3.),(11,-14.,-1.)],leave)
  return self.neck
 if a.startswith("M1229 680"):
  return steer(p,[(0,-4.,5.),(3,1.,-9.)],leave)
 if a.startswith('M1320 474'):
  return steer(p,[(3,16.,-12.),(4,-3.,2.)],leave)
 if a.startswith('M1334 474'):
  return steer(p,[(1,0.,2.),(2,1.,2.),(3,-4.,-1.),(4,-4.,3.),(5,3.,-4.)],leave)
 if a.startswith('M1330 455'):
  amt=S(u,.56,.93)
  p=steer(p,[(2,2.,-1.),(3,17.,-6.),(4,-5.,6.)],leave)
  return steer(p,[(2,1.,-2.),(3,6.,-6.),(4,2.,2.)],amt)
 if a.startswith('M1362 526'):
  return steer(p,[(4,1.,0.),(5,6.,6.),(6,9.,-9.)],leave)
 if a.startswith('M1138 1144'):
  return steer(p,[(5,2.,-7.),(6,2.,-5.)],1.-S(u,.338,.637))
 return p
def ridge(f):
 # Use the earlobe's live arc. Curl the nape back under it while the
 # tip slides up to meet the jaw. No free-standing ink in the notch.
 u=f.u
 if u>.616:return
 w=S(u,.015,.43)
 lift=1.-S(u,.39,.616)
 left=1.-S(u,.07,.315)
 v=f.v
 k=np.array([1395.-9.*f.lag,627.+52.*f.turn])
 base=four([[1351.,648.],
    [1358.,637.,1364.,618.,1369.,619.],
    [1384.,625.,1395.,626.,1415.,620.],
    [1417.,637.,1410.,661.,1397.,660.],
    [1399.,637.,1376.,619.,1351.,648.]])
 end=four([[1366.,628.],
    [1368.,625.,1371.,622.,1377.,622.],
    [1388.,622.,1391.,624.,1408.,621.],
    [1412.,625.,1402.,634.,1396.,637.],
    [1397.,626.,1377.,622.,1366.,628.]])
 d=(base+(end-base)*w-[1395.,627.])*lift+k
 v.path(key(d),f.dark)
def notch(f):
 u=f.u
 vol=S(u,.66,.954)
 if vol<.01:return
 p=gap([1217,738,1219,699,1246,672,1264,647,1241,667,1212,698,1217,738],
       np.array([1251.,663.]),np.array([67.,-45.])*(1.-f.w),vol)
 clip(f.v,p)
def shell(f):
 w=S(f.u,.542,.917)
 if w<.005:return
 d=(1.-f.turn)*np.array([7.,-44.])
 ink=gap([1398,573,1416,585,1449,603,1427,624,
       1438,600,1410,592,1401,595,1400,589,1399,579,1398,573],
       np.array([1403.,581.]),d,w)
 f.v.path(ink,f.dark)
HOLD={"M1267 385":[[1,0.1277,-0.2299],[2,-0.7423,0.9178],[3,3.3105,-3.8393],[4,-1.6531,0.8718],[5,0.7048,-2.2517],[6,2.5143,0.4018],[7,-5.5887,3.0984],[8,-9.0379,-0.4632],[9,-8.9018,-3.1812]],"M1330 455":[[1,-0.7127,-3.1041],[2,-1.844,-1.8433],[3,-5.0547,3.8246],[4,2.3045,-7.0565],[5,2.0648,-3.2806]],"M1334 474":[[1,-1.541,-7.818],[2,7.2174,-9.4077],[3,2.7888,9.5],[4,2.0047,6.7855],[5,-9.5,-9.5]],"M1320 474":[[1,3.563,-4.3723],[2,-3.1711,-2.8154],[3,-7.4639,6.5446],[4,-3.9639,1.5862],[5,3.7667,-1.2141]]}
LAND={"M1267 385":[[1,6.5777,-9.1849],[2,-6.0372,4.806],[3,1.4627,-0.8706],[4,-3.1189,2.4653],[5,-4.0755,3.8434],[6,5.3542,-1.9278],[7,-6.688,1.7747],[8,7.357,-9.1996],[9,8.6598,-4.7361]],"M1330 455":[[1,0.598,-2.99],[2,-1.5483,0.4653],[3,-1.9864,4.8541],[4,-3.5458,-3.3375],[5,0.2563,-0.3279]],"M1334 474":[[1,1.8044,-7.9663],[2,1.4337,0.0338],[3,-1.2776,1.1014],[4,1.0536,-3.8319],[5,-0.7781,4.3745]],"M1320 474":[[1,6.2492,-6.5842],[2,-5.7833,-7.0191],[3,-3.7031,3.903],[4,0.2151,-0.1148],[5,0.0437,0.4244]]}
def facebrush(self,p,a):
 t=a[:9]
 if t not in HOLD:return p
 w=.96
 if self.u<.45:return steer(p,HOLD[t],w*(1.-S(self.u,.0,.425)))
 return steer(p,LAND[t],w*S(self.u,.562,.976))
def nib(path):
 # Give each side of the long tapered cheek curl a separate tangent.
 import skia as sk
 pts=path.getPoints(path.countPoints())
 a,q,b=(np.array(tuple(pts[i])) for i in (4,5,6))
 d=(q-.5*(a+b))
 normal=np.array([d[1],-d[0]])/np.linalg.norm(d)
 shift=max(.0,.5*(2.65-float((b-a)@normal)))
 if shift<=0.:return path
 pts[4]=sk.Point(*(a-normal*shift))
 pts[6]=sk.Point(*(b+normal*shift))
 return sk.Path.Make(pts,path.getVerbs(),[],path.getFillType())
HORN0=four([[1392.61,38.96,1530.4,61.94,1592.,143.],[1567.73,146.09,1454.55,3.22,1341.,125.]])
HORN1=four([[1359.81,-25.79,1475.94,-22.08,1490.,94.],[1452.59,106.01,1434.22,-71.13,1144.,24.]])
def cowlick(f,a,b,kw):
 origin=f.path(a,b,**kw)
 d=np.array([tuple(p) for p in origin.getPoints(7)])
 u=f.lag
 crown=HORN0+(HORN1-HORN0)*u
 crown[:,1]-=11.*sin(pi*u)
 crown[-1]=d[0]
 return key(np.concatenate([d,crown]))
BOW0=four([[1065,391],[823,255,1226,113,1341,154],[1223,121,838,257,1065,391]])
BOW1=four([[756,411],[746,248,891,85,1107,-8],[901,93,760,255,756,411]])
def whisk(f):
 t=f.lag
 p=BOW0+(BOW1-BOW0)*t
 return key(p)
def install():
 if getattr(nc.Turn,'_turnlight422',False):return
 oldpath=nc.Turn.path
 def posed(self,a,b,*args,**kw):
  p=oldpath(self,a,b,*args,**kw)
  if a.startswith("M1009 381"):
   return steer(canopy(self,p),[(4,2.,18.),(5,5.,77.)],S(self.u,.458,.968))
  p=facebrush(self,graft(self,p,a),a)
  return nib(p)if a.startswith('M1267 385')else p
 nc.Turn.path=posed
 original=nc.Turn.draw
 rear=nc.Turn.back
 @wraps(original)
 def reink(self,a,b,c=None,*args,**kw):
  u=self.lag
  v=self.v
  if a.startswith('M1046 373'):return v.path(whisk(self),self.dark)
  if a.startswith("M1519 174"):
   v.path(boundary(self),self.dark)
   growth=S(self.u,.532,.948)
   if growth>.002:
    pick=gap([1511,807,1502,861,1444,872,1416,869,1462,879,1507,849,1511,807],
      np.array([1511.,807.]),(1.-u)*np.array([67.,17.]),growth)
    v.path(pick,self.dark)
   return v.path(key(fan(self,V0,V1,0)),self.dark)
  if a.startswith("M1702 625"):return
  if a.startswith(('M1584 152','M1058 281')):return
  if a.startswith("M1349 113"):
   v.path(cowlick(self,a,b,kw),self.dark)
   glow=S(self.u,.638,.97)
   if glow>.01:
    mark=gap([1350,27,1380,27,1411,39,1444,66,1419,40,1386,27,1350,27],
       np.array([1412.,43.]),(1.-self.lag)*np.array([81.,124.]),glow)
    v.path(mark,self.skin)
   return
  if a.startswith("M1356 615"):return ridge(self)
  if a.startswith(("M1261 324","M1358 464")):return
  if a.startswith('M1334 474'):
   with v.at():
    notch(self)
    return original(self,a,b,c,*args,**kw)
  if a.startswith('M1377 592'):
   shell(self)
  if a.startswith('M1666 251'):return v.path(key(bright(self)),c)
  if a.startswith(LOWER):return
  if a.startswith('M1523 500 C1643'):
   glint,thin=stretch(self)
   return v.path(key(glint),c)
  elif a.startswith('M1468 478 C1514'):
   glint,thin=stretch(self)
   return v.path(key(thin),c)
  elif a.startswith('M1421 617 Q1508'):
   return v.path(key(trail(self.lag,INNER,FLICK,2.,.023)),c)
  return original(self,a,b,c,*args,**kw)
 def back(f):
  with f.v.at():
   hollow(f)
   lift=1.-S(f.u,.047,.676)
   if lift>.004:
    clip(f.v,gap([1637,184,1688,204,1728,250,1728,309,1710,267,1672,219,1637,184],
         np.array([1673.,230.]),np.array([-133.,-49.])*f.lag,lift))
   throat(f)
   return rear(f)
 shoulders=nc.Turn.suit
 def suit(f):
  with f.v.at():
   hollow(f,True)
   return shoulders(f)
 nc.Turn.suit=suit
 nc.Turn.draw=reink
 nc.Turn.back=back
 nc.Turn._turnlight422=True
