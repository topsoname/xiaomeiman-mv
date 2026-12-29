"""At the word 'one' there is a single point. Centre of the
setting sun and tip of the clock hand share one address."""
from sandthought import *
import seaphoto as photo
from graphics import corners
START=84.503
END=85.657
SNAP=85.194
HAND=complex(-184.,-228.)*431./500.
def position(t):
 x=S(t,84.638,85.472)
 return lerp(1420.+526j,960.+540j,x)
def tip(t):
 r=324.+(abs(HAND)-324.)*S(t,84.344,84.975)
 return r*turn(clock_phase(t))
def surround(t,choice=0):
 if not choice:return 407.+767.*S(t,84.949,85.542)
 if choice==1:return keys(t,((84.857,411.,.0),(85.049,639.,1512.),(85.361,986.,1113.),(85.60,1152.,.0)))
 return 418.+766.*S(t,84.938,85.482)
def dial_layer(v,t,r):
 # Both the print and the watch are centred on the same local origin.
 m=S(t,84.787,85.231)
 k=1.-S(t,84.79,85.172)
 v.dot(.0,.0,r+19.*m,C)
 v.dot(.0,.0,431.,N,k)
 v.dot(.0,.0,409.,C)
 for i in range(60):
  a=-90.+6.*i
  j=i%5==0
  f=S(t,85.129+.053*sin(radians(a)),84.764+.053*sin(radians(a)))
  if f<.001:continue
  v.line(*pt(.0,.0,385.-(41. if j else 16.)*f,a),*pt(.0,.0,385.,a),
        N,(7.16 if j else 3.73)*f,f)
 v.dot(.0,.0,398.,N,k,2.49)
 seconds(v,t)

def aperture(t,version=.0):
 if version==1:return 751.*S(t,85.004,85.609)
 return keys(t,((84.985,.0,.0),(85.122,128.,1153.),(85.44,633.,1276.),(85.635,735.,.0)))
def proof(v,t,phase,radius,method):
 sun=complex(-184.,-228.-22.*S(phase,-.1,1.899))*radius/500.
 with v.at():
  v.disc(.0,.0,lerp(352.,radius,S(t,85.011,85.17)))
  if method<2:
   v.disc(*xy(sun),aperture(t,method))
   with v.at(-radius,-radius,radius/500.):photo.scene(v,phase)
  elif method==2:
   # Colour and then the local ink. Test a single developed exposure.
   with v.at(-radius,-radius,radius/500.):
    with fade(v,S(t,85.13,85.561)):photo.scene(v,phase)
  else:
   # Bring each depth of the print up from the warm paper. Preserve
   # the kitten as a silhouette in its own mask, keeping the water and
   # the sun from showing through the nose while the ink develops.
   q=S(t,85.106,85.429)
   b=S(t,85.041,85.332)
   u=S(t,85.144,85.431)
   with v.at(-radius,-radius,radius/500.):
    if t>85.062:
     v.all(mix(C,L,b))
     v.dot(316.,272.-22.*S(phase,-.1,1.899),143.,R)
     photo.cloud(v,785.-27.*phase,119.,341.,C)
     with fade(v,u):photo.breakers(v,phase)
    if method==3:
     with fade(v,q):photo.kitten(v,phase)
    elif t>84.926:
     s=sk.Paint()
     h=1.-q
     coeff=[q,.0,.0,.0,1.*h,.0,q,.0,.0,.953*h,.0,.0,q,.0,.886*h,.0,.0,.0,1.,.0]
     s.setColorFilter(sk.ColorFilters.Matrix(coeff))
     with fade(v,S(t,84.927,84.981)):
      v.c.saveLayer(None,s)
      photo.kitten(v,phase)
      v.end()
    a=breath(phase,.052,.35,.53)
    v.star(486.,187.,16.*a,C,1.,.0,1.19)

def opening(v,choice=0,method=4):
 t=v.t
 phase=photo.exposure(t-SNAP)
 z=position(t)
 radius=431.+26.*S(phase,.083,1.822)
 v.all(C)
 x=-145.*S(t,84.707,85.193)
 if t<85.158:lyrics(v,t,x,1.-S(t,84.769,85.071),1.-S(t,84.959,85.117))
 with v.at(*xy(z)):
  if t>=84.818:v.dot(.0,.0,surround(t,choice),R)
  dial_layer(v,t,radius)
  v.dot(*xy(tip(t)),143.*radius/500.*S(t,84.859,85.062),R)
  if t>(84.925 if method==4 else 85.062):proof(v,t,phase,radius,method)
 for x,i in ((296.,9),(1624.,10)):
  v.sing('answer',x,542.,286.,C,'m900',1.,i,i+1,how='hit',amplitude=.521)
 corners(v,960.,540.,1750.,923.,C,66.,5.,S(t,85.308,85.618))
