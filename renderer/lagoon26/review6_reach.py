"""Let the paw arrive from the cat's shoulder after the two circles meet.
The shared jaw line is restored before the contact drawing takes over.
"""
from paper import Paper,S,event,shape,sk
import motion as motor, motion_eyes as track, twinpin26 as light
import cv2

START,END=194.35,195.315
INK=0xff162746
FUR=0xfffdf1e1

def pose(t):
 p=1.-S(t,194.952,195.222)
 return -15.8*p-.85*event(t,195.019,.157),46.*p

def ink(v,t):
 x,y=pose(t)
 # The mouth and the nose belong to the original head cel. Only separate
 # the length of line that had already been inked into her supporting paw.
 chin=[(597.7,514.3),(600.3,515.7,599.8,518.8,603.0,521.4),
       (613.7,529.7,620.9,536.7,628.7,546.1),
       (631.8,549.9,634.5,553.7,637.9,557.25)]
 clear=shape((555.,516.),(597.,515.),(604.,519.),(623.,533.),(636.,555.),
             (638.,563.),(646.,591.),(615.,643.),(565.,643.),
             (513.,620.),(520.,610.),(536.,590.),(552.,556.),())
 v.c.drawPath(clear,sk.Paint(BlendMode=sk.BlendMode.kClear,AntiAlias=True))
 v.path(shape(*chin,(644.,554.),(626.,527.),(609.,515.),(602.,512.),()),0xfffdf1e0)
 v.curve(chin,INK,4.66)
 p=y/46.
 arm=[(518.7,625.1),
      (540.2-9.7*p,605.6+14.1*p,553.4+x*.93,581.1+39.1*p,558.+x,565.4+y),
      (564.3+x,542.9+y,578.8+x,519.2+y,596.3+x,522.6+y),
      (611.5+x,524.3+y,623.5+x,540.9+y,621.7+x,555.7+y),
      (620.7+x,575.6+y*.81,605.1+.8*x,589.4+35.*p,599.4+.63*x,609.3+22.*p),
      (594.8+.31*x,626.1+11.*p,590.1+.16*x,636.2+6.*p,584.7,650.)]
 sleeve=shape(*arm,(564.,650.),(529.,636.),())
 v.path(sleeve,FUR)
 if t>195.112:
  with v.at():
   v.clipshape(sleeve)
   with v.at(x,y):
    v.curve([(575.,531.),(583.,516.,592.,516.,607.,525.),
             (618.,535.,619.,549.,615.,556.),(605.,543.,598.,533.,590.,530.),
             (584.,528.,581.,528.,575.,531.),()],0xfff4c9a8,0.,.60*S(t,195.112,195.219))
 v.curve(arm,INK,5.53)
 with v.at(x,y):
  v.curve([(582.,538.9),(584.8,530.4,592.4,522.3,601.,522.4),
           (605.,522.5),(595.,525.5,586.7,531.2,582.,538.9),()],INK)
  v.curve([(596.7,549.5),(602.2,540.2,615.6,535.2,620.1,543.2),
           (620.3,548.2),(615.8,538.8,605.2,542.,596.7,549.5),()],INK)

def install():
 if getattr(motor,'_review6_reach',False):return
 original=motor.animate_face
 def gesture(name,t,data,outside,mirrored=False):
  original(name,t,data,outside,mirrored)
  clock=light.clock
  if name!='touch' or not START<clock<END or mirrored or outside(506,508,648,654):return
  blend=(1.-S(clock,START,194.439))+S(clock,195.201,END)
  region=data[505:656,504:649]
  if blend:rest=region.copy()
  canvas=track._surface(data)
  cv=canvas.getCanvas()
  # Until the masks meet, neither the base of the foreleg nor the
  # neighbouring scarf belongs to the right-hand portrait.
  if clock<194.939:cv.clipRect(sk.Rect.MakeLTRB(564.,507.,650.,566.))
  ink(Paper(cv,clock),clock)
  if blend:region[:]=cv2.addWeighted(region,1.-blend,rest,blend,0.)
 motor.animate_face=gesture
 motor._rig.cache_clear()
 motor._review6_reach=True
