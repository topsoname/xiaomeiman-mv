"""One shared breath under the moon, before the kitten follows the light.

Keep the paws, girl's pose, star track and camera on their original marks.
Use the existing perspective model for the cat's head and the original head
anchor for the neck. Times below are local to moonwatch.ZERO.
"""
from dataclasses import replace
from functools import wraps
from math import pi,cos,sin,radians
import numpy as np

def install():
 import listen_turn as cue
 from skycat import View,spot,K,PIXEL,S,INK
 previous=cue.watch
 if getattr(previous,'_noon17_share',False):return

 # The dark nose is very foreshortened in the 3/4 view. Carry the colour a
 # little farther across the visible side of the actual curved muzzle. It
 # will naturally roll out of sight as the kitten turns away.
 azimuth=np.linspace(-pi,pi,49)[None,:]
 radial=np.linspace(0.,1.,9)[:,None]
 x=radial*np.cos(azimuth)
 y=radial*np.sin(azimuth)
 back=spot(6.76*x,6.82+3.62*y,1.35)
 button=spot(-3.2+9.46*x*(1.-.23*y),8.85+4.37*y-.12*x,1.1+.25*(1.-radial**2))

 arc=np.linspace(-pi*.5,pi*.5,49)
 q=np.sin(arc)
 half=8.33*np.cos(arc)
 az=np.linspace(-pi,pi,53)[None,:]
 ring=np.linspace(0.,1.,3)[:,None]
 glint_x=ring*np.cos(az)
 glint_y=ring*np.sin(az)

 class Kitten(View):
  far=0.
  def face(self,w):
   super().face(w)
   # Return the pigment to its foreshortened footprint as the cheek
   # turns away. The reverse silhouette then follows the old mesh exactly.
   amount=1.-S(self.yaw,87.,118.)
   if amount>0.:
    point=button if amount==1. else back+amount*(button-back)
    w.fabric(self.place(point),INK,20,8.4)

  def ear(self,w,side):
   # Keep the listening ear a little higher as the nearer one folds.
   if side==1 and self.far>0.:
    return View.ear(replace(self,flick=self.flick-self.far),w,side)
   return super().ear(w,side)

  def iris(self,w,x,y):
   # Meet the original smile and the original open eye, clipping the
   # round iris between the lids instead of compressing it to a slash.
   a=self.eyelid
   if a<.005 or a>.998:return super().iris(w,x,y)
   k=1.-S(self.yaw,84.,108.)
   if k<=.01:return
   p=self.place(spot(x,y,.35))
   p[2]+=PIXEL*13
   angle=radians(32.+21.*S(self.yaw,60.,101.)+self.roll)
   c,r=cos(angle),sin(angle)
   def project(dx,dy,z):
    return p+PIXEL*np.stack(np.broadcast_arrays(k*(dx*c-dy*r),k*(dy*c+dx*r),z),-1)
   line=-2.7+4.6*q*q
   pen=(1.74-1.53*q*q)*(1.-a)**1.3
   upper=np.maximum(-half,line-pen-a*(7.21+.7*q*q))
   lower=np.minimum(half,-2.7+4.6*q*q*(1.-S(a,.05,.57))+pen+(a**1.4)*11.17)
   upper=np.minimum(upper,lower)
   w.fabric(project(q*10.36,np.stack([upper,lower]),0.),INK,20,8.4)
   if a>.28:
    width=2.89*S(a,.28,.88)
    w.fabric(project(-2.1+width*glint_x,-2.1*a+width*glint_y,2.),0xfffff6e8,20,8.4)

 # Relax on the shoulder, share her short pause, then open just after
 # she does. Release every adjustment to the existing moonward turn.
 rest=K(.12,0.,.35,.7,.455,1.,.595,.6,.768,0.)
 rise=K(.253,0.,.432,.65,.533,1.,.661,.46,.8,0.)
 far=K(.28,0.,.423,.38,.544,1.,.682,.98,.767,.51,.868,0.)
 lid=K(.245,1.,.35,0.,.537,.0,.657,1.)

 @wraps(previous)
 def share(u):
  view,origin=previous(u)
  if not 0.<u<1.115:return view,origin
  hold=.92*rest(u)
  eye=min(view.eyelid,lid(u))
  cat=Kitten(view.yaw-1.8*hold,view.pitch-1.7204*rise(u),view.roll+2.3*hold,
             eye,view.focus,view.flick,view.breath)
  cat.far=.62652*far(u)
  x,y=origin
  return cat,(x-2.22*hold,y+1.48*hold)
 share._noon17_share=True
 cue.watch=share
