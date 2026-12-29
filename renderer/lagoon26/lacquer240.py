"""Daylight comes back into the rim of an anime eye.
Take pigment from the scene above it. Keep the dark water with the boat
in front of the light shapes and paint the existing catchlights last.
"""
from functools import wraps
import numpy as np
from math import pi
from paper import *
import brightsalt39 as upper
import viewline as lens
import eyelid as eye
import rested
import sienna39 as rig
# shadow on white / sky on rim / secondary pane / corneal edge
levels={'K':(.824,.893,.9,.882)}
look='K'
def phase(t):
 f=t*60.
 if not look or look=='0' or not 2990.64<f<3099.22:return 0.
 return (S(f,2990.64,3001.38)*(1.-S(f,3015.,3022.))+S(f,3044.,3055.73)*(1.-S(f,3088.4,3099.22)))
def painted(v,d,hi,lo,k,w):
 q,r,wnd,prism=w
 # A flat violet edge below the drawn lid. The depth follows the opening.
 if not q:return
 c=d.c
 weight=S(1.-c,.05,.51)
 if weight<=.0:return
 s=np.linspace(0.,1.,87)
 p,_,n=hi.points(s)
 e=(10.+32.*np.sin(pi*s)**.638)*(.597+.403*weight)
 e*=np.maximum(.0,np.minimum(1.,np.sin(pi*s)*1.729))**.682
 y=p-n*e[:,None]
 top=np.concatenate([y,[[483.,-353.],[-494.,-353.]]])
 with v.at():
  v.clipshape(shape(tuple(hi.k[0]),hi.letter(),lo.letter(False),()))
  with v.at():
   v.disc(d.x,d.y,212.,True)
   v.poly(top,0xff647fc3,0.,.36*k*q*weight)

def glaze(v,t,c,x,y):
 k=phase(t)*S(1.-c,.036,.461)
 if not k:return
 q,r,wnd,p=levels[look]
 # Vary the position slightly to account for the pupil turning past the
 # train carriage. The horizon underneath is drawn on its own curved path.
 u=t-lens.EYE
 low=S(u,.523,1.472)
 roll=-.257*(x+31.)
 near=-.181*(y+19.)
 if r:
  with v.at():
   v.disc(.0,.0,204.)
   v.disc(.0,-16.,126.,True)
   v.curve([(-241.,-231.),(248.,-231.),(231.,32.),
           (154.,-18.,-78.,-97.,-213.,-11.),()],0xff193974,0.,k*r*.763)
   v.curve([(-223.,86.),(-204.,-116.,-145.,-176.,-85.,-185.),
    (-182.,-69.,-168.,40.,-148.,89.),()],0xff6996ef,0.,k*r*.59)
   v.curve([(194.,-61.),(210.,-9.,210.,71.,159.,136.),
    (178.,64.,171.,34.,194.,-61.),()],0xff99c9f6,0.,k*r*.93)
 if wnd:
  bend=-1.91+3.93*low-.022*(x+31.)
  lift=-6.1*(1.-low)-3.*c
  with v.at():
   v.disc(.0,.0,202.4)
   with v.at(roll*.863,near+lift,1.,bend):
    v.curve([(60.,-202.),(109.,-188.),(75.,-155.,58.,-121.,52.,-92.),
     (34.,-98.,15.,-101.,5.,-101.),(16.,-140.,33.,-174.,60.,-202.),()],
     0xffc3e0ff,0.,k*wnd*.194)
    v.curve([(122.,-179.),(137.,-169.),(109.,-141.,93.,-114.,86.,-98.),
     (68.,-101.),(79.,-129.,93.,-153.,122.,-179.),()],0xffb7ddff,0.,k*wnd*.207)
 if p:
  # Cool rim and a reflected sliver of warm light between the dark pupils.
  with v.at():
   v.disc(0.,0.,202.5)
   v.curve([(-135.,-116.),(-165.,-85.,-170.,-48.,-167.,-12.),
    (-161.,-47.,-143.,-98.,-135.,-116.),()],0xffeff7ed,0.,.79*p*k)
   v.curve([(182.,-61.),(198.,-31.,193.,-4.,188.,31.),
    (191.,-5.,176.,-50.,182.,-61.),()],0xffecf8fc,0.,.873*p*k)
   v.curve([(-122.,-7.),(-120.,22.,-107.,57.,-65.,83.),
    (-95.,75.,-132.,36.,-122.,-7.),()],0xff6ea0f0,0.,k*p*.663)
   v.dot(-139.,35.,7.4,0xffffedcf,.66*k*p)
   v.dot(-121.,52.,4.11,0xfff2f6ee,.86*k*p)
def install():
 if getattr(upper.cast,'_fresco240',False):return
 old=upper.cast
 one=eye.shine;two=rested.Daylight.shines
 @wraps(old)
 def after(v,low,c):
  old(v,low,c)
  k=phase(v.t)
  if k:
   d,hi,lo=rig.pose(v.t)
   painted(v,d,hi,lo,k,levels[look])
 after._fresco240=True;upper.cast=after
 @wraps(one)
 def early(v,t,c,*a,**kw):
  if phase(v.t):
   d,hi,lo=rig.pose(v.t)
   glaze(v,v.t,c,d.x,d.y)
  return one(v,t,c,*a,**kw)
 @wraps(two)
 def wake(self,v):
  if phase(v.t):glaze(v,v.t,self.d.c,self.d.x,self.d.y)
  return two(self,v)
 eye.shine=early;rested.Daylight.shines=wake
