"""Rest dimensions from the approved front view. The two folds of each
sleeve share its arm bone. The piping is a pair of parallel curved seams."""
import daylight as d
from stagebody import *
from dayeyes import NAVY,PEARL,RED,LIGHT
from indicate import stamp
MILK=0xfffcecd9
SNOW=0xfffdf0dd
DEEP=0xff162443
EDGE=3.67
def ink(v,path,c=MILK,w=EDGE,edge=NAVY):
 if c is not None:v.path(path,c)
 if w>0:v.path(path,edge,w)
 return path
@lru_cache(256)
def breaks(ops,n):
 m=[];a=0j
 for e in ops:
  if len(e)!=6:
   if len(e):a=complex(*e[-2:])
   m.append(e)
  else:
   b,c,u=complex(*e[:2]),complex(*e[2:4]),complex(*e[4:])
   f=b-a;p=a
   for k in range(1,n+1):
    q=k/n;g=1.-q
    r=((a*g+3.*q*b)*g+3.*q*q*c)*g+u*q**3
    l=(b-a)*g*g+2.*q*g*(c-b)+(u-c)*q*q
    m.append(stamp(p+f/n,r-l/n,r))
    f=l;p=r
   a=u
 return m
@lru_cache(256)
def knots(ops,n):
 parts=breaks(ops,n)
 return [len(a)for a in parts],np.fromiter((x for p in parts for x in p),float).reshape(-1,2)
class Plate:
 def __init__(self,actor=None,z=0.,move=None,n=1):
  self.actor,self.z,self.move,self.n=actor,z,move,n
 def form(self,x,y):
  if self.move:return self.move(x,y)
  z=self.z(x,y) if callable(self.z) else self.z
  return self.actor(local(x,y,z))
 def __call__(self,x,y):return d.point(self.form(x,y))
 def controls(self,ops):
  lengths,pts=knots(tuple(ops),self.n)
  coord=project(self.form(pts[:,0],pts[:,1])).ravel().tolist()
  a=[];j=0
  for i in lengths:
   a.append(tuple(coord[j:j+i]));j+=i
  return a
 def path(self,ops):return shape(*self.controls(ops))
 def paint(self,v,ops,c=MILK,w=EDGE,edge=NAVY):
  return ink(v,self.path(ops),c,w,edge)
 def mark(self,v,ops,c=NAVY):
  path=self.path(ops);v.path(path,c);return path
 def seam(self,v,ops,w=EDGE,col=NAVY):return self.paint(v,ops,None,w,col)

class Jacket:
 def __init__(self,q):
  self.q=q
  self.hem=Plate(q.rib,62.)
  self.torso=Plate(move=self.chest,n=4)
  self.sides=[Plate(move=lambda x,y,j=j:self.sleeve(x,y,j),n=4) for j in (0,1)]
 def chest(self,x,y):
  q=self.q
  z=72.+42.*smooth(y,610.,952.)-50.*smooth(y,1024.,1216.)
  p=local(x,y,z)
  z0=q.rib(p)
  # The V seam travels with the breastbone. The two outside edges lift
  # with the tip of the corresponding clavicle.
  for j in (0,1):
   f=smooth(x,560.,399.) if not j else smooth(x,662.,813.)
   z0=lerp3(z0,q.clavicle[j](p),f*smooth(y,1006.,734.))
  return z0
 def sleeve(self,x,y,j):
  q=self.q
  z=50.+41.*smooth(y,701.,982.)
  p=local(x,y,z)
  sleeve=lerp3(q.clavicle[j](p),q.link[j][0](p),smooth(y,671.,936.))
  return lerp3(self.chest(x,y),sleeve,smooth(y,653.,814.))
 def back(self,v):
  m=self.hem
  m.mark(v,[(433.,1144.),(750.,1148.),(754.,1187.),
      (785.,1198.,815.,1257.,851.,1301.),(324.,1301.),
      (349.,1267.,412.,1184.,433.,1182.),()],DEEP)
  m.mark(v,[(436.,1181.),(533.,1191.,691.,1190.,751.,1183.),
     (685.,1194.,536.,1195.,436.,1181.)],MILK)
  for x,dx in ((437.,-84.),(492.,-48.),(554.,-17.),(602.,6.),(679.,25.),(715.,48.),(753.,78.)):
   m.mark(v,[(x,1191.),(x+dx*.35,1214.,x+.81*dx,1263.,x+dx-13.,1303.),
       (x+dx+10.,1303.),(x+dx*.8,1262.,x+.5*dx,1216.,x,1191.)],MILK)
  m=self.torso
  m.paint(v,[(383.,647.),(496.,609.,719.,607.,817.,653.),
    (840.,886.,731.,1037.,769.,1091.),
    (797.,1136.,801.,1166.,748.,1162.),
    (693.,1159.,644.,1162.,591.,1160.),
    (530.,1164.,466.,1152.,436.,1160.),
    (405.,1166.,387.,1136.,419.,1102.),
    (447.,1011.,357.,798.,383.,647.),()],MILK,4.12)
  m.mark(v,[(447.,1125.),(483.,1068.,530.,1008.,577.,960.),
     (516.,1003.,472.,1080.,447.,1125.)])
  m.mark(v,[(489.,1145.),(517.,1121.,551.,1093.,571.,1052.),
     (545.,1086.,525.,1103.,489.,1145.)])
  m.mark(v,[(498.,1156.),(557.,1156.,592.,1148.,610.,1142.),
     (601.,1158.,538.,1157.,498.,1156.)])
  m.mark(v,[(584.,1153.),(622.,1127.,640.,1104.,661.,1064.),
     (636.,1101.,606.,1127.,584.,1153.)])
  m.mark(v,[(648.,1159.),(685.,1155.,701.,1122.,731.,1146.),
     (705.,1134.,680.,1161.,648.,1159.)])
  m.mark(v,[(426.,1158.),(438.,1137.,450.,1132.,474.,1121.),
      (455.,1138.,443.,1136.,438.,1161.)])
  # The free rear corners belong to the blue collar behind each sleeve.
  m.mark(v,[(320.,644.),(300.,729.,214.,808.,197.,858.),
     (221.,864.,264.,893.,295.,913.),(395.,691.),()],DEEP)
  m.mark(v,[(898.,646.),(932.,718.,979.,810.,982.,832.),
    (970.,838.,950.,855.,921.,866.),(815.,658.),()],DEEP)
  self.shorts(v)
 def shorts(self,v):
  left,right=self.sides
  m=left
  m.paint(v,[(310.,659.),(344.,603.,412.,663.,442.,716.),
    (467.,781.,482.,910.,460.,997.),
    (430.,1074.,301.,1044.,259.,1008.),
    (222.,986.,198.,972.,214.,941.),
    (240.,853.,256.,837.,270.,809.),(286.,731.,292.,687.,310.,659.),()],MILK,4.14)
  m.mark(v,[(269.,815.),(289.,792.,310.,742.,319.,711.),
    (300.,755.,279.,791.,269.,815.)])
  m.mark(v,[(351.,686.),(365.,825.,419.,820.,415.,932.),
    (440.,832.,371.,820.,351.,686.)])
  m.mark(v,[(403.,732.),(417.,781.,426.,834.,414.,888.),
    (422.,835.,398.,772.,403.,732.)])
  m.mark(v,[(310.,821.),(359.,880.,387.,916.,406.,963.),
     (389.,882.,350.,862.,310.,821.)])
  m.seam(v,[(231.,914.),(273.,869.,362.,881.,409.,947.)],3.11)
  m.mark(v,[(217.,963.),(235.,916.,337.,925.,407.,990.),
    (369.,1062.,288.,1007.,252.,985.),(228.,974.,222.,959.,224.,955.),
    (221.,956.,218.,961.,217.,963.)],DEEP)
  m=right
  m.paint(v,[(806.,683.),(858.,629.,899.,607.,925.,699.),
   (943.,763.,956.,812.,974.,862.),(999.,926.),
   (1022.,973.,935.,997.,896.,1013.),
   (829.,1024.,771.,992.,764.,934.),
   (751.,843.,770.,723.,806.,683.)],MILK,4.12)
  m.mark(v,[(920.,734.),(929.,774.,944.,800.,962.,830.),
    (947.,789.,933.,762.,920.,734.)])
  m.mark(v,[(877.,686.),(861.,813.,812.,815.,819.,939.),
    (828.,847.,884.,763.,877.,686.)])
  m.mark(v,[(839.,742.),(830.,812.,820.,840.,815.,888.),
    (812.,849.,827.,783.,839.,742.)])
  m.mark(v,[(901.,802.),(877.,864.,845.,893.,818.,934.),
    (850.,866.,883.,841.,901.,802.)])
  m.seam(v,[(808.,942.),(849.,886.,931.,863.,984.,896.)],3.11)
  m.mark(v,[(993.,949.),(969.,905.,873.,946.,817.,987.),
    (849.,1012.,939.,984.,976.,964.),(987.,955.,987.,947.,985.,943.),
    (988.,945.,990.,947.,993.,949.)],DEEP)
 def collar(self,v):
  m=self.torso
  cape=m.mark(v,[(308.,680.),(323.,625.,375.,631.,451.,625.),
      (496.,621.,490.,589.,530.,606.),(547.,611.),
      (539.,620.,533.,625.,526.,626.),
      (574.,683.,604.,743.,623.,826.),
      (650.,734.,686.,663.,706.5,631.91),
      (693.,625.76,685.7,620.,682.1,609.24),
      (725.,594.,734.,615.,758.,625.),
      (816.,644.,901.,607.,921.,681.),
      (871.,624.,829.,739.,783.,809.),
      (723.,877.,703.,935.,630.,928.),
      (538.,944.,507.,925.,461.,815.),
      (412.,713.,354.,624.,308.,680.)],DEEP)
  # Paired parallel piping cut to points at the centre. Both halves
  # are continuously visible when the camera lifts.
  with v.at():
   v.clipshape(cape)
   strip=m.path([(306.,636.),(386.,583.,498.,793.,623.,873.),
                           (749.,786.,843.,583.,927.,636.)])
   for col,width in ((SNOW,28.51),(DEEP,7.36)):
    trim=sk.Paint(pm(col,1.,width))
    trim.setStrokeJoin(sk.Paint.kMiter_Join)
    v.c.drawPath(strip,trim)
  # A small white inset at the sailor neckline, clear of the throat.
  m.mark(v,[(568.,717.),(590.,708.,663.,699.,682.,721.),
       (648.,797.,626.,833.,623.,849.),(616.,814.,586.,756.,568.,717.)],LIGHT)
  m.seam(v,[(568.,717.),(606.,702.,658.,702.,682.,721.)],3.4)
  m.mark(v,[(554.,663.),(588.,669.,600.,680.,614.,695.),
           (601.,684.,585.,676.,554.,663.)])
  m.mark(v,[(681.,662.),(654.,670.,639.,682.,630.,694.),
           (651.,674.,673.,670.,681.,662.)])
