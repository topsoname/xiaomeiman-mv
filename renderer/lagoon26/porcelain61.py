"""A white enamel negative turns into the same vermilion flower.

Sample the film-coordinates of a travelling strip of light once, on the
exposed disk and again on the little curved petals in the hair cel.
"""
from paper import *
from rp_tint import gradient
from touchspring30 import matrix,covpath
import numpy as np
from softstop26 import e
from millefleur61 import path
order=(4,0,3,1,2)
PEACH=0xffffb26a
BRIM=0xffc52726
forms=[
# temporal centre, speed, half width of opening, rest colour, centre start, centre end, shoulder
(5690.78,17.5,3.82,.42,5686.13,5692.51,.56),
(5691.37,19.9,4.66,.31,5686.45,5690.91,.32),
(5692.24,15.67,3.44,.59,5686.37,5691.9,.79),
(5691.69,23.19,3.42,.22,5687.03,5692.11,.44),
(5691.32,14.77,2.88,.13,5687.7,5690.96,.31),
(5690.76,22.67,4.65,.18,5685.69,5691.79,.28),
(5691.14,15.25,2.36,.34,5686.16,5691.4,.49),
(5691.68,13.98,2.50,.45,5686.44,5690.93,.81),
(5691.13,13.48,2.81,.23,5685.88,5690.98,.71),
(5690.75,16.57,2.36,.39,5686.11,5690.8,.54),
(5691.42,16.27,2.95,.15,5686.33,5691.45,.42),
(5691.02,14.76,3.06,.17,5687.03,5691.32,.52),
(5691.64,15.78,4.05,.18,5684.87,5691.69,.56),
(5691.88,16.81,3.88,.17,5685.19,5691.91,.49),
(5691.62,15.46,4.31,.24,5685.04,5691.28,.51),
(5691.34,16.27,4.39,.14,5685.37,5691.81,.56),
(5691.74,17.19,4.75,.22,5684.66,5691.35,.69)]
def push(v,n,c,axes,mode,scale=1.,pos=False):
 zero,speed,w,weight,start,end,rim=forms[mode-8]
 h=S(n,5673.33,5686.81)
 exit=1.-S(n,5694.3,5699.48)
 if exit<=.0001:return
 # The projected sheen on the left petal is the first to recede.
 # As the paper clears, leave only light on the lacquer and pearl.
 norm=np.array([.948,.318])
 pupil=S(n,start,end)
 if pos:
  v.c.saveLayerAlpha(None,round(255*exit))
 v.path(covpath(c[5],axes[5]*1.479),mix(C,R,S(n,zero-w,zero+w)))
 for i in order:
  who=(c[i]-c[5])*scale
  age=n-zero-float(norm@who)/speed
  bill=axes[i]@norm
  dist=np.linalg.norm(bill)
  reach=dist*scale/speed
  flat=(.084,.184,.284,.483,.66,.82,.413,.514,.626,.778,.348)[mode-14]if mode>=14 else 1.
  reach*=flat
  ray=bill/dist
  with v.at():
   v.c.concat(matrix(axes[i],c[i]));v.disc(0.,0.,1.)
   colors=[]
   for sample in [-1.,-.67,-.33,.0,.33,.67,1.]:
    z=age-sample*reach
    red=S(z,-w,w)
    honey=e(z,-w*1.5,-.86,w)
    pale=mix(C,PEACH,h*(weight*honey+.115*rim))
    if mode>=14:
     amount=e(z,-w*.89,-.14,w*.67)
     pale=mix(pale,0xffff9d62,amount*.36)
     ink=mix(pale,R,red)
     colors.append(ink)
    else:colors.append(mix(pale,R,red))
   gradient(v,-ray,ray,colors)
   # One single short edge colour, lifted by the ceramic surface.
   with v.at():
    v.c.rotate((-46.,-43.,-24.,-63.,-35.)[i]+179.)
    gain=(.58,.72,.09,.16,.61)[i]
    light=h*gain*(1.-.33*S(age,-1.,w))
    v.curve([(.539,-.732),(.964,-.467,1.103,.124,.68,.667),(.84,.14,.822,-.329,.539,-.732),()],
        mix(WH,PEACH,S(age,-w,w)),a=light)
   a=.152*h*rim
   v.curve([(-.914,.485),(-.22,1.051,.741,.714,.98,-.311),
       (1.30,.671),(.91,1.31),(-1.18,1.31),()],mix(0xffed8e43,BRIM,S(age,-w,w)),a=a)
 if h>.00001:
  v.path(covpath(c[5]+axes[5]@[.121,.20],axes[5]*1.10),0xffb23a22,a=(.239+.18*rim)*h)
 v.path(covpath(c[5],axes[5]),mix(R,C,pupil))
 with v.at():
  v.c.concat(matrix(axes[5],c[5]))
  v.disc(0.,0.,1.)
  v.curve([(-.864,.315),(-.231,1.079,.681,.732,.991,-.316),
     (1.108,.749,.071,1.83,-.864,.315),()],mix(BRIM,0xffffc479,pupil),a=.663*h)
  v.dot(-.229,-.364,.287+.04*pupil,WH,a=.91*h)
  if mode>=14:
   # Hold an amber crescent a little longer than the contact plane.
   pulse=e(n,5683.51,5688.69,5694.41)
   v.curve([(-.811,.529),(-.31,.968,.718,.598,.988,-.316),
           (1.048,.732,.176,1.621,-.811,.529),()],0xffffb138,a=.36*pulse)
 if pos:v.end()
