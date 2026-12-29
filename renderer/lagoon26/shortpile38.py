"""Contact ink. The reflected blue edge drops at the deck and survives
only around the dark, lifted end of the kitten's tail, against the apron."""
from paper import *
import cv2,wakeglint as edge,floatlight,aftersun38 as wood
import numpy as np
from functools import wraps
from wakeglint import soft,skin,disc,printtone,shift
from purring import spine,wrap
gain=.855
def mid(x):
 f=np.clip(x,.0,1.)
 return f*f*(3.-2.*f)
def veil(a):
 p,n,w=spine(wrap(a,'day'))
 # The lost portion of the stroke follows the tilt of the tail itself.
 mask=np.zeros((340,380),np.uint8)
 edge=np.zeros_like(mask)
 def stamp(dst,i,j):
  cv2.polylines(dst,[np.rint((p[i:j]-[610,840])*16.).astype(np.int32)],False,255,76,cv2.LINE_AA,4)
  return soft(dst,7.2).astype('f')*(1./255.)
 m=stamp(mask,0,81)
 tip=stamp(edge,61,81)
 x,y=np.meshgrid(np.arange(610,990,dtype='f'),np.arange(840,1180,dtype='f'))
 # The lighter reflected edge at the apron is much narrower than on the horizon.
 beam=mid((y-932.)/53.)*(1.-mid((y-1059.)/22.))
 m*=mid((y-886.)/38.)
 return m*(1.-.446*tip*beam)
def install():
 base=edge.details
 if getattr(base,'_skyglass',False):return
 @wraps(base)
 def apply(v,surface,pix,night,mode):
  if night or mode!=6 or not 55.284<v.t<59.315 or gain<.0001:return base(v,surface,pix,night,mode)
  image=surface.makeImageSnapshot()
  a=pix[:,:,3].copy()
  m=veil(v.t-55.034)*min(1.,gain)
  def reduce(q,amount=1.):
   z=q[-360:-20,610:990]
   z[:]=np.rint(z*(1.-m*amount)).clip(.0,255.)
   return q
  printtone(v.c,reduce(soft(cv2.dilate(a,disc(2)),.59)),L,.2)
  strip=soft(cv2.dilate(a[758:],disc(4)),.77)
  # Keep a narrow guard line when the dark tip is over the dark blue.
  p=sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(0.,12.),(0.,332.)],
     colors=[0x00bad8f4,0x94bad8f4,0xdbdef0ff],positions=[0.,.54,1.]))
  v.c.drawImage(skin(reduce(strip)),0.,758.,sampler('best'),p)
  key=soft(cv2.dilate(shift(a,-1.9,-5.),disc(1)),.68)
  printtone(v.c,reduce(key,.875),C,.9)
  v.c.drawImage(image,0,0,sampler('best'))
  floatlight.rim(v,pix,False)
 apply._skyglass=True
 edge.details=apply
