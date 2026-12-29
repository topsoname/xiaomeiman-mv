"""Answer at the harbour rail, recorded once for all later uses of print 01.
The same cat geometry and light are used for the animated pose and the negative.
"""
from seatmate import *
import seatmate as skiff
import seaphoto as photo
import prints
from rp_tint import gradient,field,edge,brush

class Pier(Head):
 def ear(self,v,s,w):
  e=self.ears(s)
  p=e.path(PINNA)
  v.path(p,FUR)
  # Warm light in the ear turned towards the sun, sky in its partner.
  with v.at():
   v.clipshape(p)
   if s>0:
    e.mark(v,((-13.,-125.),(-58.,-61.,-60.,-26.,-65.,3.),
      (7.,-8.),(-25.,-45.,-19.,-96.,-13.,-125.),()),mix(FUR,F,.39))
   e.mark(v,DARK if s<0 else FOLD)
  if s<0:edge(v,p,12.,6.,0xffffd887,.73)
  edge(v,p,-13.,-4.,0xffdaad98,.27 if s<0 else .29)
  v.path(p,INK,w)
 def show(self,v,pen=8.45,beard=True):
  for s in (-1,1):self.ear(v,s,pen)
  p=self.contour
  v.path(p,FUR)
  # A reflected strip under the jaw, a much thinner warm edge up top.
  edge(v,p,-8.,-18.,0xffcebbb9,.255)
  edge(v,p,15.,7.,0xffffdf9d,.55)
  with v.at():
   v.clipshape(p)
   field(v,-145.,-90.,218.,195.,0xffffe2af,.32)
  v.path(p,INK,pen)
  self.features(v)
  if beard:
   for a,b,c,w in self.whiskers():stroke(v,a,b,c,w)

def coat(v,z,c,h):
 x,y=xy(z)
 p=shape((x-106.,y+56.),(x-110.,y+171.,277.,668.,271.,862.),
         (735.,861.),(724.,725.,x+111.,y+163.,x+99.,y+49.),())
 v.path(p,FUR)
 with v.at():
  v.clipshape(p)
  gradient(v,(324.,701.),(655.,837.),[op(P,.11),op(FUR,0.),op(0xffaeb8d8,.23)],[.0,.45,1.])
  # The low sun is behind the near ear. A cast from the jaw lands on
  # the chest; the two ends of the neckerchief stay safely out of it.
  with v.at(x+17.,y+62.):v.path(h.contour,0xffd79c80,.0,.285)
  with v.at(*xy(c.root),1.,c.angle):
   v.oval(10.,24.,94.,75.,0xffbc7773,.24)
 edge(v,p,21.,4.,0xffffd694,.519)
 v.path(p,INK,8.32)

def dock(v,u):
 # At the rear of the top plane the sun catches a fine warm lip.
 # Past the post she blocks that reflection all the way to the face.
 v.box(-123.,814.,1264.,256.,INK)
 with v.at():
  v.clip(-123.,818.,1264.,21.)
  gradient(v,(155.,830.),(841.,825.),[0xff6386b3,0xff455e89,0xff2a4267],[.0,.45,1.])
  field(v,209.,821.,160.,24.,P,.661)
  v.path(shape((279.,816.),(726.,816.),(769.,837.),(312.,837.),()),INK,.0,.627)
  v.line(-123.,819.,1156.,819.,C,3.,.88)
  for i in (0.,1.):
   v.bar(212.+16.*i+7.*cos(4.*u-i),825.+5.*i,
        73.-28.*i+11.*sin(3.*u+i),0.,C,2.6-.8*i,.76)
 with v.at():
  v.clip(-99.,840.,1220.,270.)
  gradient(v,(493.,836.),(493.,1002.),[0xff294469,N,INK],[.0,.713,1.])
  field(v,217.,843.,189.,142.,J,.104)
 v.line(-115.,837.,1107.,837.,C,3.4,.91)

def foot(v,u,s):
 # The outside contour runs down from the shoulder without crossing the
 # rail. Flex the wrist first, then roll a small amount onto the toes.
 p=.92*breath(u,.512+s*.044,.846+s*.04,1.386)+.69*breath(u,1.56,1.81+s*.054,2.03)
 q=breath(u,.278+s*.096,.46+s*.074,.715+s*.064)
 w=breath(u,1.17,1.484,1.756) if s>0 else .0
 x=500.+s*(111.+3.6*p+6.7*q+9.5*w)
 y=833.+6.7*p-9.9*q-6.6*w+s*1.3+(9.5*S(u,.372,.141) if s>0 else .0)
 pose=(x,y,-s*(1.+.047*p),s*(1.95+2.*q+2.2*w)+.72,1.-.039*p)
 top=((-83.,-44.),(-54.,-91.,17.,-105.,60.,-71.))
 wall=((102.,-38.,95.,28.,56.,40.),(44.,47.,25.,49.,7.,47.),
    (-42.,49.,-70.,24.,-71.,-22.))
 pth=shape(*top,*wall,(-74.,-30.,-76.,-33.,-83.,-37.),())
 # Cast and occlusion are separate. Never draw the ridge through a toe.
 shadow=4.+5.*q+3.*w
 with v.at():
  v.clip(-119.,814.,1241.,177.)
  with v.at(*pose):
   brush(v,pth,-s*(6.+shadow),9.+shadow,0xff06112f,.372)
   brush(v,pth,-s*4.,6.,0xff081632,.42)
 with v.at(*pose):
  v.path(pth,FUR)
  with v.at():
   v.clip(-137.,-14.,286.,105.)
   edge(v,pth,s*4.,-10.,0xffbeb4bc,.293)
  with v.at():
   v.clipshape(pth)
   field(v,s*53.,-44.,99.,95.,0xffffdf98,.229)
  v.path(shape(top[-1][-2:],*wall),INK,8.59)
  v.curve([(-67.,-22.),(-68.,-33.,-78.,-37.,-83.,-37.),
     (-78.,-34.,-76.,-29.,-75.,-22.),(-67.,-22.)],INK)
  v.curve([(-81.,-46.),(-50.,-91.,17.,-110.,63.,-74.),
           (58.,-67.),(18.,-101.,-49.,-87.,-81.,-46.)],INK)
  v.curve([(6.,48.),(9.,32.,9.,17.,1.,5.),
     (14.,16.,18.,33.,15.,47.),()],INK)
  v.curve([(52.,41.),(58.,28.,57.,14.,47.,1.),
     (62.,11.,66.,26.,61.,42.),()],INK)

def kitten(v,u,rail=True):
 g=skiff.pose(u)
 z=complex(skiff.X(u),skiff.Y(u))
 c=ribbon(u,z,g)
 h=Pier(g)
 flag(v,221.+888.j,.62*sin(u*3.255),.46*sin(u*3.679-.767),.511*cos(u*2.171),.811)
 coat(v,z,c,h)
 tails(v,c)
 collar(v,c,z)
 knot(v,c)
 with v.at(*xy(c.root),1.,.583*c.angle+c.wind*.97,c.band):
  v.curve([(-30.,17.),(-11.,30.,24.,29.,38.,3.),
   (36.,28.,21.,38.,4.,36.),(-9.,35.,-23.,27.,-30.,17.)],0xffb62229,.0,.448)
 with v.at(*xy(z)):h.show(v)
 if rail:
  dock(v,u)
  for s in (-1,1):foot(v,u,s)

def install():
 if photo.kitten is kitten:return
 photo.kitten=kitten
 import album
 for m in (photo.negative,prints.printglass,prints.masterpixels,prints.print_tile,album.negative):
  if hasattr(m,'cache_clear'):m.cache_clear()
