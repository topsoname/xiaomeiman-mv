"""Act II · looking through the skylight. A bottle of light spills upward."""
from night import *
from cut import *
from harbor import watch
def moon_and_jar(v):
 if v.t<130.184:return watch(v)
 from jarcamera import show
 return show(v,3)

@cue(127.861,'evenfall',1.345,'余晖浮成月亮 · 最后一班船')
def moonrise(v,u,d,p):
 moon_and_jar(v)
@cue(131.074,'cut',.21,'倾倒 · 罐里的星星')
def sparkling(v,u,d,p):
 if v.t<132.504:return moon_and_jar(v)
 from windowkey import swap
 swap(v)
@cue(132.926,'cut',.24,'让星星进来')
def skylight(v,u,d,p):
 if v.t<134.183:
  from windowkey import swap
  return swap(v)
 from portlight import enter
 enter(v)
@cue(136.136,'cut',.29,'从窗外的月牙走向岁月')
def years(v,u,d,p):
 # Borrow the release of the long note for the next night sky. Keep
 # the stars themselves continuous through the end of the old scene.
 t=v.t
 if t<136.819:
  from portlight import enter
  return enter(v)
 if t<=138.808:
  harbor(v,u,d,p)
  return
 from prismdog import stage,wane
 from forthestar import rain
 a=S(t,139.956,141.187)
 if a<1.:
  harbor(v,u,d,p)
 if a>.0:
  if a<1.:v.c.saveLayerAlpha(None,round(255.*a))
  stage(v,meteors=False,subtitles=False,moon=False)
  if a<1.:v.end()
 rain(v,t)
 wane(v,p)

def harbor(v,u,d,p):
 v.all(D)
 wheels(v,u,p)
 coast_town(v,u)
def wheels(v,u,p):
 longstars(v,u,p)
 calendar(v,u,p)
 copper(v,u)
def longstars(v,u,p):
 # Concentric exposures. The motion is cumulative, like a shutter held open.
 x=962;y=461
 rng=rseed(201)
 k=arrive(u,.09,2.4)
 for j in range(131):
  rad=rng.uniform(492,1189)
  a=rng.random()*360
  arc=4+76*ease(p)
  z=rng.uniform(.15,.99)
  stop=a+arc+u*4
  k1=rng.uniform(.24,1.0)*k
  length=k1*arc
  col=C if j%7==0 else (P if j%11==0 else SB)
  th=rng.uniform(1,3.1)
  v.arc(x,y,rad,stop-length,length,col,th,z)
  px,py=pt(x,y,rad,stop)
  if j%7==0:v.star(px,py,9+7*sin(3*u+j),col,z,18*u)
  else:v.dot(px,py,1.5*th,col,z)
def calendar(v,u,p,start=0):
 x=962;y=461
 # Moving moon phases along a single concentric arc
 phaseleft=1.-S(v.t,139.578,140.482)
 for j in range(start,7):
  if j==3 and v.t>138.808:continue
  a=207+j*20+6*p
  xx,yy=pt(x,y,399,a)
  q=fly(u,.07+j*.27,.6)
  if q<=0 or phaseleft<=0:continue
  with v.at(xx,yy,32*q*(.67+.33*phaseleft)):
   v.dot(0,0,1,P,phaseleft)
   if j!=3:v.dot((1 if j>3 else -1)*(2-.45*abs(j-3)),-.12,1.06,D)
 v.arc(x,y,345,207,127,P,2,.72*phaseleft)
def copper(v,u):
 k=arrive(u,.09,2.4)
 # Characters spread slowly as the vowel lengthens.
 q=S(u,1.32,4.91)
 v.sing('long',960,472,148+11*q,C,'m750',1.14+.22*q,0,4,how='rise')
 v.line(737,622,737+446*k,622,L,2)
 v.flower(737+446*k,622,25*fly(u,.14,.5),R,C,69*u)
def coast_town(v,u,size=1.,shift=0.):
 profile=[(0,790),(66,786),(320,859),(820,936),(1290,832),(1472,802),(1810,702),(1920,690)]
 def level(y):return 677.+shift+size*(y-677.)
 v.poly([(x,level(y))for x,y in profile]+[(1920,1080),(0,1080)],MN)
 lagoon(v,.71*u,level(895),1430.-493.*size,141,MN,U)
 with v.at(1430.-u*7,677.+shift,size):
  v.c.translate(-(1430.-u*7),-677.)
  lantern(v,u)
 for j in (0,1):
  if j==0:town(v,u,1148,-28,12,True,True)
  else:town(v,u,1213,-45,15,False,True)
def lantern(v,u):
 coast(v,1430-u*7,876,1.15,D,C,R)
 # Rotating beacon with a made-to-measure cut-off above the water.
 tx=1430-u*7;ty=677
 b=cos(1.77*u)
 # An evening sweep. At full throw the beam has faded before the
 # land ends. Keep the narrow white aperture when the lens faces us.
 strength=1.-b*b
 x=tx+891.*b
 if abs(b)>.001:
  light=sk.Paint(AntiAlias=True)
  light.setShader(sk.GradientShader.MakeLinear([(tx,ty),(x,ty)],
    [0x36fff2c8,0x24fff5d4,0x12fff8ea,0x00fff8ea],[.0,.38,.698,1.]))
  v.c.drawPath(shape((tx,ty-7.),(x,ty+62.),(x,ty+211.),(tx,ty+7.),()),light)
 if strength>.07:
  v.dot(tx,ty,17.+21.*strength,C,.09*strength)
  v.dot(tx,ty,24.+31.*strength,C,.25*strength,1.72)
 v.star(tx,ty,12+23*strength,C,1,3*u)
 # The same rain passes through both skies.
