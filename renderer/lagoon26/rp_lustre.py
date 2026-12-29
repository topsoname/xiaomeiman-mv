"""Light on moving cels in the actor's own coordinate system.
A reflection on the back of the photograph, and the answering glint in the
cat's eyes. Everything, including toes and hairpin, rides the original rig.
"""
from paper import *
from rp_tint import field,gradient
import motion,motion_eyes as eyelid,catpress as kitten
from breezy import breath

pose=motion.animate_face
flower=kitten.flower
paw=kitten.paw
INK=0xff152647
HONEY=0xffffad48
RUSSET=0xffad1b27
PEACH=0xffe07f5f

def warmth(t):
 return S(t,98.199,98.337) if t<101.522 else .0

def back(v,t,a):
 # The glass and the fingertips are in the same inverse-projection field.
 p=shape((1217.,502.),(1337.,518.),(1276.,677.),(1258.,668.),
         (1246.,665.,1225.,672.,1208.,673.),(1202.,676.),(1156.,673.),())
 with v.at():
  v.clipshape(p)
  x=lerp(1090.,1428.,S(t,94.862,95.634))
  gradient(v,(1208.,499.),(1267.,682.),[op(J,.219*a),op(N,.0),op(D,.28*a)],[.0,.73,1.])
  gradient(v,(x-82.,532.),(x+58.,607.),
    [op(C,k*a) for k in (.0,.067,.134,.071,.024,.0)],[.0,.234,.363,.446,.614,1.])
  v.line(1215.,501.,1338.,517.,L,5.4,.465*a)
 # Negative space at the curled little finger and a blush under the thumb.
 v.curve([(1203.,680.),(1208.,689.,1225.,695.,1252.,695.),
  (1243.,696.,1234.,697.,1223.,693.),(1212.,690.,1206.,687.,1203.,680.)],PEACH,.0,.492*a)
 v.curve([(1168.,816.),(1178.,823.,1188.,815.,1199.,799.),
  (1198.,814.,1182.,824.,1171.,824.),(1169.,823.,1168.,816.)],PEACH,.0,.269*a)
 v.curve([(1276.,712.),(1283.,709.,1294.,706.,1304.,700.),
   (1291.,715.,1284.,723.,1280.,745.),(1274.,733.,1274.,718.,1276.,712.)],PEACH,.0,.214*a)

def flame(v,t,a):
 # Inside the actual five petals. Sun on the top lip and a darker return
 # under the short petals make the disc read as a clip lying on the hair.
 v.curve([(796.,167.),(798.,142.,822.,133.,838.,153.),
         (823.,142.,806.,147.,796.,167.)],HONEY,.0,.519*a)
 v.curve([(743.,190.),(741.,169.,760.,157.,775.,165.),
         (760.,162.,748.,174.,743.,190.)],HONEY,.0,.5*a)
 v.curve([(794.,249.),(809.,287.,845.,273.,842.,249.),
         (844.,286.,800.,297.,794.,249.)],RUSSET,.0,.53*a)
 v.curve([(839.,238.),(866.,233.,874.,223.,872.,203.),
         (887.,224.,863.,246.,839.,238.)],RUSSET,.0,.433*a)
 v.curve([(742.,245.),(753.,267.,770.,266.,790.,247.),
         (781.,261.,751.,279.,742.,245.)],RUSSET,.0,.367*a)
 v.curve([(797.,270.),(822.,303.,856.,275.,851.,244.),
         (847.,277.,819.,292.,797.,270.)],0xff030e2b,.0,.521*a)
 v.oval(807.,212.,39.,39.,RUSSET,.41*a)
 v.oval(804.,210.,36.,35.,C,a)
 v.oval(799.3,204.,10.2,8.6,WH,.921*a)
 g=breath(t,94.868,95.121,95.521)
 field(v,790.,173.,66.,53.,HONEY,.194*a*(.5+g))
 # Shading just under the sailor knot stays behind the top seam.
 v.curve([(856.,884.),(867.,902.,897.,890.,914.,894.),
         (910.,898.,880.,890.,863.,902.)],RUSSET,.0,.382*a)

def pin(v,t):
 flower(v,t)
 a=warmth(t)
 if a<.001:return
 k,twist=kitten.bend(t)
 with v.at(440.+1.23*k,396.+2.31*k,1.,twist):
  v.c.translate(-440.,-396.)
  v.curve([(385.,392.),(383.,372.,401.,358.,419.,373.),
          (400.,365.,388.,378.,385.,392.)],HONEY,.0,.529*a)
  v.curve([(466.,373.),(477.,364.,498.,360.,505.,381.),
          (495.,365.,480.,371.,466.,373.)],HONEY,.0,.47*a)
  v.curve([(438.,433.),(448.,456.,490.,455.,483.,423.),
          (494.,452.,450.,471.,438.,433.)],RUSSET,.0,.489*a)
  v.curve([(395.,445.),(412.,459.,431.,441.,436.,428.),
          (430.,458.,403.,462.,395.,445.)],RUSSET,.0,.446*a)
  v.oval(443.,399.,33.,31.,RUSSET,.419*a)
  v.oval(440.3,396.36,34.1,31.5,C,a)
  v.oval(435.8,391.,9.,8.,WH,.879*a)
  if k>.001:
   # The toe is in front of the petal. Keep the shadow attached to the
   # moving lower contour even as the flower rotates on its spring.
   v.clipshape(shape((424.,374.),(406.7,330.45+6.*k,459.,318.6+7.5*k,469.3,349.+4.2*k),
                        (473.,360.+k*4.,468.,367.,462.,373.),()))
   v.c.translate(440.,396.)
   v.c.rotate(-twist)
   v.c.translate(-440.-1.23*k,-396.-2.31*k)
   p=kitten.push(t);x=5.47*p;y=11.26*p
   with v.at(4.1,9.4-2.3*k):
    v.curve([(396.2+1.2*p,300.+.62*y),
       (386.6+1.88*p,325.5+y,409.+x-1.3*p,343.3+y,447.1+x,325.34+y),
       (457.8+x,325.7+y,464.5+x,330.7+y,480.66+x,326.17+y),
       (486.,271.),(401.,273.),()],RUSSET,.0,.54*a*k)

def knead(v,t):
 paw(v,t)
 a=warmth(t)
 if a<.001:return
 p=kitten.push(t)
 with v.at(5.47*p,11.26*p):
  v.curve([(398.,315.),(403.,326.,411.,330.,434.,325.),
   (415.,332.,402.,331.,398.,315.)],0xffcd9375,.0,.562*a)

def look(v,t,a):
 # An eye movement, not a bounce of the entire kitten. Catchlights
 # disappear behind the original lids at their original closure.
 blink=eyelid._blink('crown',t)
 arrive=breath(t,98.532,99.026,99.614)
 up=breath(t,99.868,100.157,100.768)
 c=a*(1.-S(blink,.02,.41))
 for s,(x,y) in enumerate(((516.,197.),(632.,174.))):
  if c>0.:
   v.dot(x-3.2-1.4*arrive+.69*up,y-3.8+2.39*arrive+1.48*up,3.94,C,c)
   v.dot(x+3.5,y+3.8,1.83,L,c*.914)
 for x,y in ((513.,225.),(649.,198.)):
  for i in (-1,0,1):
   v.line(x+7.3*i-1.18,y-1.54*i+4.3,x+7.3*i+1.21,y-1.54*i-4.3,
          R,2.83,a*(.573+.219*blink+.118*up))
 # Thin reflected edges on the inside of the ears and under the paw.
 v.curve([(628.,76.),(630.,60.,639.,44.,653.,34.),
   (644.,54.,649.,76.,660.,94.),(647.,84.,639.,80.,628.,76.)],F,.0,.467*a)
 v.curve([(399.,110.),(390.,81.,406.,60.,471.,90.),
          (412.,69.,398.,79.,399.,110.)],P,.0,.536*a)
 v.curve([(598.,326.),(606.,354.,629.,353.,641.,340.),
   (636.,356.,602.,357.,598.,326.)],0xff433550,.0,.336*a)
 v.curve([(732.,295.),(757.,317.,806.,317.,820.,301.),
    (798.,321.,749.,324.,732.,295.)],PEACH,.0,.297*a)
 v.curve([(348.,234.),(377.,224.,391.,225.,414.,230.),
    (398.,231.,377.,228.,348.,234.)],RUSSET,.0,.633*a)

def cel(name,t,out,outside,mirrored=False):
 pose(name,t,out,outside,mirrored)
 if name=='print' and 94.836<t<96.612:
  a=S(t,94.836,95.029)*S(t,96.612,96.297)
  sf=eyelid._surface(out)
  v=Paper(sf.getCanvas(),t)
  if not outside(1130,481,1363,835):back(v,t,a)
  if not outside(732,132,889,295):flame(v,t,a)
 if name=='crown' and 98.199<t<101.522 and not outside(348,17,829,369):
  sf=eyelid._surface(out)
  look(Paper(sf.getCanvas(),t),t,warmth(t))

def install():
 motion.animate_face=cel
 kitten.flower=pin
 kitten.paw=knead
