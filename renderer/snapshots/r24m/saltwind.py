"""A square exposure from the day chorus. The same leaf has a vein
before it acquires a letter. A short curve of breeze points to the rail."""
from breezy import Gate,CLICK,T0,breath
from shibainu import *
from graphics import cloud

# Motion across the child's viewfinder, not across the typesetting.
SX=K(-.29,1112.,.144,908.,.579,749.,.952,677.,1.243,696.,
     1.711,755.,1.985,740.,2.181,701.,2.233,699.,2.54,789.,2.718,952.)
SY=K(-.27,-66.,.21,46.,.635,91.,.865,125.,1.283,221.,
     1.717,245.,1.944,288.,2.18,311.,2.237,302.,2.464,186.,2.782,-28.)
SPIN=K(-.2,-238.,.52,-143.,.912,-97.,1.38,-38.,1.699,-17.,
        2.159,-53.,2.262,-49.,2.392,-36.,2.597,14.,2.84,75.)
BANK=K(.21,12.,.812,-52.,1.326,43.,1.715,29.,2.06,-29.,2.325,14.,2.583,48.)
def leaf(v,x,y,r,a,fold=1.,col=N,light=P):
 # The two planes fold along the curved midrib.
 if r<.05:return
 with v.at(x,y,r*.01,a,r*.01*fold):
  v.curve([(-49.,.0),(-31.,-34.,3.,-32.,50.,-2.),
          (25.,27.,-12.,36.,-49.,.0),()],col)
  v.curve([(-72.,13.),(-56.,3.,-40.,-1.,-31.,-3.),
         (-36.,-3.,-53.,-5.,-74.,7.),(-73.,12.),()],col)
  if light:
   v.curve([(-49.,-1.),(-27.,-9.,3.,-12.,32.,-3.),
           (-2.,-8.,-27.,-6.,-46.,3.),()],light)
   v.curve([(-22.,-5.),(-17.,-4.,-13.,6.,-11.,14.),
            (-12.,4.,-12.,-1.,-16.,-6.)],light)
   v.curve([(-5.,-8.),(-2.,-13.,3.,-16.,9.,-17.),
            (5.,-16.,2.,-12.,1.,-8.)],light)
def spot(u):
 return complex(SX(u),SY(u)),97.2+19.8*S(u,.164,1.43)+34.*S(u,2.26,2.654),SPIN(u),cos(radians(BANK(u)))
def signal(v,g,u):
 # Three strokes open above the far whisker patch. No audio meter
 # competes for attention with the muzzle.
 a=breath(u,2.268,2.403,2.628)
 if a<.01:return
 q=g.pup
 z=q.sil(621.,396.)
 d=.73*g.g.roll-15.
 with v.at(*xy(z),1.,d):
  for t,(r,n)in zip((-18.,.0,19.),((56.,38.),(64.,47.),(60.,31.))):
   w=turn(t)
   u=(r+(1.-a)*n*.29)*w
   h=u+w*n*a
   v.line(*xy(u),*xy(h),N,9.*a)
def railings(v):
 # Small receding boards leave the centre clear for the dog.
 for side in (-1,1):
  with v.at(-157. if side<0 else 923.,628. if side<0 else 624.,float(-side),.0,1.):
   for i in range(3):
    x=1.+i*72.
    k=.979-i*.044
    with v.at(x,34.+20.*i,k):
     v.curve([(.0,301.),(.0,19.),(29.,-7.),(58.,19.),(58.,301.),()],N)
     v.dot(28.,46.,4.6,0xff5876aa)
def wavelets(v,u,y,tide=U,light=C):
 v.box(-147.,y,1106.,466.,tide)
 for j,(x,h,r)in enumerate(((-11,29,35),(-72,50,56),(88,113,68),(79,103,42),
                    (739,23,75),(782,48,64),(668,84,45),(708,97,54),
                    (129,28,56),(71,73,21),(-22,80,15),(810,30,30),(650,166,38))):
  a=cos(u*3.167+j*2.543)
  v.bar(x-9.*u,y+h,r*(.73+.26*a),.0,light,3.67,.85)
def hill(v,x,y,s,c):
 with v.at(x,y,s,.0,abs(s)):
  v.curve([(-40.,60.),(-40.,-86.),(21.,-76.,57.,-119.,179.,-61.),
           (238.,-36.,263.,-67.,370.,5.),(404.,31.),()],c)
def scene(v,u,loose=False):
 g=Gate(u)
 v.all(P)
 cloud(v,-62.+u*31.,158.,325.)
 cloud(v,925.-11.*u,522.,341.)
 hill(v,-81.,617.,1.117,L)
 hill(v,883.,616.,-.747,L)
 wavelets(v,u,594.)
 railings(v)
 g.paint(v)
 if not loose:
  q,z,a,f=spot(u)
  leaf(v,*xy(q),z,a,f,N,C)
 signal(v,g,u)
def inside(v,age=CLICK,loose=False):
 # Coordinates in the 720-unit aperture common to film, paper and
 # the two travelling gates. The shutter never re-evaluates a pose.
 with v.at():
  v.clip(-360.,-360.,720.,720.)
  v.c.scale(720./926.,720./926.)
  v.c.translate(-383.,-481.)
  scene(v,age,loose)

@lru_cache(maxsize=1)
def negative():
 rec=sk.PictureRecorder()
 c=rec.beginRecording(sk.Rect.MakeLTRB(-570.,-570.,570.,570.))
 inside(Paper(c,T0+CLICK,1.),CLICK)
 return rec.finishRecordingAsPicture()

def impression(v):
 v.c.drawPicture(negative())

def exposure(u):
 # Come to rest over six frames. A repeated photograph, however small,
 # always uses the final camera pose including the vein on the leaf.
 t=u-CLICK
 w=.048
 if t<=-w:return u
 if t>=w:return CLICK
 return CLICK-(w-t)**2/(4.*w)
