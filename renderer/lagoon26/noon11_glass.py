"""Follow a single glint from the dial through the red lamp to the sun."""
from paper import S, R, C, P, pt, lerp, mix, pulse
from relay import pool
import sunwatch, lantern, weather

ARRIVAL=(23.331,24.116)
DEPARTURE=(26.191,26.952)

def incoming(t):
 return ARRIVAL[0]<t<ARRIVAL[1]

def glass(t):
 # sunwatch.casting still holds the dial over the clock's own centre.
 z,r,a=lantern.sign(t)
 if t<23.876:
  d=1.-S(t,23.082,23.876)
  z+=(1420.+399.j-lantern.CENTER)*d
  r-=113.*d
 return z,r,a

class Reflection:
 """Let the bridge draw the three moving marks once. Keep the actual
 shade, hinge, glass, pulse, face and rays from the two original cels."""
 def __init__(self,pen,t):
  self.pen=pen
  self.t=t
  self.drawn=False
 def __getattr__(self,key):return getattr(self.pen,key)
 def dot(self,x,y,r,c,*args,**kw):
  if r not in (3.67,3.22):
   return self.pen.dot(x,y,r,c,*args,**kw)
 def arc(self,x,y,r,a,b,c,w,*args,**kw):
  if (r,a,b) in ((65.,201.,46.),(175.,213.,19.)):
   # Paint on the *same* glass plane, before the original pulse star.
   light(self.pen,self.t,85. if r==65. else 200.)
   self.drawn=True
  elif (r,a,b) not in ((71.,34.,37.),(186.,23.,28.)):
   return self.pen.arc(x,y,r,a,b,c,w,*args,**kw)

def light(v,t,plane=.0):
 enter=incoming(t)
 z,r,a=glass(t)
 # The outer clock rule contracts to the reflection on the glass.
 # In the second transfer the same mark thins and approaches the limb.
 lamp=S(t,23.876,24.116)*(1.-S(t,26.191,26.591))
 sun=S(t,26.608,26.952)
 if enter:
  p=S(t,23.588,23.876)
  u=S(t,23.579,23.826)*(1.-lamp)
  ra=lerp(.952,65./85.,p)
  arc=lerp(196.,201.+a,p);span=lerp(78.,46.,p)
  fleck=lerp(286.,262.+a,p)
  stroke=lerp(.015,6.37/85.,p)
  dot=lerp(.014,3.67/85.,p)
  lower=lerp(65.,34.+a,p);length=lerp(41.,37.,p)
  base=lerp(.951,71./85.,p);thin=lerp(.009,2.27/85.,p)
  lift=.0
 else:
  p=S(t,26.474,26.752)
  u=(1.-lamp)*(1.-sun)
  ra=lerp(65./85.,.875,p)
  arc=lerp(201.+a,213.,p);span=lerp(46.,19.,p)
  fleck=lerp(262.+a,237.81,p)
  stroke=lerp(6.37/85.,5.63/200.,p)
  dot=lerp(3.67/85.,3.22/200.,p)
  lower=lerp(34.+a,23.,p);length=lerp(37.,28.,p)
  base=lerp(71./85.,.93,p);thin=lerp(2.27/85.,2.81/200.,p)
  lift=p
 offset=-a if plane==85. else .0
 if plane:z,r=.0j,plane
 with v.at(z.real,z.imag,r):
  # Lift the transparent pane away before the first wink, leaving
  # enough clear space for the eyes. Everything stays inside the disk.
  shell=.683*u*(1.-S(t,26.589,26.736))
  if shell>.001:
   with v.at():
    v.disc(.0,.0,.999)
    pool(v,-.476,-.524,1.459,1.273,0xffffb258,.358*shell)
    pool(v,.431,.789,1.17,.725,0xffdf3f37,.387*shell)
    with v.at(.0,-.81*lift,1.,a*(1.-lift)+offset):
     v.curve([(-1.1,.085),(-.22,.214,.476,-.115,1.08,-.476),
        (1.09,-1.21),(-1.19,-1.21),()],C,.0,.128*shell*(1.-lift))
    v.arc(.0,.0,.985,169.+offset,98.,P,.033,.259*shell)
  shine=.758*u+.935*lamp+.786*sun
  tail=.421*u+(.468+.231*pulse(t))*lamp+.546*sun
  v.arc(.0,.0,ra,arc+offset,span,C,stroke,shine)
  v.dot(*pt(.0,.0,ra,fleck+offset),dot,C,.758*u+.94*lamp+.89*sun)
  v.arc(.0,.0,base,lower+offset,length,mix(C,P,lift),thin,tail)

def install():
 if getattr(sunwatch,'_noon11_glass',False):return
 sunwatch._noon11_glass=True
 original=sunwatch.casting
 needle=sunwatch.hands
 fixture=lantern.lamp
 sky=weather.sunlight
 def hands(v,t):
  if not ARRIVAL[0]<t<23.876:return needle(v,t)
  # All three hands remain attached to the flower as they pull in.
  q=1.-S(t,23.422,23.706)
  if q>.001:
   with v.at(.0,.0,1.-.484*S(t,ARRIVAL[0],23.706)):
    lantern.blend(v,q,needle,t)
 def face(v,t):
  if not 23.386<t<23.876:return original(v,t)
  z,r,a=glass(t)
  lantern.fixture(v,t,z,a)
  v.dot(z.real,z.imag,r,R)
  fade=1.-S(t,23.303,23.847)
  lantern.blend(v,fade*(1.-S(t,23.549,23.774)),sunwatch.dial,t,z.real,z.imag,r,fade)
  if t>23.751:
   with v.at(z.real,z.imag,lantern.Z,a):lantern.corona(v,t)
  if t>23.579:light(v,t)
 def lamp(v,t):
  if not (23.876<=t<ARRIVAL[1] or DEPARTURE[0]<t<26.608):return fixture(v,t)
  sheet=Reflection(v,t)
  fixture(sheet,t)
  if not sheet.drawn:light(v,t)
 def solar(v,t):
  if not 26.608<=t<DEPARTURE[1]:return sky(v,t)
  sheet=Reflection(v,t)
  sky(sheet,t)
  if not sheet.drawn:light(v,t)
 sunwatch.hands=hands
 sunwatch.casting=face
 lantern.lamp=lamp
 weather.sunlight=solar
