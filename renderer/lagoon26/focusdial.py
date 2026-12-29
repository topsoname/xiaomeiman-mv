"""Focus on the flower. As the four marks find their stops, the outer
two rings of the lens have already begun turning in the same direction.
"""
from paper import *
import firstroll as lens,sunprint,shutter
from relay import ray,pool
from softstop26 import e
def sign(v,t):
 k=fly(t,-.07,.71,1.23)
 r=.91+.09*pulse(t)
 v.dot(960.,540.,22.+5.*cos(v.b*tau),R)
 if t<.72:
  v.dot(960.,540.,49.+154.*arrive(t,-.02,.74),R,.91*(1-sc(t/.7)),3.)
  for j in range(4):v.star(*pt(960.,540.,149.+95.*ease(t/.72),45.+90.*j+32.*t),17.*(1.-sc(t/.72)),N)
 label=S(t,.881,1.182)*(1.-S(t,1.59,1.875))
 keep=1.-S(t,1.487,1.856)
 if keep>0.:
  with v.at():
   if label>.0:
    p=sk.Path()
    p.addRoundRect(sk.Rect.MakeLTRB(960.-77.*label,892.,960.+77.*label,942.),8.,8.)
    v.clipshape(p,True)
   for i in range(3):
    a=t-.4-i*.38
    if 0<a<1.51:
     radius=98.+328.*arrive(a,0.,1.5)
     dim=keep*(1.-res(a,.0,1.51))
     if i==2:
      radius=98.+116.*arrive(a,.0,.67)
      dim*=1.-S(t,1.521,1.69)
     if i==1:dim*=1.-.88*e(t,1.029,1.179,1.39)
     v.dot(960.,540.,radius,N,dim*.62,2.38 if i!=2 else 5.6)
     for j in range(4):
      x,y=pt(960.,540.,radius,90.*j-90.+55.*a)
      blink=sin(pi*a/1.51)
      v.star(x,y,18.*blink*keep,R,min(1.,dim*1.8))
      if i==0 and j==0:
       ray(v,x,y,9.*blink,e(t,.581,1.26,1.48)*.87,2.)
 # Collapse the registration rectangle ahead of the first dial index.
 a=arrive(t,.286,.809)
 s=arrive(t,.333,.246)*(1.-S(t,1.027,1.212))
 lens.corners(v,960.,540.,1440.-1096.*a,920.-576.*a,N,54.-11.*a,4.33,s)
 if label>0:
  v.latin('35 MM',960.,915.,25.8,N,'monob',.18,label)
 return (68.+60.*fly(t,.33,.57,1.))*k*r
def cel(v,t,u,z,r):
 sunprint.reflect(v,t,u,z,r)
 if .107<t<2.051:
  # A little reflected daylight points towards the opening of each petal,
  # leaving the outline as simple as the original five-lobed art.
  w=(r*(1.-.57*S(t,1.742,2.052)))/z
  spread=.47+.53*S(t,.01,.69)
  ang=42.*t+48.*S(t,.76,1.35)
  k=S(t,.14,.692)*(1.-S(t,1.679,1.991))
  with v.at(.0,.0,w,ang):
   for j in range(5):
    with v.at(0.,0.,1.,72.*j,spread):
     q=.46+.41*cos(radians(ang+j*72.+42.))
     v.curve([(-.292,-.565),(-.305,-.842,-.143,-.99,-.011,-.946),(-.19,-.91,-.252,-.791,-.292,-.565),()],0xffffd5a1,0.,k*q)
     v.curve([(.105,-.231),(.14,-.441,.183,-.46,.271,-.544),(.20,-.389,.198,-.302,.105,-.231),()],0xffcc301e,0.,k*.32)
   v.dot(.0,.0,.189,0xffffdda3,k*.48,.042)
   pool(v,-.104,-.126,.261,.27,0xffffcf77,.66*k)
   v.dot(.0,.0,.119,WH,k*.49)
  hit=e(t,.627,1.017,1.233)
  if hit>.0:
   s=3.+.122*w
   ray(v,.0,.0,s,hit*.77,-7.,1.03)
def angle(t):
 if .02<t<1.052:return 3,.262
 if 1.052<=t<2.15:return 5,.276
 return sunprint.angle(t)
def install():
 sunprint.install()
 lens.sign=sign
 lens.optic=cel
 shutter.samples=angle
