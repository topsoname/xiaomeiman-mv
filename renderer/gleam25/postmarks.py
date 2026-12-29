"""One vessel and four film negatives. Light reaches the original before the
shutter freezes it. All later prints sample the same exposed plate."""
from paper import *
from relay import tint,pool,wavelet,ray
from nightquay import wall
import throughtrain as bay,lightskipper as vessel
from lampboat import Board
import baynegative as plate,prints as roll,seaphoto as reply,saltwind as dog
import weather as gulf,afterglow,daytide,shorefocus as dock,catchlight, voyage_photos
from detent import MARK
BRIGHT=int(os.environ.get('MONSOON','2'))
GAIN=(.0,.65,1.,1.38)[BRIGHT]
def ferry(v,x,y,z,*colors,**kw):
 with v.at(x,y,z):vessel.draw(v,1.293,True)

def littleboat(v,u):
 # In this drawing the waves are the matte for the boat. Let the original
 # surf cut through the keel; projecting a second waterline would float it.
 with v.at(.0,1.,1.016):
  Board(190.891+.431*u,18.1-14.4*S(u,.3,2.94),7.12).draw(v)

def outofsleep(v,q):
 # The same local tangent plane on each side of the corneal refraction.
 with v.at(*q.ferry,1.081):
  vessel.draw(v,.136+.787*q.u,True)

def photo_sky(v,u):
 age=reply.T0+u
 with v.at():
  v.clip(-100.,-100.,1220.,581.)
  bay.sky(Paper(v.c,age,v.k),316.,272.-22.*S(u,-.1,1.899),143.,481.,.855*GAIN*S(age,85.073,85.326),False)

def yellow(v,u,strength=1.):
 # Cloud colour at the edge of the dog portrait. Keep the yellow card stock.
 k=GAIN*strength
 if k<.001:return
 with v.at():
  wall(v,-155.,-80.,995.,596.,[tint(0xfffca54b,.65*k),tint(P,.28*k),tint(0xffffdf96,.611*k),tint(0xffffefd1,.953*k)],[0.,.46,.791,1.])
  pool(v,707.-29.*u,411.,377.,438.,C,.229*k)
  pool(v,655.,576.,439.,98.,WH,.315*k)
  for y,x,w in ((508.,698.,103.),(528.,758.,143.),(560.,17.,126.)):
   v.bar(x+17.*cos(y*.56+u),y,w,.0,C,4.,.64*k)
def pier_sky(v,u,slip=0.):
 z=out((u-.166)/.662)
 r=lerp((447.-8.*S(u,.82,2.69))*z,662.,slip)
 x=lerp(1381.-203.*(1.-z),1384.,slip)
 y=lerp(366.+194.*(1.-z),393.,slip)
 k=GAIN*S(u,.107,.664)*(1.-S(slip,.08,.991))
 if k<=.001:return
 with v.at():
  v.disc(x,y,r-.3,True)
  horizon=755.+484.*(1.-S(u,-.05,.504))+(175.+755.*.458)*slip
  wall(v,-115.,-24.,2092.,horizon+24.,[tint(0xff76baff,.756*k),tint(0xffbadffe,.26*k),tint(0xfffff0da,.724*k),tint(0xffffc48f,.817*k)],[0.,.427,.808,1.])
  pool(v,x-91.,y+.13*r,1.647*r,1.535*r,0xffffe7a3,.68*k)
  v.dot(x,y,r+7.,C,.594*k)
  v.dot(x,y,r+12.,C,.258*k)
  if slip<.517:
   for j,(x0,y0,w)in enumerate(((754.,527.,178.),(887.,596.,211.),(779.,623.,77.),(152.,652.,292.))):
    y0+=484.*(1.-S(u,-.05,.504))
    v.bar(x0+20.*u-706.*slip,y0+381.*slip,w,.0,C,3.9,k*.765*(1.-S(slip,.1,.51)))
def deckwater(v,u):
 k=GAIN
 # The specular path falls partly behind the body of the camera.
 with v.at():
  v.clip(-4.,755.,1933.,125.)
  wall(v,-7.,755.,1936.,902.,[tint(0xff96dcff,.588*k),tint(0xff5289df,.32*k),tint(0xff224486,.849*k)],[0.,.46,1.])
  pool(v,1132.,770.,678.,147.,P,.34*k)
  for j in range(24):
   p=u*3.114+.719*j
   f=(.371+j)/24.
   x=809.+341.*sin(.62+j*4.072)+19.*cos(p)
   y=758.+f**1.371*124.+1.1*sin(p)
   wavelet(v,x,y,29.+17.*cos(p*1.23),3.188+2.63*f,P if j%3 else C,k*(.503+.321*sin(p)))
  for j in (0,1):
   x=786.-12.*sin(u*3.57+j*1.19)
   wavelet(v,x,760.+j*6.,214.-j*87.,3.7,C,.889*k)
def install():
 if getattr(plate,'_gleam',False):return
 plate._gleam=True
 gulf.ferry=littleboat
 daytide.ferry=afterglow.ferry=outofsleep
 plate.boat=ferry
 # Captured in ink at 87.299 s. Preserve the exact wink and the ruff.
 cloud=reply.cloud;breakers=reply.breakers
 def warm(v,x,y,w,*a,**kw):
  if abs(w-341.)<.01:photo_sky(v,(785.-x)/27.)
  cloud(v,x,y,w,*a,**kw)
 def surf(v,u):
  breakers(v,u)
  with v.at():
   v.clip(-95.,481.,1205.,356.)
   bay.water(v,316.,481.,.771*GAIN,u,False)
 reply.cloud=warm;reply.breakers=surf
 # The first curl of the wind is already registered in the dog photograph.
 dogcloud=dog.cloud;waves=dog.wavelets
 def air(v,x,y,w,*a,**kw):
  if abs(w-325.)<.01:yellow(v,(x+62.)/31.)
  dogcloud(v,x,y,w,*a,**kw)
 def sea(v,u,h,*args,**kw):
  waves(v,u,h,*args,**kw)
  with v.at():
   v.clip(-147.,h,1106.,337.)
   bay.water(v,676.,h,.79*GAIN,u,True)
 dog.cloud=air;dog.wavelets=sea
 # The first half of the dog shot is seen through the pier's circular gate.
 # The top layer begins before the new frame takes over at 60.411.
 import firstshore
 trace=firstshore.cloud
 def early(v,x,y,w,*args,**kw):
  if y==158.:yellow(v,v.t-dog.T0,S(v.t,59.527,59.946))
  trace(v,x,y,w,*args,**kw)
 firstshore.cloud=early
 salt=plate.cloud;flow=plate.current
 def backdrop(v,x,y,w,*a,**kw):
  if abs(w-462.)<.01:bay.sky(v,484.,208.,133.6,408.,.712*GAIN,True)
  if abs(w-228.)<.01:bay.sky(v,383.,268.,238.,342.,.934*GAIN,True)
  salt(v,x,y,w,*a,**kw)
 def tide(v,h):
  flow(v,h)
  bay.water(v,484.,h,.774*GAIN,1.037,True)
 plate.cloud=backdrop;plate.current=tide
 # The sun passes behind the kitten with the realigned camera.
 prior=dock.cloud;nextcloud=catchlight.cloud;shore=dock.coast
 def horizon(v,x,y,w,*args,**kw):
  if abs(w-396.)<.01:pier_sky(v,v.t-MARK+2.687)
  prior(v,x,y,w,*args,**kw)
 def near(v,x,y,w,*args,**kw):
  if w>=396.:pier_sky(v,v.t-MARK+2.687,catchlight.cycle(v.t-MARK))
  nextcloud(v,x,y,w,*args,**kw)
 def coast(v,*args,**kw):
  deckwater(v,v.t-MARK+2.687)
  shore(v,*args,**kw)
 def at_pier(v,x,y,z,*args):
  with v.at(x,y,z):vessel.draw(v,.129+.418*(v.t-MARK+2.687),True)
 dock.coast=coast;dock.boat=at_pier;dock.cloud=horizon
 catchlight.cloud=near
 for fn in ('printglass','masterpixels','print_tile'):
  m=getattr(roll,fn,None)
  if hasattr(m,'cache_clear'):m.cache_clear()
 import album
 for fn in (reply.negative,dog.negative,voyage_photos.memory,album.negative):fn.cache_clear()
