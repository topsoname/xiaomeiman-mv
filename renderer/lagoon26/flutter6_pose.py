"""Draw the reaching side under the face before posing ears, ribbon and feet."""
from paper import *
from flutter6_hand import Arm,INK,PEACH,BLEU,UNDER,K
from acting_body import bell,ramp,hinge
from indicate import turn,xy
from breezy import breath
import motion_eyes,motion
import petalcatch as cat
import cv2

base_reach=cat.reach
base_pose=cat.pounce
BEGIN=70.50
RESTORE=72.442

def active(t):return 1.-S(t,72.221,RESTORE)

def shoulder(v,t):
 # The near foreleg overlaps the red band; a warm half-tone follows its
 # weight down the chest. Keep the thin taper on both sides of the joint.
 v.curve([(330.,494.),(335.,512.,343.,522.,360.,532.),
   (351.,572.,397.,589.,418.,591.),(423.,610.,400.,639.,420.,676.),
   (449.,718.,496.,729.,531.,715.),(550.,705.,559.,686.,556.,669.),
   (551.,690.,537.,707.,515.,711.),(419.,720.,427.,596.,414.,588.),
   (372.,583.,346.,560.,360.,531.),(351.,527.,341.,517.,330.,494.),()],
   0xffb6827e,.0,.209)
 v.curve([(437.,593.),(437.,640.,453.,697.,502.,700.),
   (476.,686.,450.,649.,451.,610.),(450.,596.,462.,582.,461.,575.),
   (457.,589.,446.,586.,437.,593.),()],BLEU,.0,.379)
 # Contact where the two short digits are folded over the paw.
 v.curve([(407.,521.),(381.,547.,381.,576.,408.,577.),
      (389.,567.,392.,541.,407.,521.)],UNDER,.0,.582)
 v.curve([(429.,545.),(415.,561.,414.,580.,427.,581.),
         (423.,576.,421.,559.,429.,545.)],UNDER,.0,.608)
 v.curve([(345.,490.),(355.,495.,365.,501.,375.,504.),
    (369.,508.,366.,515.,365.,519.),(361.,506.,349.,501.,345.,490.)],0xffb82b25,.0,.641)

def legs(v,t):
 # One ankle crosses in front. Its cast stops short of the far toes.
 v.curve([(639.,872.),(681.,937.,747.,967.,795.,977.),
   (809.,982.,843.,1024.,858.,1041.),(795.,988.,712.,1012.,639.,872.),()],
   BLEU,.0,.472)
 v.curve([(564.,902.),(612.,972.,689.,1028.,738.,1024.),
   (708.,1007.,636.,981.,632.,919.),(615.,922.,589.,918.,564.,902.)],0xffc1adac,.0,.256)
 # Warm returned edge along the belly and the rear hock.
 v.curve([(334.,612.),(334.,682.,367.,734.,394.,759.),
   (372.,723.,363.,670.,359.,629.),(354.,650.,351.,654.,349.,669.),
   (339.,656.,337.,639.,334.,612.)],0xffffce84,.0,.485)
 v.curve([(403.,761.),(445.,824.,487.,843.,511.,854.),
   (486.,832.,422.,781.,403.,761.)],UNDER,.0,.521)
 v.curve([(845.,799.),(884.,905.,897.,782.,980.,872.),
    (939.,841.,912.,871.,897.,870.),(871.,876.,854.,850.,845.,799.)],BLEU,.0,.333)

def kerchief(v,t):
 # Both ends belong to the same knot. The ink tucks underneath the
 # upper one; no second join appears as the scarf flicks past the tail.
 v.curve([(552.,549.),(568.,548.,604.,575.,637.,570.),
    (637.,588.,662.,592.,675.,596.),(619.,588.,583.,558.,552.,549.)],0xffaa292b,.0,.647)
 v.curve([(651.,523.),(673.,514.,700.,477.,731.,465.),
     (703.,483.,693.,542.,651.,542.)],0xffa2212b,.0,.427)
 v.curve([(614.,509.),(632.,505.,643.,515.,642.,528.),
          (638.,517.,623.,514.,614.,509.)],0xffffa76a,.0,.722)
 v.curve([(651.,593.),(686.,607.,745.,580.,794.,561.),
       (740.,580.,726.,624.,651.,593.)],0xffff925e,.0,.731)

def dawn(v):
 # The warm side of this jump matches the cat on the pier. A little
 # reflected blue sits below the cheek and returns along the white tail.
 v.curve([(376.,235.),(388.,205.,401.,176.,423.,154.),
    (430.,181.,434.,197.,431.,211.),(410.,218.,399.,224.,376.,235.)],0xfff5a485,.0,.619)
 v.curve([(334.,269.),(358.,200.,421.,96.,458.,151.),
    (419.,112.,368.,237.,334.,269.)],UNDER,.0,.424)
 v.curve([(504.,519.),(602.,524.,633.,455.,643.,421.),
    (637.,461.,610.,516.,504.,519.)],BLEU,.0,.384)
 v.curve([(859.,769.),(895.,680.,990.,652.,1014.,638.),
    (938.,679.,891.,730.,859.,769.)],UNDER,.0,.619)
 v.curve([(1060.,669.),(1118.,618.,1133.,545.,1149.,517.),
     (1142.,600.,1087.,652.,1060.,669.)],BLEU,.0,.362)
 v.curve([(762.,995.),(829.,1030.,851.,1134.,888.,1140.),
    (833.,1136.,802.,1041.,762.,995.)],0xffd6ad98,.0,.383)

@lru_cache(1)
def light():
 # The line art of the far leg stays in front of the cast on the other
 # one. Respect both the premultiplied silhouette and the dark contour.
 s=sk.Surface(1254,1254)
 c=s.getCanvas();c.clear(0)
 v=Paper(c,cat.SNAP)
 shoulder(v,cat.SNAP)
 legs(v,cat.SNAP)
 kerchief(v,cat.SNAP)
 dawn(v)
 base=imagefile('jump')
 dest=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 c.drawImage(base,0.,0.,sampler('linear'),dest)
 dest.setColorFilter(sk.ColorFilters.Matrix([1.,0.,0.,0.,0.,0.,1.,0.,0.,0.,
     0.,0.,1.,0.,0.,2.12,0.,0.,.0,-.86]))
 c.drawImage(base,0.,0.,sampler('linear'),dest)
 return s.makeImageSnapshot()

def ink(data,t):
 sf=motion_eyes._surface(data)
 v=Paper(sf.getCanvas(),t)
 Arm(t).draw(v)
 v.c.drawImage(light(),.0,.0)

# The near shoulder counters the leading one. One foot is still trailing
# the jump when the other begins to gather back under the body.
CURL=K(70.464,-.86,70.811,-.49,71.164,.154,71.351,-.012,71.589,.96,
       71.732,.731,71.966,-.19,72.256,.0)
KICK=K(70.462,.05,70.86,.95,71.15,.58,71.332,.11,71.674,-.83,
       71.908,-.541,72.149,.01,72.363,.0)
TAIL=K(70.47,-.41,70.86,-.76,71.338,.227,71.689,.854,
       71.98,.11,72.284,-.13,72.382,.0)
def animate(f,loss):
 tracks=[]
 for q in f.freq:
  for wave in (sin,cos):tracks.append(lambda t,o=q,r=wave:r(o*t)*(1.-active(t)*loss))
 f.freq=[]
 f.keyed=tracks+f.keyed

def follow(r):
 motion._bind(r,'jump')
 # The old generic wrist flutter is still part of the outgoing frame.
 # Cross it back only after our forearm has returned to the same pose.
 for f in r.fields:
  if f.rect[:2]==(0,109):animate(f,1.)
  if f.rect[:2]==(474,725):
   animate(f,.74)
   x,y=f.x,f.y
   high=ramp(728.,1012.,x)*ramp(785.,929.,y)*ramp(1061.,945.,y-.32*(x-819.))
   low=ramp(832.,1077.,y)*ramp(514.,746.,x)*ramp(895.,1009.,y-.38*(x-788.))
   f.pose(KICK,12.*high,-13.5*high)
   f.pose(lambda t:KICK(t-.068),4.5*low,13.5*low)
  if f.rect[:2]==(828,216):
   animate(f,.724)
   x,y=f.x,f.y
   q=ramp(777.,398.,y)*ramp(860.,972.,x)
   hinge(f,948.,672.,q,-4.78,TAIL)
   f.pose(TAIL,2.1*q,-8.*q)
 f=r.patch((309,427,659,806),6)
 m=bell(f.x,f.y,444.,580.,146.,183.)*ramp(445.,522.,f.y)
 hinge(f,487.,668.,m,5.4,CURL)
 f.pose(CURL,4.1*m,-5.33*m)
 motion.perform(r,'jump')

@lru_cache(1)
def kinetic():
 # Ink the eyelids once, before meshing, with no process-wide face hook.
 r=motion._Rig('jump',follow)
 r.name='flutter6_reach'
 return r

def surface(t):
 src=imagefile('jump')
 p=np.array(src)
 ink(p,t)
 # Let the neutral wrist arrive first. Only the shading and the minute
 # differences in the ink remain when the outgoing cel is introduced.
 k=1.-S(t,72.286,RESTORE)
 if k<.99999:cv2.addWeighted(p,k,np.asarray(src),1.-k,.0,dst=p)
 from flutter6_lids import blink
 motion.animate_face('jump',t,p,lambda *args:False,True)
 blink(p,t)
 return sk.Image.fromarray(p,src.colorType(),src.alphaType(),copy=True)

def pounce(t):
 return base_pose(t)

def live(v,t):
 z,h,a=pounce(t)
 with v.at(*xy(z),-1.,a,1.):
  v.c.translate(-.5*h,-.5*h)
  kinetic().render(v.c,t,surface(t),h,h,sk.Paint(AntiAlias=True),sampler('linear'),True)

@lru_cache(1)
def fixed():
 r=kinetic()
 s=sk.Surface(1254,1254)
 src=surface(cat.SNAP)
 r.render(s.getCanvas(),cat.SNAP,src,1254.,1254.,sk.Paint(AntiAlias=True),sampler('linear'),True)
 return sk.Image.fromarray(r.raster,src.colorType(),src.alphaType(),copy=True)

def held(v):
 z,h,a=pounce(cat.SNAP)
 with v.at(*xy(z),-1.,a,1.):
  v.c.translate(-.5*h,-.5*h)
  v.c.drawImageRect(fixed(),rect4(0.,0.,h,h),sampler('linear'),sk.Paint(AntiAlias=True))

def reach(v):
 if v.t<BEGIN or v.t>=RESTORE:return base_reach(v)
 return live(v,v.t)
