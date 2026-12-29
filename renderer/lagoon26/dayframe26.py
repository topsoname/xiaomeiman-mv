"""The photograph she frames with her hands. Paint on the articulated
palmar surfaces, with the reflection passing through the same bone space
when the sea replaces the face. No nail plates on the palm side."""
from paper import *
from relay import pool
import framehands as f
from softstop26 import e

def shade(v,ops,amount,color=0xfff1a66b):
 if amount<.005:return
 pen=sk.Paint(pm(mix(WH,color,amount)))
 pen.setBlendMode(sk.BlendMode.kModulate)
 v.c.drawPath(shape(*ops),pen)

def cast(v,a,b,t):
 # The index is a little above the temple. Its projection falls along
 # the fringe rather than crossing her open eye.
 shade(v,[(552.,315.),(552.,333.,586.,334.,641.,330.9),
      (686.,328.,738.,334.,759.,340.4),(728.,341.,674.,339.,625.,343.),
      (582.,345.,556.,347.,552.,330.),()],.245)
 shade(v,[(445.,338.),(455.,361.,438.,435.,428.,480.),
      (434.,488.),(444.,454.,468.,386.,452.,354.),
      (451.,349.,448.,343.,445.,338.),()],.268)
 # A much shorter cast shadow hits her chin. Neither this nor the hand
 # may ink over the negative space between her jaw and the silk collar.
 with v.at():
  v.c.clipPath(shape(*b.path([(504.,575.),(564.,559.),(580.,572.,584.,583.,585.,588.7),
      (594.,596.2,590.,607.6,575.5,608.),(532.,609.,490.,606.,456.,623.),(456.,563.),()])),sk.ClipOp.kDifference,True)
  shade(v,b.path([(539.,600.),(577.,598.),(588.,588.),
      (600.,597.,595.,615.,580.,615.),(567.,616.,555.,613.,539.,609.),()]),.365)
 shade(v,[(350.,291.),(373.,314.,393.,291.,392.,272.),
    (396.,307.,421.,304.,430.,289.),(424.,308.,402.,310.,391.,299.),
    (383.,310.,360.,316.,350.,291.),()],.38,0xff788eb7)

def jewel(v,t):
 # Two soft values for each folded lobe. Match the 38 mm rosette in
 # the introduction, then let the reflected sea light leave the pin.
 q=e(t,52.03,52.519,53.117)+.34*e(t,53.714,54.267,54.747)
 with v.at(393.45,246.55):
  for i in range(5):
   r=(6.,66.7,144.3,209.,284.)[i]
   x,y=((4.,-38.5),(37.81,-9.8),(18.68,35.31),(-25.81,33.6),(-34.61,-10.7))[i]
   # The pin is pressed into the curls; only the outward edge is lit.
   with v.at(x,y,1.,r):
    h=.5+.5*cos(radians(r+29.6))
    v.curve([(-16.5,-10.2),(-10.2,-22.3,6.,-25.,15.7,-12.),(2.7,-20.7,-8.,-19.,-16.5,-10.2),()],0xffffd792,0.,(.451+.437*q)*(.221+.779*h))
    v.curve([(12.7,9.4),(8.7,18.,-1.,20.,-9.1,17.9),
     (-1.,23.4,13.,19.7,17.,10.2),(20.,6.,20.,3.,18.,.1),(17.4,3.,16.,6.,12.7,9.4),()],0xffca3125,0.,.565-.229*h)
  v.arc(.0,.0,12.5,11.,160.,0xffffba81,2.06,.881)
  pool(v,-6.,-6.,23.,23.,0xffffce76,.469*q)
  v.dot(-5.81+1.1*q,-5.03,3.1+1.5*q,WH,.677+.323*q)

def palm(v,t,j,bone,sea=.0):
 # After the first glint her opposite hand catches the same light.
 g=e(t,53.189,53.467,53.741) if j else e(t,53.844,54.168,54.514)
 s=.302+.078*g+.109*sea
 if j:
  shade(v,[(424.,433.),(418.,460.,409.,483.,393.,487.),
    (424.6,503.5),(427.,481.,432.,460.,441.,421.),
    (433.,461.,434.,470.,423.,495.),
    (409.,485.),(423.,459.,424.,433.),()],s)
  shade(v,[(353.,517.),(392.,529.,404.,534.,406.,548.),
      (407.,563.,405.,586.,400.,595.),(410.,587.,410.,569.,410.,550.),
      (410.,535.,396.,530.,353.,517.),()],s)
  shade(v,[(356.,604.),(371.,629.,393.,620.,395.,597.),(402.,599.,403.,595.,414.,589.),
      (422.,591.,430.,583.,433.,570.),(425.,591.,410.,602.,400.,605.),
      (386.,631.,365.,621.,356.,637.),(359.,618.,358.,610.,356.,604.),()],s)
  shade(v,bone.path([(437.,633.),(475.,605.,520.,602.,562.,602.),
      (578.,601.,583.,598.,584.,590.),(595.,604.,579.,607.,555.,606.),
      (497.,605.,471.,612.,437.,633.),()]),s+.068)
  v.curve(bone.path([(520.,593.),(516.,598.,515.,601.,516.,605.),
     (513.,599.,515.,596.,520.,593.),()]),0xffbb7356,0.,.58)
  shade(v,[(215.,841.),(231.,773.,265.,702.,323.,678.),(288.,701.,253.,742.,235.,800.),
     (226.,823.,223.,829.,215.,841.),()],s*.57)
  v.curve([(428.,358.),(429.,325.,440.,319.,444.,347.),(441.,336.,433.,332.,428.,358.),()],WH,0.,.793)
  v.curve([(421.,408.),(424.,411.,432.,412.,436.,408.),
      (435.,413.,425.,416.,421.,408.),()],0xffcf885c,0.,.548)
  x,y=433.,337.
  u,w=18.2,23.
 else:
  shade(v,[(563.,323.),(603.,332.,668.,319.,702.,319.),
    (695.,312.,692.,307.,688.,300.),(702.,315.,710.,328.,734.,328.),
    (745.,329.),(714.,321.,700.,333.,686.,329.),(638.,327.,585.,335.,563.,323.),()],s)
  shade(v,[(740.,322.),(761.,320.,779.,318.,778.,298.),(779.,298.,795.,295.,797.,272.),
     (808.,271.,814.,262.,812.,243.),(822.,253.,816.,272.,803.,277.),
     (803.,289.,795.,298.,788.,301.),(784.,325.,775.,330.,740.,322.),()],s)
  shade(v,[(857.,322.),(878.,316.,892.,323.,928.,368.),(902.,330.,874.,318.,858.,321.),()],s)
  shade(v,bone.path([(775.,480.),(788.,492.,793.,477.,791.,462.),
      (794.,402.,802.,376.,827.,354.),(807.,366.,791.,394.,787.,438.),
      (786.,461.,786.,479.,775.,480.),()]),s+.09)
  v.curve(bone.path([(783.,421.),(780.,424.,774.,424.,772.,421.),
    (774.,425.,783.,427.,783.,421.),()]),0xffca805e,0.,.615)
  v.curve([(613.,311.),(618.,314.,619.,319.,617.,324.),
     (621.,321.,620.,313.,613.,311.),()],0xffcf885c,0.,.57)
  v.curve([(556.1,318.1),(564.,307.,579.,306.,595.,308.),
      (581.,310.,563.,312.,556.1,318.1),()],WH,0.,.905)
  x,y=bone.p(782.,472.)
  u,w=16.2,21.
 pool(v,x,y,u,w,P,.221*g)
 if sea>.001:
  a,b=bone.p(563.,595.) if j else bone.p(780.,460.)
  pool(v,a,b,21.,22.,P,.185*sea)
  pool(v,432. if j else 561.,343. if j else 313.,23.,15.,P,.13*sea)

last=f.hands
def painted(c,t):
 if not 51.5<t<55.41:return last(c,t)
 v=Paper(c,t)
 a,b=f.pose(t)
 # Re-ink her chin under the pad before casting, then turn the thumb.
 v.curve([(548.,578.),(545.,562.),(568.,568.,596.,571.,605.,598.),
      (562.,600.),(548.,578.),()],f.CREAM)
 last(c,t)
 cast(v,a,b,t)
 jewel(v,t)
 palm(v,t,0,a)
 palm(v,t,1,b)

import acting_eyes as eyes
iris0=eyes.oval
active_time=None
paint0=eyes.aperture
def postcard(c,x,y,rx,ry,ang,col):
 iris0(c,x,y,rx,ry,ang,col)
 if active_time is None or col!=eyes.INK or not 30.<rx<36.:return
 t=active_time
 # A low glint that rolls around the iris when the two fingers open.
 # This is drawn below the three separate highlights and above the ink.
 v=Paper(c,t)
 gl=e(t,52.256,52.58,53.163)*.44+e(t,53.721,54.201,54.812)
 with v.at(x,y,1.,ang):
  v.oval(0.,0.,2.*rx-1.7,2.*ry-1.8,0xff214065,.273+.193*gl)
  v.curve([(-30.,0.),(-22.,14.,10.,21.,29.,-2.),(27.,15.,13.,33.,.0,33.),
      (-13.,33.,-27.,24.,-30.,.0),()],0xff4e80cf,0.,.244+.179*gl)
  v.curve([(-27.,7.),(-21.,16.,10.,19.,28.,2.),(8.,21.,-20.,21.,-27.,7.),()],
      0xffffc478,0.,.332+.453*gl)
  pool(v,-16.+3.6*gl,7.,10.,9.,0xffffa351,.281*gl)
def aperture(c,n,t,*args):
 global active_time
 if n!='frame':return paint0(c,n,t,*args)
 active_time=t
 try:return paint0(c,n,t,*args)
 finally:active_time=None
def install():
 f.hands=painted
 eyes.aperture=aperture
 eyes.oval=postcard
