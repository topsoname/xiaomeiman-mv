"""Connect the emerging forepaw to the shoulder in the same ink pass.
The shutter contact in the preceding print stays registered on the film.
"""
from paper import *
from dataclasses import replace
from copy import copy
import arc37 as rig,shutterpost as roll
from shutterpost import xy,peep
from arc37 import Lift
import silkwhisk37 as silk
base=roll.bridge
A=Lift()
variants={'0':None,'A':A.copy(bend=0.),'B':A.copy(bend=.41,roll=.49),
 'C':A.copy(bend=.79,sweep=.784,roll=.85,crest=12.),
 'D':A.copy(bend=1.,sweep=1.085,crest=8.7),
 'E':A.copy(bend=.73,sweep=1.12,crest=14.,elbow=-.41),
 'F':A.copy(bend=.84,sweep=.91,crest=5.,elbow=-.69,aim=.18),
 'G':A.copy(bend=.68,sweep=.939,crest=11.,elbow=-.549,aim=.57,back=.811)}
def extend(spec,**kw):return variants[spec].copy(**kw)
variants.update({
 'H':extend('G',sweep=.694,roll=.91,crest=4.2,back=-.723,settle=-.471),
 'I':extend('G',sweep=.711,roll=.621,crest=1.2,back=-.582,settle=-.763,aim=.449),
 'J':extend('G',sweep=.792,roll=.736,crest=-3.,back=-.845,settle=-.283,bend=.922),
 'K':extend('G',sweep=.684,roll=.95,crest=7.,back=-.925,settle=-.357,bend=.866),
 'L':extend('G',sweep=.599,roll=.351,crest=9.8,back=-.669,settle=-.125,bend=.921)})
variants.update({
 'M':extend('H',fan=13.,rise=-.3,tipfall=9.,ease=.97,spread=.6),
 'N':extend('I',fan=21.,rise=-.55,tipfall=14.,ease=.958,spread=1.18),
 'O':extend('J',fan=27.1,rise=.184,tipfall=18.,ease=1.,spread=1.36),
 'P':extend('K',fan=22.,rise=-1.91,tipfall=21.,ease=1.,spread=3.512),
 'Q':extend('L',fan=22.,rise=-.85,tipfall=12.,ease=1.,spread=-.5)})
variants.update({
 'R':extend('N',fan=20.14,follow=1.,tipfall=0.,rise=.05,spread=.32),
 'S':extend('N',fan=18.9,follow=1.,tipfall=5.1,rise=.118,spread=-3.69),
 'T':extend('N',fan=20.9,follow=1.,tipfall=8.2,rise=.245,spread=-1.63),
 'U':extend('P',fan=21.6,follow=1.,tipfall=1.84,rise=-.18,spread=-.13),
 'V':extend('P',fan=18.825,follow=1.,tipfall=11.84,rise=.53,spread=-3.138)})
variants.update({
 'W':extend('R',q=1.,fan=20.3,rise=.011,spread=.06),
 'X':extend('R',q=1.148,fan=19.7,rise=-.35,spread=.39,tighten=.117,crown=.91),
 'Y':extend('R',q=.733,fan=20.72,rise=-.13,spread=.0,tighten=.179,crown=1.61),
 'Z':extend('R',q=1.217,fan=19.26,rise=.342,spread=-.89,tighten=.095,crown=2.37)})
variants.update({
 'a':extend('X',q=1.159,rise=.0389,fan=22.9993,spread=.4275,tighten=.1408,crown=1.6235,tipfall=-1.999),
 'b':extend('X',q=1.2866,rise=-.0795,fan=22.9992,spread=.5917,tighten=.1411,crown=1.9371,tipfall=-1.9991),
 'c':extend('X',q=1.129,rise=-.076,fan=22.53,spread=.2775,tighten=.117,crown=1.488,tipfall=-1.294),
 'd':extend('X',q=1.13,rise=-.021,fan=22.52,spread=.312,tighten=.117,crown=1.64,tipfall=-1.752,
              sweep=.726,back=-.628,settle=-.734,elbow=-.47,bend=.805,roll=.737,crest=4.13)})
chosen=variants['c']
def stage(t):
 f=t*60.
 return max(S(f,177.02,182.5)*(1.-S(f,197.85,201.93)),
            S(f,232.01,236.33)*(1.-S(f,243.,244.85)))
def predict(m,t,d):
 project=rig.projection(t)
 src=rig.blocked(t)
 pos=rig.lift37(t,d)
 pad=m.pad+project(*pos[:3])-project(*src[:3])
 links=[project(*q)for q in rig.rig(t,d)]
 return pad,links
actual=predict
def solve(m,t,d):
 q=copy(m)
 q.pad,arm=actual(m,t,d)
 f=t*60.
 shift=q.pad-m.pad
 bias=stage(t)*d.bend
 a,j,k=m.arm
 a1,j1,k1=arm
 z=j+.54*shift
 q.arm=(a+.31*bias*(a1-a),z+.54*bias*(j1-z),k+shift)
 return q,arm,bias
def bridge(v,m,t):
 d=chosen
 f=t*60.
 if d is None or stage(t)==0.:return base(v,m,t)
 q,arm,bias=solve(m,t,d)
 shoulder,b,wrist=q.arm
 x,y=xy(q.pad)
 _,_,_,r,_,h,p,_=rig.lift37(t,d)
 force=p/10.
 foot=y+h-p-.24+1.15*force
 sx,sy=xy(shoulder);bx,by=xy(b)
 hi=lerp(lerp(y,by,.49)-36.,y-20.,.32)
 off=lerp(sx,x+55.,sat((sx-x-50.)/66.))
 root=q.crown.real-115.
 py=max(by+43.,y+29.,q.crown.imag+112.)
 enter=sat((root-x-41.)/30.)
 root=lerp(sx+11.,root+4.,enter)
 elbow=lerp(sy+71.,py,enter)
 span=max(root-x-r,3.)
 joint=arm[1]
 # The first half of the arm comes over the back ledge in foreshortening.
 # Work the lower contour around the outside of the elbow before the pads
 # clear the cheek. Keep enough room for the whiskers to cross the ink.
 cover=S(q.crown.real-x,115.,160.)*(1.-S(q.crown.real-x,211.,246.))
 rim=lerp(root,min(max(joint.real+14.,x+60.),q.crown.real-117.),bias*cover)
 depth=lerp(elbow,max(q.crown.imag+132.,joint.imag+29.),bias*cover)
 dip=bias*cover*(depth-y)
 path=silk.ink(((sx+30.,sy-47.),(bx+22.,by-37.,off+24.,hi-2.+dip*.041,x+r-10.,y-23.5),
      (x+r-30.,y-h-5.,x-r+6.,y-h-8.,x-r+1.,y-6.),
      (x-r-4.,y+18.,x-r*.72,foot-1.,x-r*.41,foot),
      (x-r*.18,foot+1.92,x+r*.21,foot+1.76,x+r*.39,foot),
      (x+r*.67,foot-.83,x+r*.8,foot-6.,x+r*.89,y+16.),
      (x+r*.95,y+12.,x+r*.99,y+11.+dip*.061,x+r*1.12,y+14.5+dip*.103),
      (x+r+span*.48,y+13.+.22*(py-y)+dip*d.aim*.31,rim-5.,depth-21.,rim,depth),
      (rim+3.,depth+15.,sx+70.,sy+43.,sx+30.,sy-47.),()),d.ease*stage(t))
 return path,(x,r,foot,force)
def select(x):
 global chosen
 chosen=variants[x]
def install():
 roll.bridge=bridge
 peep.dawn=silk.reaction
