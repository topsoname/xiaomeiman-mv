"""Focus on the flower. As the four marks find their stops, the outer
two rings of the lens have already begun turning in the same direction.
"""
from paper import *
import firstroll as lens, budprint30 as bud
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
   for i in range(3):
    a=t-.4-i*.38
    if 0<a<1.51:
     radius=98.+328.*arrive(a,0.,1.5)
     dim=keep*(1.-res(a,.0,1.51))
     if i==2:
      radius=98.+116.*arrive(a,.0,.67)
      dim*=1.-S(t,1.521,1.69)
     if i==1:dim*=1.-.88*e(t,1.029,1.179,1.39)
     leave=arrive(a,.0,.67 if i==2 else 1.5)
     radius+=(12.,44.,47.)[i]*(1.-leave)
     dim*=S(a,.0,.087 if i==2 else .102)
     with v.at():
      margin=81.6*S(radius,317.,357.)*(1.-S(radius,405.,425.))*S(t,.811,.956)
      if margin>.05:v.clipshape(sk.Path.Rect(sk.Rect.MakeLTRB(960.-margin,831.,960.+margin,1005.)),True)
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
 if 0.<s and t<1.14:
  for i in (-1,1):
   for j in (-1,1):
    cx=960.+i*(720.-548.*a-22.);cy=540.+j*(460.-288.*a-22.)
    v.box(cx-35.5,cy-35.5,71.,71.,C,9.,S(t,.581,.699)*(1.-S(t,1.043,1.14)))
 lens.corners(v,960.,540.,1440.-1096.*a,920.-576.*a,N,54.-11.*a,4.33,s)
 if label>0:
  v.latin('35 MM',960.,915.,29.46,N,'monob',.169,label)
 return (68.+60.*fly(t,.33,.57,1.))*k*r

def install():lens.sign=sign
