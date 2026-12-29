"""The two phrases of the intro. Lettering settles on the first pass.
Keep the wall and horizon still for the second: she picks up the camera."""
from paper import *
from acting_curves import Curve as K

def little_wing(v,x,y,r,t,j):
 # The distant eddy lifts two birds together. The second follows the
 # first. No lateral reversal during the title card.
 age=t-7.51
 rise=S(t,7.61,9.331)
 glide=S(t,9.33,12.805)
 a=28.+18.*cos(age*4.81-j)* (1.-.91*glide)+3.5*S(t,11.713,12.594)
 b=27.+17.*cos(age*4.81-.35-j)*(1.-.93*glide)
 with v.at(x,y,r,1.47+4.*rise-7.*glide):
  v.curve([(-67.,-a*.65),(-51.,-a-4.,-17.,-a-3.,.0,-4.),
      (15.,-b-5.,36.,-b-5.,68.,-b*.78),
      (42.,-b*.72,17.,-b*.59,1.,7.),
      (-20.,-a*.59,-43.,-a*.72,-67.,-a*.65)],N)

def harbour(v,t,orb=None,carry=.0):
 v.all(C)
 h=S(t,7.16,8.477)
 y=407.+10.*(1.-h)
 ox,oy,radius=orb if orb is not None else (1416.,y,434.)
 v.dot(ox,oy,radius,R)
 # A crescent of unprinted paper, picked up from the closing lens.
 v.arc(ox,oy,radius+32.,103.,171.,R,2.65)
 for angle,r in ((152.,8.),(189.,5.),(213.,8.)):
  v.dot(*pt(ox,oy,radius+32.,angle),r,R)
 v.curve([(-1.,993.),(417.,1082.,702.,864.,1062.,930.),(1517.,991.,1599.,1066.,1921.,902.),(1922.,1085.),(-1.,1086.),()],U)
 v.curve([(-1.,1055.),(615.,1058.,771.,921.,1054.,979.),(1495.,1063.,1703.,1046.,1921.,960.),(1922.,1085.),(-1.,1086.),()],N)
 for j,(x,y,l) in enumerate(((243.,1033.,128.),(560.,991.,84.),(723.,959.,164.),(901.,943.,92.),(874.,977.,27.))):
  time=t-7.57
  d=3.7*time+1.146*j
  length=l*(.6+.25*sin(.891*d)+.15*cos(1.388*d+.7))
  v.sq(x+4.9*time,y-1.14*time,length,4.85,C,2.41)
 # Carry the pair from the seascape. One bank, then a long glide.
 for j,(px,py,r) in enumerate(((229.,154.,.766),(91.,189.,.438))):
  age=t-7.535-.138*j
  x=px+60.*age-2.14*age*age
  y=py-36.*S(age,-.17,2.77)+14.*S(age,3.49,6.35)
  little_wing(v,x+carry,y,r,t,j)

def lettering(v,x,y,scale,t):
 with v.at(x,y,scale,-5.38):
  for ch,dx,dy,size,a,start in (('小',-299.,-18.,253.,-10.,7.732),
    ('美',-9.,0.,319.,5.,8.117),('满',304.,7.,287.,-1.2,8.514)):
   dt=t-start
   if dt<-.03:continue
   alpha=S(dt,-.03,.132)
   # A single rise. The settlement is shorter than the space between notes.
   k=fly(dt,-.054,.478,.947)
   v.char(ch,dx,dy+62.*(1.-k),size*(.79+.21*k),N,'m900',alpha,a+6.9*(1.-k))
  f=S(t,8.663,9.354)
  if f>0:
   v.trace(shape((-373.,121.),(-88.,212.,115.,166.,355.,181.)),f,R,8.7)
   v.dot(-405.,94.,12.*arrive(t,8.617,.222),R)
  k=fly(t,8.868,.472,1.32)
  if k>0:v.flower(-165.,-154.,47.2*k,R,C,3.+31.*(1.-k))
  a=fly(t,9.233,.49,.978)
  if a>0:v.star(413.,-193.,36.*a,R,1.,-7.+7.*a,1.23)
  b=fly(t,9.355,.428,.91)
  if b>0:v.star(366.,-225.,14.*b,R)
 e=S(t,9.236,9.757)
 if e>0:
  v.line(418.-103.*e,745.,418.,745.,N,2.42,e)
  v.line(595.,745.,595.+103.*e,745.,N,2.42,e)
  v.word('周深',507.,743.+13.*(1.-e),57.,N,'m700',1.43,e)
  v.latin('VOCAL',508.,810.,20.,R,'mono',.29,S(t,9.507,9.951))

def pose(v,t):
 from daylight import scene,re
 from sunhands import act
 q=scene(t)
 with v.at(*re(q.camera[0]),q.camera[1]):act(v,q)
def title(v):
 t=v.t
 harbour(v,t)
 pose(v,t)
 lettering(v,493.,451.,.921,t)
