"""The last touch.
Cast small tapers at the four points of contact on the moving cel. The cat's
reflected light is clipped into the original eye aperture, before the lean.
"""
from paper import *
import motion as motor,motion_eyes as track,acting_cat as kitten,acting_eyes as eyes
import twinpin26 as star
import cv2
# The light is above the girl, on camera left. A few held edges are harder than
# the cast colour. Keep the lit side of a finger or a cuff free of this ink.
SHEETS=(
 # The forefinger and thumb meet around the weight of the cat.
 ([(315.,801.),(314.,786.,322.,781.,344.,793.),(382.,812.,403.,825.,423.7,846.5),
   (438.,860.,446.,892.,475.,910.),(453.,900.,444.,889.,433.,870.),
   (416.,844.,377.,823.,332.,799.),(321.,792.,317.,796.,315.,801.),()],.84,1.52),
 ([(305.,786.),(297.,808.,308.,831.,339.,842.),(362.,854.),
   (342.,858.,303.,840.,296.,819.),(292.,807.,297.,792.,305.,786.),()],.66,1.05),
 # One hand supports the other at the palm heel.
 ([(264.,886.),(298.,918.,335.,892.,378.,930.),
   (397.,944.,415.,964.,441.,980.),(414.,970.,393.,956.,374.,944.),
   (335.,914.,286.,931.,264.,886.),()],.89,1.57),
 ([(248.,890.),(272.,919.,284.,917.,305.,940.),(279.,926.,262.,925.,248.,890.),()],.49,1.01),
 ([(261.,824.),(264.,840.,281.,865.,299.,896.),(278.,874.,262.,846.,261.,824.),()],.59,1.77),
 ([(276.,813.),(274.,839.,290.,851.,302.,875.),(285.,858.,270.,835.,276.,813.),()],.43,1.36),
 # The soft sleeve throws a wedge rather than an outline over the elbow.
 ([(728.,916.),(740.,886.,749.,883.,769.,899.),
   (794.,915.,825.,936.,837.,957.),(836.,963.),(816.,947.,794.,929.,764.,912.),
   (746.,904.,741.,903.,728.,916.),()],.92,1.77),
 # A small edge of reflected vermilion beneath the kerchief.
 ([(358.,672.),(388.,673.,435.,667.,459.,656.),(426.,674.,380.,683.,360.,685.),
   (345.,693.,336.,706.,326.,726.),(332.,698.,352.,685.,358.,672.),()],.78,1.63),
 ([(322.,727.),(322.,719.,336.,698.,349.,688.),(337.,702.,325.,723.,315.,745.),()],.47,1.47),
 # Far ear below the hair and the nape behind a loose curl.
 ([(350.,414.),(355.,403.,374.,409.,396.,431.),(410.,444.),
   (397.,444.,387.,454.,379.,453.),(366.,449.,353.,444.,346.,441.),
   (365.,442.,380.,433.,390.,436.),(374.,422.,364.,408.,350.,414.),()],.6,1.46),
 ([(773.,534.),(799.,516.,800.,519.,820.,503.),(834.,495.,858.,492.,865.,491.),
    (874.,508.,880.,524.,887.,528.),(856.,529.,830.,527.,817.,524.),
    (821.,542.,830.,558.,843.,572.),(823.,562.,809.,552.,790.,532.),
    (785.,534.,780.,534.,773.,534.),()],.69,1.71),
 ([(767.,392.),(784.,382.,794.,389.,792.,404.),(788.,398.,777.,397.,765.,406.),()],.67,1.06),
 # The paw sits under her chin until it curls.
 ([(575.,531.),(583.,516.,592.,516.,607.,525.),(618.,535.,619.,549.,615.,556.),
   (605.,543.,598.,533.,590.,530.),(584.,528.,581.,528.,575.,531.),()],1.,1.26),
 # The cat touches her nose just once, little cast half-moons meet at contact.
 ([(550.,452.),(544.,465.,558.,476.,577.,488.),
    (562.,486.,547.,480.,546.,467.),(546.,461.,548.,455.,550.,452.),()],.84,.88),
 ([(509.,469.),(531.,469.,537.,481.,537.,501.),
    (530.,488.,522.,479.,505.,479.),(510.,477.,512.,474.,509.,469.),()],.8,1.05)
)
@lru_cache(1)
def stencils():
 planes=[]
 for pts,weight,sigma in SHEETS:
  path=shape(*pts)
  rect=path.getBounds()
  x0,y0=int(rect.left())-7,int(rect.top())-7
  w,h=int(rect.width())+16,int(rect.height())+16
  ba=sk.Surface(w,h)
  cv=ba.getCanvas();cv.clear(0);cv.translate(-x0,-y0)
  cv.drawPath(path,pm(WH))
  mask=np.asarray(ba.makeImageSnapshot())[:,:,3].astype('f')/255.
  core=.52*mask+.48*cv2.GaussianBlur(mask,(0,0),sigma)
  alpha=core*weight
  planes.append((np.s_[y0:y0+h,x0:x0+w],alpha))
 return planes
def shade(rgb,t):
 seat=1.-S(t,197.072,197.246)
 touch=S(kitten.LEAN(t),.433,.95)*seat
 gain=.958-.472*S(t,198.4,199.16)
 for j,(sl,alpha)in enumerate(stencils()):
  move=(seat if j in (10,12) else touch if j>12 else 1.)
  if move<=.0001:continue
  ink=rgb[sl]
  tone=ink[:,:,1].astype('f')
  amount=np.clip((tone-137.)/79.,0.,1.)*alpha*(gain*move)
  ink[:,:,:3]=cv2.subtract(ink[:,:,:3],np.floor(amount[:,:,None]*np.float32([36.7,25.3,5.3])+.5).astype('u1'))
# Affinity of the two irises. A thin reverse crescent remains below the held
# white catchlights. Its colour returns once only, as she opens her eyes.
def under(v,x,y,w,h,angle,glow,kind):
 with v.at(x,y,1.,angle):
  v.c.scale(w,h)
  clip=sk.Path();clip.addOval(sk.Rect.MakeLTRB(-.992,-.992,.992,.992));v.clipshape(clip)
  with v.at(.0,.0,1.,8. if kind else -7.3):
   v.curve([(-.92,.34),(-.26,.69,.51,.54,.81,.264),(.79,.91),(.0,1.),(-.8,.83),()],U,0.,glow*.44)
   v.curve([(-.631,.577),(-.101,.827,.32,.649,.76,.358),
     (.533,.817,.179,.982,-.631,.577),()],0xffFECE8A,0.,glow*.88)
def install():
 if getattr(motor,'_nuzzle26',False):return
 motor._nuzzle26=True
 previous=motor.animate_face
 # Keep all three hooks bound to the touch drawing. The actor time is
 # distinct from the camera clock during the pivot out of profile.
 state=[None]
 def playing(name,t,x,outside,mirrored=False):
  if name!='touch' or not (194.267<star.clock<199.18):
   return previous(name,t,x,outside,mirrored)
  shade(x,t)
  state[0]=t
  try:return previous(name,t,x,outside,mirrored)
  finally:state[0]=None
 motor.animate_face=playing
 paint=kitten.fill
 def black(c,col,*pts):
  path=paint(c,col,*pts)
  t=state[0]
  if t is not None and col==kitten.INK:
   z=kitten.ACKNOWLEDGE(t);a=S(z,.315,1.)
   g=(.48+.4*event(t,195.012,.41)+.17*event(t,197.37,.342))*(1.-S(z,.164,.44))
   if g>.003:
    c.save();c.clipPath(path,True)
    under(Paper(c,t),0.,4.87*z+1.65*a,15.05+9.64*a,17.32*(1.-z)-6.75*a,0.,g,0)
    c.restore()
  return path
 kitten.fill=black
 old=eyes.oval
 def iris(c,x,y,w,h,r,col):
  old(c,x,y,w,h,r,col)
  t=state[0]
  if t is None or col!=eyes.INK or not (578.<x<643. and 26.<h<44.):return
  g=.58+.33*event(t,195.067,.407)+.42*event(t,196.461,.503)
  under(Paper(c,t),x,y,w,h,r,g,1)
 eyes.oval=iris
 motor._rig.cache_clear()
