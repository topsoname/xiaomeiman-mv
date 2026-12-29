"""A thread of light from the cloud becomes a spun-sugar highlight.
The ledge, the two pads and the fluff use the same animated outline.
"""
from paper import *
from relay import tint,pool,ray
from nightquay import wall
from wx_storm import dye
import cottoncloud as cotton
import spunsugar as sp
import gesture
NIMBUS=0xfff0f7ff
SKY=0xff87b8ec
NAPLES=0xffffdda5
SHELL=0xffffe8d2
FLEECE=0xfffff9e9
LOOP=0xfff6bf90
def window(v,t,x,y,r):
 # This circle will settle behind the girl. The lower sky carries the
 # same reflected light as the storm until her silhouette has resolved.
 v.dot(x,y,r,L)
 a=S(t,35.611,36.069)*(1.-S(t,37.524,37.745))
 if a<.003:return
 with v.at():
  if r<1710.:v.disc(x,y,r)
  wall(v,-4.,-10.,1925.,1093.,
    [tint(SKY,.497*a),tint(L,.0),tint(NIMBUS,.764*a)],[.0,.364,1.])
  glow=event(t,36.869,.718)
  pool(v,1368.-227.*S(t,37.351,37.738),505.,548.,521.,FLEECE,(.333+.42*glow)*a)
def backdrop(v,t):
 if not 36.161<=t<sp.FLOWER:return previous_backdrop(v,t)
 v.all(C)
 window(v,t,386.,531.,444.+1610.*(1.-S(t-35.92,1.397,1.825)))
 sp.stars(v,t)
def tuft(v,a,s=0.):
 if a<.001:return
 s=max(.0,s)
 # Warm, paper-white ridges. Only two broad pencil curls on the inside;
 # the silhouette and the cel shadow do most of the work.
 with v.at(6.24*s,2.):
  wall(v,-376.,-223.,376.,191.,
    [tint(WH,.973*a),tint(FLEECE,.832*a),tint(SHELL,.921*a),tint(0xffffce9a,.893*a)],
    [0.,.467,.761,1.])
  v.curve([(-236.,5.),(-184.,42.,-154.,63.,-118.,48.),
       (-109.,92.,-65.,112.,-24.,93.),(11.,131.,54.,105.,69.,71.),
       (109.,78.,147.,41.,130.,-9.),(166.,-31.,166.,-52.,178.,-91.),
       (348.,-91.),(348.,305.),(-357.,305.),()],
       LOOP,0.,.36*a)
  v.curve([(-214.,19.),(-180.,47.,-127.,28.,-121.,-32.),
       (-86.,-26.,-64.,-64.,-65.,-88.),(-37.,-111.,-26.,-86.,-6.,-110.),
       (41.,-123.,82.,-81.,84.,-34.),(127.,-62.,120.,-157.,93.,-211.),
       (-249.,-216.),()],WH,.0,.826*a)
  v.curve([(-113.,3.),(-100.,54.,-35.,71.,-12.,44.),
    (-24.,55.,-39.,61.,-52.,57.),(-24.,65.,32.,33.,50.,2.),
    (33.,47.,-85.,108.,-113.,3.),()],LOOP,0.,.427*a)
  v.curve([(-82.,-35.),(-66.,-65.,-22.,-89.,-1.,-76.),
     (-29.,-75.,-63.,-50.,-82.,-35.),()],NAPLES,.0,.643*a)
  v.curve([(56.,-65.),(89.,-63.,109.,-28.,87.,3.),
     (96.,-20.,79.,-52.,56.,-65.),()],LOOP,.0,.663*a)
  v.curve([(26.,89.),(72.,90.,85.,55.,81.,49.),
     (93.,77.,52.,98.,26.,89.),()],WH,.0,.896*a)
  pool(v,-63.,-63.,117.,95.,C,.371*a)
  g=event(v.t,37.562,.666)+.774*event(v.t,38.274,.863)
  if g>.002:
   ray(v,92.-5.*s,-63.,10.49*g,a*g,-9.4,1.31)
   v.dot(108.,-73.,2.57,P,.83*a*g)
def trim(v,field,a):
 if a<.002:return
 with v.at():
  v.clipshape(field)
  with v.at(-8.81,-11.7):
   v.clipshape(field,True)
   v.all(LOOP,.361*a)
  with v.at(9.4,11.5):
   v.clipshape(field,True)
   v.all(WH,.841*a)
def band(y):
 return shape((-438.,y),(21.,y-185.,60.,y+189.,438.,y),(447.,441.),(-447.,441.),())
def body(v,t,m=0.):
 if not 35.918<=v.t<37.716:return previous_body(v,t,m)
 q=S(t,.73,1.27)
 now=cotton.outline(t)
 if m>0.:now=lerp(now,cotton.relay(),m)
 edge=polygon(now);edge.close()
 v.path(edge,N)
 dye(v,edge,v.t)
 # The golden thread previously borrowed by the little bolt now runs
 # along the advancing seam. It vanishes completely under the white cap.
 if t>.658:
  h=211.-541.*S(t,.65,1.20)
  a=S(t,.791,1.176)
  with v.at():
   v.clipshape(edge)
   with v.at(.0,.0,1.,-19.*q):
    v.path(band(h-21.),U)
    with v.at():
     v.clipshape(band(h-20.))
     wall(v,-480.,h-84.,480.,h+142.,
       [tint(J,.15),tint(0xff97c7ff,.547),tint(L,.0)],[.0,.448,1.])
    v.path(band(h+27.),P)
    cover=band(h+38.)
    v.path(cover,mix(C,cotton.FROST,m))
    v.clipshape(cover)
    with v.at(.0,.0,cotton.RATIO,19.*q*m):
     tuft(v,a)
    with v.at(.0,.0,1.,19.*q):trim(v,edge,a)
 v.path(edge,N,5.5+1.26*m,.42+.58*q)
 with v.at(.0,.0,1.,-19.*q):
  for j in (0,2):
   x=-82+78*j;y=49-31*j
   v.star(x,y,21.*fly(t,1.04+.07*j,.31)*(1.-m),U,1.,32.*t)
 if m>.01:
  with v.at(0.,0.,cotton.RATIO):
   v.c.translate(*(-cotton.CENTER))
   cotton.folds(v,m)
def lamp(v):
 if not 37.712<=v.t<39.016:return previous_lamp(v)
 angle=cotton.ANGLE(v.t);s=cotton.SQUISH(v.t)
 a=1.-S(v.t,38.787,39.016)
 with v.at(1013.5,644.5,1.,angle):
  v.line(-12.16,60.,30.71,-151.5,N,22.7)
  v.line(-12.16,60.,30.71,-151.5,cotton.FROST,14.25)
  v.c.translate(-1013.5,-644.5)
  with v.at(1064.,420.,1.-.014*s,0.,1.+.024*s):
   v.c.translate(-1064.,-420.)
   field=cotton.puff(s)
   v.path(field,cotton.FROST)
   with v.at():
    v.clipshape(field)
    with v.at(*cotton.CENTER):tuft(v,a,s)
   trim(v,field,a)
   v.path(field,N,5.13)
   cotton.folds(v,s=s)
def install():
 if getattr(cotton,'_honey',False):return
 global previous_body,previous_lamp,previous_backdrop
 previous_body=cotton.body
 previous_lamp=cotton.lamp
 previous_backdrop=sp.backdrop
 cotton.body=body
 cotton.lamp=lamp
 sp.backdrop=backdrop
 cotton._honey=True
