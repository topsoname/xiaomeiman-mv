"""An attentive beat. Her eye, the viewfinder and the flower at the cat's paw."""
from paper import *
from indicate import xy,keys,turn
from breezy import breath
from acting_curves import Curve as K
from graphics import corners,cloud
from daylight import scene,point,SCOPE
from glass_view import scale
import brises as bay
import petalcatch as cat
import sunhands
import daywind,dayeyes as eyes
from stagebody import matte

CUT=67.137
PRESS=70.364
# The pickup is distinct from the version under the titles. Take time
# to recognise the person on the other side before finding the glass.
CLOCK=K(66.751,12.239,67.116,12.41,67.712,12.704,67.987,12.975,
   68.444,13.518,68.899,13.915,69.339,14.61,69.89,15.284,70.231,15.814,
   PRESS,15.999,70.781,16.269)
POSITION=K(67.003,612.,67.58,607.,68.169,590.,68.872,562.,69.389,537.,69.766,517.,69.976,515.,70.419,514.)
ZOOM=K(67.041,.863,67.641,.877,68.366,.921,69.325,.958,70.326,1.028,70.636,1.034)
def frame(t):
 x,y,r=bay.sea(t)
 u=S(t,66.631,67.754)
 return lerp(x,1347.,u),lerp(y,534.,u),lerp(r,457.,u)

def basepose(q,t):
 x,y,r=frame(t)
 p=point(q.box(SCOPE))
 k=ZOOM(t)
 # Keep the frame centred on the face and the raised hands, then the glass.
 h=complex(609.+.529*(p.real-615.)*S(t,68.521,70.334),POSITION(t))
 return complex(x,y+41.)-k*h,k

def look(v,q,t):
 # Small convex reflection replaces the title's sea. Outer metal and the
 # rim are painted with the hand pose, separately from this glass.
 r=scale(q)
 w=point(q.box(SCOPE))
 a=S(t,68.991,69.646)
 if a<=0.:return
 with v.at(*xy(w),r*.01):
  v.disc(0.,0.,99.9)
  with bay.wash(v,a):
   v.dot(.0,.0,102.,0xff162443)
   z=S(t,69.213,70.297)
   k=.307+.744*z
   with v.at(32.-32.*z,45.-43.*z,k,-166.+21.*z,k*.82):
    v.path(cat.FLOWER,R)
    v.dot(0.,0.,15.,C)
   with v.at(-51.,-54.,1.,-37.):v.oval(0.,0.,36.,16.,C,.946)
   v.star(62.,47.,24.*breath(t,69.677,70.071,70.37),C,.89,27.)
def registry(t):
 q=scene(CLOCK(t))
 pos,k=basepose(q,t)
 x,y,r=bay.framing(t)
 p=x+1j*y+r*bay.girl.trace(bay.girl.Pose(t),bay.girl.PIN)
 w=pos+k*daywind.trace(q,daywind.PIN)
 return p,w,lerp(p,w,S(t,66.822,67.949))
def placement(q,t):
 pos,k=basepose(q,t)
 if t>=67.949:return pos,k
 _,w,z=registry(t)
 gain=1.+.067*(1.-S(t,67.029,67.831))
 return z+(pos-w)*gain,k*gain
def profile(v,t):
 if t<=66.741:
  bay.act(v,t);return
 p,_,z=registry(t)
 k=1.-.119*S(t,66.741,67.184)
 with v.at(*xy(z-k*p),k):bay.act(v,t)

# A quiet invitation, held for the first two syllables. Close the lips
# before the shutter finger reaches the cheek, even at the lowest yaw.
GREET=K(66.956,.08,67.321,.34,67.599,.652,67.829,.59,68.012,.25,68.114,.0)
@lru_cache(4)
def expression(t):
 def printface(v,im):
  v.c.drawImage(im,.0,.0)
  tt=CLOCK(t)
  eyes.under(v)
  for j in (0,1):eyes.eye(v,tt,j)
  v.oval(611.,423.,19.,40.,eyes.PEARL)
  v.curve([(608.7,412.9),(609.9,417.,614.1,419.3,612.1,424.3),
           (612.2,421.,606.4,418.,608.7,412.9)],eyes.NAVY)
  k=GREET(t)
  with v.at(614.8,463.4,1.,-10.55):
   v.oval(1.,19.,126.,89.,eyes.PEARL)
   w=25.+27.*k
   h=40.*k
   with v.at(.0,10.13-9.55*k,w/43.,.0,1.):
    top=10.25-22.67*k
    bottom=10.58+h
    lip=shape((-44.,-.34),(-27.,top,25.,top,43.68,-.44),
       (42.14,2.98+h*.27,24.41,bottom,1.,bottom),
       (-21.84,bottom,-39.76,3.96+h*.37,-44.,-.34),())
    v.path(lip,eyes.NAVY)
    if k>.011:
     with v.at():
      v.clipshape(shape((-38.45,.0),(-23.,top+2.52,22.,top+2.23,38.45,-.14),
          (35.45,3.19+h*.34,20.79,bottom-2.32,1.,bottom-2.32),
          (-18.6,bottom-2.32,-34.23,3.58+h*.41,-38.45,.0),()))
      v.all(eyes.RED,S(k,.041,.263))
      v.curve([(-40.,-.3),(-18.,top+11.64,17.,top+11.39,41.,-.58),
            (39.,-11.),(-39.,-11.),()],eyes.LIGHT,0,S(k,.298,.67))
 return matte(daywind.base(),printface)

def picture(v,t):
 q=scene(CLOCK(t))
 h,k=placement(q,t)
 with v.at(*xy(h),k):
  sunhands.act(v,q,expression(t) if t<68.535 else None)
  look(v,q,t)

def timer(v,t,x,y,r):
 b=S(t,69.142,69.57)
 if not b:return
 v.dot(x,y,r+15.,C,.238*b,1.95)
 u=res(t,PRESS-1.,PRESS)
 if not u:return
 v.arc(x,y,r+15.,-90.,360.*u,P,5.2,.95)
def second(v,t):
 v.sing('second',295.,288.,121.,C,'m750',1.27,0,2,how='rise',lead=.181,amplitude=.49)
 v.sing('second',451.,490.,144.,C,'m900',1.153,2,6,how='rise',lead=.181,amplitude=.57)
 v.sing('second',568.,737.,204.,P,'m900',1.04,6,how='bloom',r=-4.4,lead=(.209,.255),amplitude=.33)

def portrait(v,t):
 x,y,r=frame(t)
 v.dot(x,y,r,L)
 with v.at():
  v.disc(x,y,r)
  cloud(v,1056.+36.*(t-67.),749.,226.,C)
  cloud(v,1637.+43.*(t-67.),628.,226.,C)
  picture(v,t)
# The flower is present in both cels. Its centre, radius and orientation
# continue through the bright interval between two separate expressions.
SKY=((66.631,C),(66.812,0xFFDCE6ED),(66.976,0xFFA1C7F2),
     (67.149,0xFF6294E4),(67.313,0xFF4166B7),(67.512,0xFF233D6B),(67.649,N))
CHANNELS=tuple((j,K(*[q for t,col in SKY for q in (t,(col>>j)&255)])) for j in (0,8,16))
def breeze(v,t,z):
 if t<66.79 or t>67.423:return
 k=breath(t,66.793,67.114,67.415)
 glow(v,*xy(z),465.,.328*k,0xffFFF1D9)
 with v.at(*xy(z)):
  p=shape((-670.,81.),(-416.,83.,-379.,-154.,-136.,-64.),
         (-44.,-31.,31.,9.,104.,6.),(260.,.0,209.,-112.,138.,-59.),
         (58.,.0,320.,178.,582.,-115.))
  v.trace(p,S(t,66.755,67.423),C,5.24,.941*k,S(t,66.987,67.456))
 z+=complex(80.,-71.)+complex(73.,-77.)*(t-67.106)
 u=breath(t,66.95,67.121,67.311)
 v.star(*xy(z),26.*u,C,.995,26.*(t-67.118),.814)

def petals(v,t,z):
 a=S(t,66.773,66.91)*(1.-S(t,67.302,67.493))
 if a<=.0:return
 g=S(t,66.881,67.408)
 n=77.*(1.-.119*S(t,66.741,67.184))
 r=lerp(n,56.62-2.13*S(t,67.101,67.59),g)
 spin=lerp(12.88,5.38,g)-7.8*breath(t,66.942,67.14,67.336)
 with bay.wash(v,a):
  with v.at(*xy(z+.6+.91j),r,spin):
   # Give the five lobes one solid red centre. The cream dot then has
   # one clean edge even where the two petal bases almost meet.
   v.dot(.0,.0,.478,R)
   for _ in range(5):
    v.curve([(-.272,-.37),(-.331,-.496,-.361,-.581,-.345,-.689),
       (-.323,-.88,-.194,-.989,.0,-.989),
       (.193,-.989,.321,-.881,.345,-.689),
       (.36,-.585,.332,-.49,.272,-.37),(.0,-.285),()],R)
    v.c.rotate(72.)
   v.dot(.0,.0,.247,mix(0xffffebd6,0xfffff6e8,g))

def develop(v,fn,t,alpha,enter):
 # Lose the ink and the hem first. The opposite movement finds the
 # eyes before the hands. Never see two pairs of eyes through one another.
 u=1.-alpha
 if u<=.00001:return fn(v,t)
 if u>=.99999:return
 tone=mix(C,L,.295)
 g=1.-S(u,.213,.995)
 if g<=.0001:return
 a=.728*S(u,.064,.851)
 m=1.-a
 r,b,h=[((tone>>j)&255)*a/255. for j in (16,8,0)]
 mat=sk.ColorFilters.Matrix([m,0,0,0,r,0,m,0,0,b,0,0,m,0,h,0,0,0,g,0])
 v.c.saveLayer(None,sk.Paint(ColorFilter=mat))
 fn(v,t)
 d=(-.211+.977j) if enter else (-.736+.677j)
 w=1479.
 x,y,_=frame(t)
 z=x+1j*y+d*lerp(-416.-w,697.,(.254+.746*alpha)**.846)
 sh=sk.GradientShader.MakeLinear([xy(z),xy(z+d*w)],[WH,0x00ffffff],[0.,1.])
 p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 p.setShader(sh)
 v.c.drawPaint(p)
 v.end()

def change(v,t,x,y,r):
 v.all(0xff000000+sum(round(channel(t))<<j for j,channel in CHANNELS))
 v.dot(x,y,r,L)
 if t<67.127:bay.air(v,t,1.-S(t,66.751,67.127))
 with v.at():
  v.disc(x,y,r)
  f=S(t,66.866,67.098)
  if f>0.:
   with bay.wash(v,f):
    cloud(v,1056.+36.*(t-67.),749.,226.,C)
    cloud(v,1637.+43.*(t-67.),628.,226.,C)
 if t<66.981:
  with bay.wash(v,1.-S(t,66.681,66.981)):
   bay.letters(v,t)
   bay.current(v,t)
   bay.seeds(v,t)
 with v.at():
  v.disc(x,y,r+371.*(1.-S(t,66.631,67.143)))
  develop(v,profile,t,1.-S(t,66.699,67.15),False)
  develop(v,picture,t,S(t,67.054,67.503),True)
 if t>66.769 and t<67.501:
  z=registry(t)[2]
  with v.at():
   v.disc(x,y,r)
   breeze(v,t,z)
  petals(v,t,z)

def play(v):
 t=v.t
 x,y,r=frame(t)
 if t<67.65:
  change(v,t,x,y,r)
 else:
  v.all(N)
  portrait(v,t)
 if t>=CUT:
  second(v,t)
  timer(v,t,x,y,r)
 a=S(t,66.759,67.526)
 if a>0.:
  corners(v,x,y,2.*r+24.,2.*r+24.,C,79.,4.62,a,S(t,66.795,67.382))
def glow(v,x,y,r,alpha,col=C):
 if alpha<.001 or r<2.:return
 a=sk.Paint(AntiAlias=True)
 a.setShader(sk.GradientShader.MakeRadial((x,y),r,[op(col,alpha),op(col,alpha*.817),op(col,alpha*.317),op(col,.0)],[0.,.36,.695,1.]))
 v.c.drawCircle(x,y,r,a)

def passing(v):
 t=v.t
 if t<70.183:
  play(v);return
 if t>=70.767:
  cat.jump(v);return
 x,y,r=frame(t)
 q=scene(CLOCK(t));h,k=placement(q,t)
 z=h+k*point(q.box(SCOPE))
 dawn=S(t,70.319,70.748)
 shade=mix(N,U,dawn/.422) if dawn<.422 else (mix(U,L,(dawn-.422)/.326) if dawn<.748 else mix(L,C,(dawn-.748)/.252))
 v.all(shade)
 faded=S(t,70.377,70.592)
 two=S(t,70.512,70.732)
 if faded<1.:
  with bay.wash(v,1.-faded):
   portrait(v,t)
   timer(v,t,x,y,r)
   corners(v,x,y,2.*r+24.,2.*r+24.,C,79.,4.62)
 glow(v,*xy(z),40.+1257.*S(t,70.333,70.62),.986*breath(t,70.334,70.598,70.761))
 v.star(*xy(z),134.*breath(t,70.306,70.427,70.597),C,1.,18.*(t-70.),1.04)
 ink=1.-S(t,70.408,70.518)
 if ink>.0:
  with bay.wash(v,ink):second(v,t)
 if two>.0:
  with v.at():
   u=t-cat.LAUNCH
   with bay.wash(v,two):
    with v.at():
     v.disc(493.+17.*S(u,.08,1.95),548.-41.*S(u,-.19,1.131),425.+26.*S(u,.0,1.45))
     cat.backdrop(v)
    cat.reach(v)
   with bay.wash(v,S(t,70.513,70.641)):cat.floret(v)
