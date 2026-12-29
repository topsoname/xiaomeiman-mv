"""A silk-blue billow with a warm lining borrowed from the little sun.
Between the clock and spun sugar no other cloud gets this highlight.
"""
from paper import *
import weather as w, thunderhead as th
from nightquay import wall
from relay import tint,pool,ray
from wx_signal import MILK,WARM
from indicate import xy,turn
LAPIS=0xff284478
DUST=0xff4668ad
SEAGLASS=0xffb7d3fd
HONEY=0xffffa34a
def cast(v,t,o,edge):
 # The sun lies behind the cloud. A shallow, registering shade on the
 # visible disk sells depth better than a drop shadow around both objects.
 if t<30.056 or t>31.77:return
 x,y,r,theta=w.solar(t)
 f=S(t,30.056,30.311)*(1.-S(t,31.542,31.763))
 if f<.001:return
 with v.at():
  v.disc(x,y,r-.72)
  with v.at(*o):
   with v.at(.0,12.1):v.path(edge,0xffc73334,.0,.492*f)
   with v.at(.0,4.4):v.path(edge,0xff98252a,.0,.364*f)
def scallops(v,t,a):
 # The little hooks travel with the seams between the lobes. Let them
 # relax away as the cloud turns to a loop of sugar under the hand.
 if a<.002:return
 pts=th.body(t)
 for i,depth,hand in ((3,26.,1),(6,25.,1),(9,24.,-1),(12,17.,-1)):
  p=complex(*pts[i])
  h=p-complex(*pts[i-hand])
  h=h*depth/abs(h)
  normal=1j*h*hand
  b=p+h*.64+normal*.074
  c=p+h+normal*.403
  d=p+h*.65+normal*.292
  e=p+h*.19+normal*.228
  q=shape(xy(p-h*.188),xy(b)+xy(c-h*.189)+xy(c),
    xy(c-h*.184-normal*.097)+xy(d)+xy(e),
    xy(p-h*.25+normal*.138)+xy(p-h*.276)+xy(p-h*.188),())
  v.path(q,DUST,.0,.738*a)
def dye(v,edge,t,a=1.):
 # One unbroken ink silhouette against the sky. The narrow cool plane
 # along its shoulder becomes softer when the wind turns it into felt.
 if a<.002:return
 if t<32.56:
  hi=mix(DUST,SEAGLASS,.169)
  fall=S(t,31.068,31.717)
 else:
  hi=mix(mix(DUST,SEAGLASS,.169),DUST,S(t,32.56,33.037))
  fall=1.-S(t,32.56,33.037)
 with v.at():
  v.clipshape(edge)
  wall(v,-359.,-238.,359.,128.,
     [tint(hi,.983*a),tint(DUST,.584*a),tint(N,.0),tint(D,.62*a)],
     [0.,.339,.768,1.])
  with v.at(3.27,9.61,.989,0.,.982):
   v.path(edge,N,.0,a)
   v.clipshape(edge)
   wall(v,-386.,-232.,386.,153.,
     [tint(LAPIS,a),tint(N,.19*a),tint(D,.701*a)],
     [.0,.46,1.])
   scallops(v,t,a*(1.-S(t,35.49,35.848)))
  if 30.125<t<32.402:
   warm=S(t,30.125,30.392)*(1.-S(t,31.943,32.402))
   flash=event(t,31.579,.436)
   center=-114.*(1.-S(t,30.222,30.573))+19.*sin(t*5.)
   radius=193.-94.*fall+48.*flash
   # The reflected light narrows until it reaches the lightning bolt.
   pool(v,center,112.,radius*1.69,126.,HONEY,(.233+.167*flash)*warm)
   with v.at(.0,-4.73*(1.+.6*flash)):
    v.clipshape(edge,True)
    pool(v,center,110.,radius*1.92,83.,P,.908*warm)
def lightning(v,t):
 # Leave the broad outside silhouette yellow. The paler bevel follows
 # the SAME change in length as the bolt.
 if not 31.556<t<32.56:return
 k=S(t,31.579,31.743)*(1.-S(t,32.32,32.53))
 if k<.0001:return
 bounce=event(t,31.683,.251)
 sx=k*(.78+.095*bounce);sy=k*(.677+.227*bounce)
 a=-2.7+2.9*sin(5.*t)
 with v.at(1.,88.,sx,a,sy):
  pool(v,13.,102.,213.,198.,P,k*(.305+.291*bounce))
 th.spark(v,t)
 with v.at(1.,88.,sx,a,sy):
  v.poly([(23.,-24.),(-40.,94.),(18.,81.),(-20.,185.),
      (78.,85.),(29.,89.),(67.,-24.)],MILK,.0,.723+.264*bounce,True)
  if bounce>.033:ray(v,-39.,211.,11.4*bounce,bounce,-7.,1.24)
def blush(v,t):
 # An echo of the little sun's cheeks once the cloud has swallowed it.
 a=S(t,31.232,31.806)*(1.-S(t,32.239,32.708))
 if a<.002:return
 h=S(t,32.095,32.272)
 l=S(t,32.295,32.573)
 dx=-10.*event(t,31.237,.48)-21.*l
 dy=12.+20.*h+7.*event(t,31.611,.354)
 with v.at(dx,dy,1.,-1.6*sin(3.7*t)):
  for j in (-1,1):
   x=130.*j-10.*l;y=-46.+13.*h
   for i in (-1,0,1):
    v.bar(x+i*10.7,y,12.2+1.*(i==0),-61.,P,3.62,a*.826)
def maincloud(v,t):
 if t<29.45:return
 pose=w.path(t)
 edge=w.silhouette(t)
 cast(v,t,pose,edge)
 with v.at(*pose):
  lightning(v,t)
  q=S(t,35.72,36.041)
  th.gilt(v,t,edge)
  v.path(edge,N)
  dye(v,edge,t)
  if q:v.path(edge,N,5.5,.42*q)
  w.cloudface(v,t)
  blush(v,t)
def install():
 if getattr(w,'_warmfront',False):return
 w._warmfront=True
 w.maincloud=maincloud
