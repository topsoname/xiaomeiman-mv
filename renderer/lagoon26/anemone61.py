"""A sun-print of the hair ornament, on paper first and then on enamel.
The matched side of the wipe should not inherit the pincushion shadow.
"""
from paper import *
from millefleur61 import film,path,keep,covpath,day,halo,motion
from functools import wraps
from softstop26 import e
from rp_tint import gradient
from floret30 import lenses
from touchspring30 import matrix
import numpy as np
from porcelain61 import push
pick=22
PAD=0xffffd793
CEL=0xffffa854
LIP=0xffcf3625
RED=0xffff503d
ORDER=(4,0,3,1,2)
# Signed distance travelled by the sun along the page normal.
def light(x,y,n,j):
 d=.948*x+.31*y
 if j==1:return .0,.0,.0,.0
 # Fire, area lit, advancing edge and impulse of the pearl.
 a,b,w,f,s,p=[
 (5689.24,7.32,32.,.54,.46,.6),
 (5690.74,8.72,25.,.77,.7,.26),
 (5691.16,9.69,18.,1.,.99,.23),
 (5690.76,11.74,13.,.976,.93,.44),
 (5689.43,9.12,19.,.806,.7,.79),
 (5691.7,7.37,11.,.98,.98,.58)
 ][j-2]
 delay=d/w
 h=S(n,5674.,5687.6)
 hit=n-delay-a
 return f*h*(1.-S(hit,-.5*b,.56*b)),s*h*e(hit,-b*.86,-.5,.43*b),hit,p
def screen(v,x,y,A,col,alpha):
 if alpha<.001:return
 with v.at():
  v.c.concat(matrix(A,np.array([x,y])))
  v.disc(0.,0.,1.)
  v.curve([(-.94,.469),(-.77,-.81,-.32,-.9,.429,-.966),
           (.064,-1.38,-1.37,-1.09,-1.12,.507),()],col,a=alpha)
def negative(v,t):
 n=t*60.;c,a=film(t)
 x,y=c[5]
 m=S(n,5671.,5687.47)
 if pick>=8:return push(v,n,c,a,pick)
 v.path(path(c,a),C)
 if pick==1:
  v.path(covpath(c[5],a[5]),R)
  return
 # Intaglio: contact furrows on the old print, held to the outer lobe.
 glow=e(n,5674.,5688.,5696.)
 for i in ORDER:
  z=c[i]-c[5];r,q=z
  fire,shine,h,pearl=light(r,q,n,pick)
  p=covpath(c[i],a[i])
  y0=mix(C,PAD,sat((m-fire*.13)*.24+.338*shine))
  y1=mix(y0,CEL,shine*.702)
  with v.at():
   v.clipshape(p)
   gradient(v,tuple(c[i]-[22,20]),tuple(c[i]+[16,22]),
         [op(C,1.),op(y0,1.),op(y1,1.)],[.0,.55,1.])
   v.path(covpath(c[i]-[1.4,2.8],a[i]),C,a=.10*m)
  screen(v,*c[i],a[i],0xffffffff,m*.816)
 k=covpath(c[5],a[5])
 v.path(covpath(c[5]+a[5]@[.11,.195],a[5]*1.09),0xffda752a,a=.55*m)
 v.path(k,mix(R,CEL,glow*pearl))
 with v.at():
  v.c.concat(matrix(a[5],c[5]));v.disc(0,0,1.)
  v.curve([(-.864,.315),(-.231,1.079,.681,.732,.991,-.316),
       (1.108,.749,.071,1.83,-.864,.315),()],LIP,a=.621*m)
  v.dot(-.229,-.364,.291,C,a=.926*m)
def glaze(prior):
 @wraps(prior)
 def draw(v,M,L,c,A,style,strength,order):
  under=prior(v,M,L,c,A,style,strength,order)
  n=v.t*60.
  if pick<=1 or not 5685.5<n<5700.:return under
  if pick>=8:
   push(v,n,c,A,pick,75.2,True)
   return under
  for i in ORDER:
   r,q=(c[i]-c[5])*75.
   fire,shine,h,pearl=light(r,q,n,pick)
   if max(fire,shine)<.001:continue
   with v.at():
    v.c.concat(matrix(A[i],c[i]))
    v.disc(0.,0.,1.)
    gradient(v,(-.91,-.473),(.948,.33),[op(PAD,.72*fire),op(C,.887*fire),op(C,.96*fire)],
         [.0,.46,1.])
    v.curve([(-.97,.55),(-.46,1.06,.777,.731,.94,-.41),(1.19,.25),(1.16,1.26),(-1.11,1.28),()],
         CEL,a=.56*shine)
   screen(v,*c[i],A[i],0xffffffff,shine*.87)
  hit=e(n,5685.36,5689.64,5697.68)
  with v.at():
   v.c.concat(matrix(A[5],c[5]))
   v.disc(0.,0.,1.)
   gradient(v,(-.89,-.57),(.89,.66),
        [op(CEL,.407*hit),op(CEL,.594*hit),op(RED,.761*hit)],[.0,.61,1.])
   v.dot(-.229,-.364,.319,WH,.954*hit)
  return under
 return draw
def install():
 before=day.germ;old=day.pin_path
 if getattr(before,'_anemone61',False):return
 def face(t):
  if pick and 5670.49<t*60.<5697.:return path(*film(t))
  return old(t)
 def lightprint(v,t):
  if pick and 5670.49<t*60.<5697.:return negative(v,t)
  return before(v,t)
 lightprint._anemone61=True
 day.germ=lightprint
 day.pin_path=face
 halo.glaze=glaze(halo.glaze)
