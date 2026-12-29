"""A small bay. The same glints and birds persist as a hand-held view
opens into the circle behind the bench, and then into a print."""
from graphics import *
from coastline import ferry,rock
from reflection import density
from wings import soar
from types import SimpleNamespace

# Keep the band broken and the colour restrained. The hull, lamp and
# foreground faces have more contrast than the surrounding waves.
sea=SimpleNamespace(seed=617,far=67,middle=45,near=21,energy=1.437,
 width=1.08,height=1.273,sand=.377,scale=.866,screen=62,glare=.853,
 surf=1.188,strong=.342,warm=.519,span=1.032,lean=.594,slope=.376)

def rising(u):
 # Maintain the slope of the sky after the pan.
 if u>=.336:return arrive(u,.16,3.13)
 a=.031;b=.336
 t=res(u,a,b)
 return (t*t*(3.-2.*t))*arrive(b,.16,3.13)+t*t*(t-1.)*(b-a)*(3./3.13)*(1.-(b-.16)/3.13)**2

def streak(v,x,y,w,h,c,a):
 if a<.003 or w<.39 or h<.15:return
 with v.at(x,y,w/100.,0.,h/100.):
  v.curve([(-50.,-3.),(-41.,-6.,-14.,-10.,-6.,-27.),(7.,-56.,25.,-15.,50.,-6.),
    (28.,7.,20.,2.,12.,21.),(5.,51.,-4.,39.,-14.,16.),(-28.,-5.,-39.,10.,-50.,-3.),()],c,a=a)

def mask(x,y,u,w=15.):
 # The little boat, lantern and the arc of the hair have quiet water behind them.
 a=(1.-S(abs(x-674.-u*29.),43.,115.+w*.58))*(1.-S(abs(y-569.),21.,64.))
 b=(1.-S(abs(x-705.),20.,87.+w*.5))*(1.-S(y,467.,498.))
 c=(1.-S(abs(x-1023.),171.,249.))*(1.-S(abs(y-595.),117.,185.))
 return (1.-.949*a)*(1.-.868*b)*(1.-.927*c)
def spray(v,u,d):
 rnd=rseed(d.seed)
 for tier,n,y0,y1 in [(0,d.far,416.,494.),(1,d.middle,489.,618.),(2,d.near,609.,816.)]:
  for j in range(n):
   x0=rnd.uniform(477.,1428.)
   z=rnd.uniform(y0,y1)
   y=(z-409.)/417.
   h=d.height*(1.+4.75*y)*rnd.uniform(.94,1.98)
   w=d.width*rnd.uniform(8.,33.)*(.916+3.08*y)
   rate=2.25*rnd.uniform(.665,1.14)/(1.+.332*y)
   b=rnd.uniform(.0,tau)
   r=b+rate*u
   hue=rnd.random()
   e=rnd.uniform(.46,1.)
   g=rnd.uniform(.665,1.44)
   x=x0+(1.+1.6*y)*(7.2*sin(.648*r)+7.8*u*g)
   yy=z+(1.+3.13*y)*cos(b+.56*rate*u)
   high=hue<.39
   soft=hue>.598
   c=(C if high else 0xff8db8f4) if not soft else 0xff163d9b
   f=mask(x,yy,u,w)
   a=e*d.energy*(.604+.36*cos(r))*(.89 if high else .831)
   if soft:a*=.84
   t=w*(.717+.44*sin(r-.9))
   streak(v,x,yy,t,h*(.91+.228*cos(r-1.)),c,f*a)
   if j%8==2:
    streak(v,x+.628*t,yy-.76*h,.288*t,.786*h,c,.883*f*a)
def front(v,u,d):
 v.box(405.,409.,1108.,514.,U)
 for j,(h,c,a) in enumerate([(18.,0xff76a5fa,.86),(30.,0xff6b9dff,.36),(66.,0xff83b5ff,.146)]):
  v.box(494.,409.,952.,h,c,a=a*d.sand)
 v.line(443.,409.,1482.,409.,L,1.75,.72)
 if d.strong:
  # Soft long undulations beneath the breaking crests
  for j in range(6):
   y=446.+j**1.61*26.1
   a=5.63+2.84*j
   p1=u*.56+j*2.78
   xx=522.+sin(p1)*60.
   with v.at(xx,y,1.,0.,a):
    v.curve([(-179.,0.),(-75.,-1.,25.,-1.,202.,-.37),
       (287.,-.02,456.,1.,562.,.0),
       (763.,-1.75,951.,-.24,1022.,.44),
       (721.,-.43,664.,.95,543.,1.08),
       (406.,1.18,245.,.12,178.,.06),
       (-21.,-.22,-41.,.38,-179.,0.),()],0xff2953ba,a=d.strong*(.52+.163*cos(p1)))
 spray(v,u,d)
def tower(v,u):
 with v.at(702.,474.,.534/1.09):
  rock(v,SimpleNamespace(pier=(.0,.0),u=u))

def crest(v,x,y,w,h,c,a,mode,k):
 if w<.54 or h<.15 or a<.006:return
 if mode==3:return v.bar(x,y,w,0.,c,h,a)
 if mode==4:return v.oval(x,y,w,h,c,a)
 if mode==5:return streak(v,x,y,w,h,c,a)
 with v.at(x,y,w*.01,0.,h*.01):
  if mode==0:
   v.curve([(-50.,-2.),(-36.,-4.,-21.,-28.,-6.,-35.),
     (13.,-44.,19.,16.,50.,-16.),(38.,7.,26.,29.,12.,34.),
     (-6.,42.,-9.,-16.,-50.,-2.),()],c,a=a)
  if mode==1:
   v.curve([(-50.,-13.),(-36.,15.,-14.,-38.,-2.,-34.),
     (18.,-39.,34.,14.,50.,10.),(28.,39.,4.,-15.,-5.,5.),
     (-27.,47.,-47.,35.,-50.,-13.),()],c,a=a)
  if mode==2:
   v.curve([(-50.,0.),(-22.,-7.,-17.,-46.,-11.+k*3.,-45.),
     (3.,-43.,9.,17.,14.,9.),(24.,-8.,31.,-31.,50.,-12.),
     (26.,-16.,24.,54.,11.,45.),(-9.,33.,-8.,-28.,-50.,0.),()],c,a=a)
def offset(x,y,w,u):
 head=955.-18.*S(y,439.,488.)-46.*S(y,544.,634.)
 right=x+w*.47
 f=1.-S(right,head-32.,head+7.)*S(y,415.,462.)
 q=(1.-S(abs(x-674.-u*29.)-w*.36,47.,87.))*(1.-S(abs(y-570.),30.,76.))
 return (1.-.812*q)*f
def lerpC(d,q,f):
 if q<d.warm*(.384-.191*f):return P
 elif q<d.warm*.558:return mix(C,P,.38)
 else:return C
def sparks(v,u,d):
 sx=918.
 h=409.
 rise=rising(u)
 count=d.screen
 rng=rseed(d.seed+313)
 for i in range(count):
  f=(i+.31)/count
  z=f**1.426
  b=rng.uniform(0.,tau)
  energy=rng.uniform(.71,1.19)
  rate=u*rng.uniform(2.65,5.076)
  g=b+rate
  y=h+9.+(255.+62.*rise)*z+(1.+3.96*z)*cos(b+.44*rate)
  slope=(.6+.578*sin(f*pi))*(.945+.175*rise)
  x=sx-(190.*z+25.*sin(pi*f))*d.lean
  x+=(rng.uniform(-53.,48.)*slope*d.span+(5.+12.*z)*sin(b+.713*rate))
  c=lerpC(d,rng.random(),f)
  w=(23.+80.*f)*(.785+.302*cos(g-.351))*d.scale*rng.uniform(.55,1.15)
  k=sin(g)
  a=energy*(.814+.308*cos(g-1.12))
  a*=offset(x,y,w,u)
  height=(3.07+4.91*f)*(.866+.278*k)*d.surf
  style=(0,2,1,0,5)[i%5]
  if i%4==3:
   if d.slope:crest(v,x+1.,y+height*.825,w*.92,height*.662,0xff25449c,d.slope*a,style,k)
   crest(v,x-.626*w,y+.233*height,.181*w,height*.68,c,.899*a,style,k)
  crest(v,x,y,w,height,c,a,style,k)

def reflection(v,u,level):
 # Distant horizontal reflections of the fixed breakwater and moving hull.
 ux=674.+u*29.
 base=592.+3.12*sin(4.3*u)
 for j in range(12):
  p=u*4.1+2.31*j
  t=cos(p)
  y=base+6.+j*4.+2.1*t
  x=ux+14.*sin(1.36*j)+12.*sin(p*.867)
  c=[D,C,P,U,C,R,C,N,U,R,C,C][j]
  w=(54.-2.8*j)*(1.+.27*t)
  a=(.683-.043*j)*level
  crest(v,x,y,w,4.21-j*.142,c,a,[0,5,2,4][j%4],t)
 for j in range(15):
  p=u*4.32+j*2.38
  t=sin(p)
  y=489.+2.55*j+t
  x=703.+5.*sin(3.4*u+1.28*j)
  if j>=9:x+=3.7*j*t
  c=[D,N,C,R,C,N,C,C,R,R,C,C,L,C,L][j]
  w=(23.-.71*j)*(1.13+.319*t)
  a=(.705-.031*j)*level
  crest(v,x,y,w,3.34-j*.053,c,a,[0,4,2,0,3][j%5],t)
def lighting(v,u):
 for x,y,t,r in [(891.,461.,.816,16.),(807.,653.,1.184,19.),(1221.,534.,1.669,17.),(854.,480.,2.26,13.),(642.,614.,2.958,18.),(1184.,463.,3.437,14.2),(866.,495.,3.98,21.3),(782.,678.,4.48,13.)]:
  s=event(u,t-.514,1.028)
  if s>.0001:
   dx=7.8*sin(3.114*u)
   v.star(x+dx,y,r*s,C,1.,-3.7,.818)
   v.dot(x+dx+r*.812,y-r*.518,r*s*.114,C)
def sliver(v,u,d):
 p=rising(u)
 sx=918.
 r=sqrt(158.**2-(25.+82.*p)**2)
 for j in range(6):
  w=(2.06-.213*j)*r
  x=sx+sin(3.68*u+j*4.66)*14.
  y=409.+j**1.4*2.542
  if not j:
   v.bar(x,410.,w-.5,0.,0xfffa594a,1.53,d.glare)
   continue
  for k in range(2+j):
   g=u*2.73+1.623*k+2.8*j
   xx=x+(.5-(k+.5)/(2+j))*w
   width=w/(2+j)*(.721+.195*cos(g))
   v.bar(xx,y+1.8*cos(1.9*g),width,0.,0xffffa976 if j<2 else P,1.89,d.glare*(.816-.109*j))

def morning_glints(v,t,sx):
 if t<=54.73 or t>=55.48:return
 fade=1.-S(t,55.065,55.48)
 x=sx+12.+sin((t-55.13)*5.69)*7.2
 for j in range(7):
  f=j/6.
  a=cos(j*13.3+t*5.77)
  xpos=x+(21.+13.*f)*sin(j*4.78)+a*3.-15*f
  y=418.+105.*f**1.45+2.*a
  v.bar(xpos,y,(28.+36.*f)*(.591+.27*a),0,C if j%4 else P,2.76+1.93*f,fade*.894)
 for i,(dx,y,r,a,when) in enumerate([(-5.,439.,25.1,-6.,54.751),(23.,475.,14.2,12.,54.822)]):
  g=event(t,when,.587)
  v.star(x+dx,y,g*r*.959,P if i==0 else C,1.,a,1.118)
  if not i:v.star(x+dx,y,g*r*.78,C,1.,a,1.118)


def land(v,a):
 v.curve([(1068.,413.),(1112.,401.,1156.,398.,1193.,380.),(1219.,369.,1241.,368.,1265.,373.),
   (1339.,383.,1335.,367.,1470.,361.),(1484.,456.),(1051.,424.),()],J,a=.673*a)
 v.curve([(1135.,411.),(1211.,403.,1243.,397.,1275.,384.),(1304.,371.,1331.,371.,1357.,363.),
   (1470.,329.),(1474.,432.),()],0xff507be0,a=.412*a)
 v.curve([(470.,378.),(548.,361.,556.,381.,606.,393.),(638.,400.,674.,399.,709.,416.),(455.,421.),()],0xff507be0,a=.431*a)

def flight(u,j):
 x0=797.;z=.74
 dx,y0,w,rate,delta=[(57.,271.,124.,2.21,.24),(-100.,211.,75.,2.61,1.28),(-186.,193.,52.,2.44,-.4)][j]
 t=u+delta
 phase=t*rate
 span=sin((t*.915+.019)*pi)
 power=.045+.955*S(span,-.55,.36)
 if j==0:power*=1.-.98*S(u,1.51,1.931)*(1.-S(u,2.54,3.04))
 x=x0+dx+91.*u+11*sin(t*1.36)
 y=y0+14.*sin(t*1.96-.35)-6.55*u
 if j==2:y+=87.*S(u,.944,2.916)
 if j==0:y-=51.*S(u,2.624,4.496)
 bank=-10*cos(t*2.054)+2.8*sin(t*4.825)
 return x,y,w*z,phase,power,N,bank,w*z>87

def sky(v,u,pan):
 a=S(u,.169,.472)
 if a>.001:
  with v.at(1055.,409.+87.*(1.-pan),1.,0.,.873):
   v.c.translate(-1055.,-409.)
   land(v,a)
 f=S(u,.215,.544)
 cloud(v,lerp(672.+19.*u,619.+8.*u,f),lerp(221.,294.,f),lerp(130.,171.,f),C)
 cloud(v,1392.-9.*u,298.,226.,C,a=f)

def air(v,u):
 a=S(u,.27,.533)
 if a>.001:
  with density(v,a):
   for j in range(3):soar(v,*flight(u,j))

def water(v,u,pan):
 d=sea
 t=v.t
 front(v,u,d)
 a=.63+.37*pan
 with v.at(918.+27.*(1.-pan),409.,a):
  v.c.translate(-918.,-409.)
  sliver(v,u,d)
 with density(v,.35+.65*S(u,-.092,.308)):
  sparks(v,u,d)
 morning_glints(v,t,918.+27.*(1.-pan))
 port=S(u,.202,.410)
 if port>.001:
  with density(v,port):
   tower(v,u)
   reflection(v,u,d.surf*.759)
   with v.at(674.+u*29.,592.+3.12*sin(4.3*u),.476):
    ferry(v,SimpleNamespace(ferry=(0.,0.),u=u))
 lighting(v,u)
