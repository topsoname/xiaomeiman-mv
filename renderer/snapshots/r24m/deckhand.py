"""A kitten watching the heat shimmer off an embroidered flower."""
from paper import *
from curiosity import Acting,close
from peepstage import sailor
def pair(z):return z.real,z.imag
def unit(a):return complex(cos(radians(a)),sin(radians(a)))
def turn(z):return degrees(atan2(z.imag,z.real))
def expression(t):
 # The leading whisker sees the cloth. Wait for it to lift before looking up.
 peek=S(t,-.25,-.151)
 flinch=event(t,-.181,.22)
 left=S(t,.165,.255)
 low=S(t,.477,.621)
 last=S(t,1.006,1.118)
 blink=close(t,-.139,.069,.052,.108)+.27*event(t,.234,.248)
 smile=S(t,1.169,1.433)
 ear=-1.28*flinch+.96*event(t,.048,.236)-.47*event(t,.238,.191)+.74*event(t,1.09,.28)
 return Acting(8-27*left+8*low-13*last,-5-7*peek+17*low-6*last,blink,smile,ear,0.,0.,9.*sin(t*5))
def position(h):
 u=h.u
 a=expression(u)
 lift=event(u,.76,.764)
 happy=S(u,1.14,1.577)
 duck=event(u,-.19,.55)
 recoil=event(u,.369,.351)
 x=160.+9.*(1.-S(u,-.287,.026))+14.*duck+1.*lift+3.*sin(u*4.11)
 y=-139.+14.*duck-7.*event(u,-.038,.391)-7.*recoil-10.*lift+4.*sin(u*4.5-.65)-6.*happy
 p=h.at(x,y,-29.)
 scale=.703*h.z
 tilt=h.boat[3]*.59+4.*event(u,-.116,.529)-7*event(u,.426,.706)+6.*lift-4.3*happy+2.7*sin(4.2*u)
 return p,scale,tilt,a
def seat(v,h):
 p,r,a,act=position(h)
 rail,end=railing(h)
 # Chest and right arm share their outer line from the shoulder to
 # the toes. The gunwale hides the low edge of the chest.
 z,ang,press,lift=mitten(h,1)
 w=h.z*.859
 dst=z+w*unit(ang)*complex(17.*(1.+.04*press),-33.*(1.-.085*press))
 to=(dst-p)/unit(a)/r
 x,y=pair(to)
 with v.at(*pair(p),r,a):
  sailor(h.u,act).ribbons(v)
  body=[(-78.,8.),(-115.,68.,-119.,118.,-123.,209.),(x,209.),(x,y),
       (x-1.,y-28.,x-10.,33.,58.,-4.)]
  v.path(shape(*body,()),0xfffff3e2)
  v.path(shape(*body[:2]),N,6.52)
  v.path(shape(*body[3:]),N,6.52)
def under(v,h):
 # The linen and the kitten's face have the same paper tone. Project only
 # the near corner onto the head. The little shadow lifts with the hem.
 if h.u<-.279 or h.u>.145:
  chin(v,h);return
 import canvasail as cloth
 a=cloth.Sheet(h.u,h.boat)
 p=position(h)[0]
 z=h.z
 q=cloth.polyline(a,4,cloth.keys(4),8)
 v.c.saveLayer(rect4(p.real-265.*z,p.imag-210.*z,534.*z,522.*z),None)
 chin(v,h)
 pen=sk.Paint(Color=int(op(U,.32)),AntiAlias=True)
 pen.setBlendMode(sk.BlendMode.kSrcATop)
 with v.at(-4.*z,18.*z):
  v.c.drawPath(polygon(q),pen)
 v.c.restore()
def chin(v,h):
 p,r,a,act=position(h)
 with v.at(*pair(p),r,a):sailor(h.u,act).face(v,False)
def railing(h):
 src=h.at(*h.F)
 dst=h.at(*h.right)
 return src,dst
def mitten(h,i):
 p,r,a,act=position(h)
 src,dst=railing(h)
 # These two contacts are on the same long fold (behind the viewer's edge).
 axis=(dst-src)/abs(dst-src)
 # Both paws stay put in the gunwale's frame. A little of the actual
 # perspective foreshortening remains as the boat turns toward us.
 f=.4055+.159*i
 at=lerp(src,dst,f)
 press=event(h.u,.052+.106*i,.341)+.58*event(h.u,1.098+.147*i,.37)
 lifted=event(h.u,.78,.67) if i==0 else 0.
 return at+axis*h.z*(1.44*press+6.7j-11j*lifted-3.2*lifted),turn(axis)+(-3 if i==0 else 5)-8.5*lifted,press,lifted
def paws(v,h):
 for i in (-1,1):
  z,ang,press,lift=mitten(h,int(i>0))
  scale=h.z*.859
  with v.at(*pair(z),scale*(1.+.04*press),ang,scale*(1.-.085*press)):
   with v.at(0,0,float(i),0.,1.):
    # Short, curled toes take the weight. Their silhouette is open at
    # the top where the forearm merges into the chest behind the fold.
    sink=-1.85*press+1.61*lift
    v.oval(1.7,20.7-1.7*press,55.,28.,0xffba6439,.12*(1.-lift*.85))
    y=30.4+sink
    row=[(-20.2,-19.8+4.7*lift),(-19.,-17.,-25.,-14.,-25.3,-2.),
     (-26.1,9.,-23.1,y-1.4,-10.,y-1.37),
     (-6.,y+1.1,3.,y+1.6,9.5,y-1.32),
     (20.,y-1.15,26.9,18.9,26.,7.6),(26.,-12.4,17.,-21.,17.,(-33. if i==1 else -27.+7.*lift))]
    v.path(shape(*row,()),0xfffff3e2)
    v.path(shape(*row),N,5.36)
    for j in (-1,1):
     x=9.76*j
     v.curve([(x,y-1.21),(x-2.8,y-6.,x-3.1,y-11.,x-1.3,y-15.),
      (x+.51,y-13.,x+1.23,y-5.,x+2.3,y-1.62)],N)
