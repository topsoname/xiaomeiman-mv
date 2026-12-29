"""The harbour window becomes a clock. The pin remains on the
girl's moving hair until the silhouette has let go of it."""
from paper import *
from graphics import heads
from moonwake import blend
from indicate import xy
import gait,bayside

START=19.976
CENTER=1401.+466.j
def letters(v,t):
 a=1.-S(t,20.07,20.58)
 if a>0.:blend(v,a,bayside.text,False,a)
 # Keep three pieces of ink alive from the previous line.
 for j,i in enumerate((0,2,3)):
  x0=427.+(j-1)*91.*1.25
  x1=478.+(i-1.5)*109.*1.136
  l=S(t,20.315-.012*j,20.818-.007*j)
  k=event(t,Q['rush'][1][i]-.14,.363)
  v.sing('rush',lerp(x0,x1,l),328.-43.*l-5.6*k,lerp(91.,109.,l)+1.87*k,
         N,'m600',1.,i,i+1,how='hold',base=1.)
 v.sing('rush',416.088,285.,109.,N,'m600',1.,1,2,how='rise',lead=.175,amplitude=.55)
 v.sing('rush',523.,499.,186.,[N,N,R],'m900',1.071,4,how='bloom',amplitude=.7,lead=.171)
 if t>22.19:heads(v,741.,411.,125.,R,-28,arrive(t,22.282,.403),8.)

def steps(t):
 x=-195.+(t-20.361)*284.
 z=1.014
 q=(x-117.)/(232.*z)
 look=.32*event(t,21.634,.868)+1.91*S(t,22.812,23.366)
 return gait.pose(x,936.,z,q,look=look),q
def cat(v,t):
 r,q=steps(t)
 if r.origin[0]<-221.:return
 for p in r.paws:
  a=S(p.lift,29.,.0)
  v.oval(p.contact[0]+4.,937.9,42.-6.*a,5.3+3.43*a,N,.4*a)
 gait.draw(v,r,q,N,R,1.-event(t,22.352,.177))

def silhouette(v,t):
 if t>=20.562:return
 if t<=START:return bayside.foreground(v,.0)
 a=S(t,START,20.379)
 f=1.-S(t,20.256,20.562)
 tone=mix(J,C,S(t,20.213,20.47))
 m=1.-a
 red,green,blue=[((tone>>k)&255)*a/255. for k in (16,8,0)]
 mat=sk.ColorFilters.Matrix([m,0,0,0,red,0,m,0,0,green,0,0,m,0,blue,0,0,0,f,0])
 v.c.saveLayer(None,sk.Paint(ColorFilter=mat))
 bayside.foreground(v,.0)
 v.end()
def pin(t):
 p=bayside.pose
 return complex(*bayside.ORIGIN)+bayside.SCALE*p.track(p.scene(t),711.6,231.5)-.278+.513j
def anchor(t):
 x,y,r=bayside.WIN
 k=S(t,20.079,21.095)
 return lerp(complex(x,y),CENTER,k),lerp(r,384.,k)

def blossom(v,x,y,rad,spin,f):
 # Steady pin with five petals, resolves at the centre of the clock.
 with v.at(x,y,rad,spin):
  for i in range(5):
   n=(1.-f) if i==0 else .0
   v.oval(.0,-.48+.015*n,.695+.024*(1.-f),1.06-.033*n,R)
   v.c.rotate(72.)
  v.dot(.0,.0,lerp(.246,.224,f),C)
def seed(v,t):
 g=S(t,19.98,20.185)
 if g<.001:return
 f=S(t,20.358,20.858)
 z=anchor(t)[0]
 if f<1.:z=lerp(pin(t),z,f)+sin(pi*f)*(53.-35.j)
 rad=lerp(57.,39.,f)+2.82*event(t,20.831,.245)
 blend(v,g,blossom,*xy(z),rad,-.6+51.*f,f)
def watch(v,t):
 e,r=anchor(t)
 w,outer,letter,size=73.,20.,284.,111.
 h=S(t,20.392,20.922)
 z=r/446.
 # White rim grows inward across the porthole.
 if h>0.:v.dot(*xy(e),r+outer*h,R,S(t,20.392,20.491))
 with v.at(*xy(e),z):
  with v.at():
   v.c.translate(-1426.,-512.)
   bayside.room(v,.0,112.*S(t,20.009,21.534),1001.)
  if h>0.:
   v.dot(.0,.0,446.51-.5*w*h,C,S(t,20.392,20.451),w*h+.77)
   v.dot(.0,.0,446.51-w*h,R,h,3.2)
   v.dot(.0,.0,446.51+outer*.53*h,C,h,2.4)
  for i in range(60):
   a=i*6.-90.
   f=S(t,20.583+.295*i/60,20.829+.263*i/60)
   if f<.001:continue
   main=i%5==0
   d=446.-.169*w
   v.line(*pt(.0,.0,d-w*(.665 if main else .291)*f,a),*pt(.0,.0,d,a),R if not(i%15)else N,(8.51 if main else 3.47)*f)
  for i,n in enumerate(('3','6','9','12')):
   f=fly(t,20.741+.036*((i+1)%4),.323,.5)
   if f<=.001:continue
   v.latin(n,*pt(.0,.0,letter,i*90.),size*f,C if i==1 else N,'monob',-.046)
  sec=4.+t-20.736
  for i,(a,length,stroke)in enumerate([(-145.+sec/120.,197.,31.),(-30.+sec/10.,287.,21.),(6.*sec-90.,341.,8.31)]):
   f=fly(t,20.836+.031*i,.411,.39)
   if f<.01:continue
   v.line(*pt(.0,.0,(62. if i==2 else 12.)*f,a+180.),*pt(.0,.0,length*f,a),R if i==2 else N,stroke)

def minute(v,t):
 v.all(C)
 with v.at():
  # Clip to the stationary sill in screen space, never to the moving dial.
  v.clip(.0,.0,1920.,937.)
  watch(v,t)
 v.line(-4.,936.,1924.,936.,N,3.)
 silhouette(v,t)
 v.box(-3.,945.,1926.,139.,N)
 seed(v,t)
 cat(v,t)
 letters(v,t)
