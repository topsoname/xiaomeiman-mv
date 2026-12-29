"""A fleck of gold touches a fingertip, then becomes the top pin of a clock."""
from paper import *
from indicate import xy,turn
from relay import pool,ray,tint,wavelet
from nightquay import wall
from breezy import breath
from dataclasses import dataclass
from functools import cached_property
import stardrift as film
import secondhand as second
import moonpendant as pendant
import prismdog as dog
import goldfocus as focus

SILK=0xff98c3ff
DUST=0xffabcaff
AMBER=0xffffd977
WARM=0xffffefb7
START=144.705
END=150.612
@dataclass(frozen=True)
class Course:
 t:float
 @cached_property
 def u(self):return self.t-film.OUT
 @cached_property
 def seconds(self):return film.calendar(self.t)
 @cached_property
 def iris(self):return S(self.t,147.514,148.275)
 @cached_property
 def weight(self):return 1.-S(self.t,148.151,149.876)
 @cached_property
 def visit(self):return S(self.t,145.403,145.875)*(1.-S(self.t,147.584,147.974))
 @cached_property
 def disk(self):
  x,y,r=film.centre(self.t)
  return x,y,r-21.
 @cached_property
 def star(self):return film.lamp(self.t)
 @cached_property
 def light(self):return complex(*self.star[:2])
 @cached_property
 def touch(self):return breath(self.t,147.182,147.399,147.654)
 @cached_property
 def lesson(self):return breath(self.t,145.054,145.337,145.794)
def horizon(v,q):
 if q.weight<.001:return
 a=q.weight
 wall(v,.0,-19.,1920.,1117.,[tint(0xff182f65,.36*a),tint(0xff2e528e,.204*a),tint(0xff32528c,.51*a)],[.0,.47,1.])
 # Keep the same scattered sky through the focus pull. The veil moves
 # more slowly than the foreground pinpoints or the silver rims below.
 fog=dog.FINAL.sky.mist
 s=q.seconds
 mist=a*(1.-.58*S(q.t,147.753,148.48))
 for j,(z,w,h,theta)in enumerate(fog.groups):
  if j%4==0:continue
  dx=41.*s+12.*sin(.717*s+.47*j)
  with v.at(*xy(z+dx+9.5j*s),1.,theta):
   pool(v,.0,.0,2.68*w,2.11*h,0xff6592ed,.057*mist)
 quiet=q.iris
 if not quiet<.9999:return
 a*=1.-quiet
 for i,(z,r,c,op) in enumerate(fog.specks):
  if i%2:continue
  x=z.real+34.64*s
  y=z.imag+8.32*s
  level=.877*S(x,-5.,106.)*a*op
  if 88.<x<639. and 197.<y<831.:level*=.364
  if level>.008:
   v.dot(x,y,r,c,level)

def spindrift(v,x,y,w,ink,*args,**kwargs):
 t=v.t
 if not START<t<148.228 or w not in (919,1119):
  return prior_cloud(v,x,y,w,ink,*args,**kwargs)
 q=Course(t);s=q.seconds
 off=213.*q.iris
 a=1.-q.iris
 if a<.002:return
 if w==1119:
  # Near bank crossing the lower left. Concave rhythm leaves a clear
  # path in front of the hand and beneath the words.
  with v.at(-299.+134.*s,off):
   v.curve([(-501.,963.),(-135.,905.,42.,988.,231.,967.),
      (274.,880.,418.,886.,467.,936.),(537.,827.,719.,851.,774.,960.),
      (846.,934.,914.,970.,947.,1013.),(1131.,1014.,1267.,1093.,1558.,1088.),
      (1558.,1330.),(-521.,1328.),()],0xff274680,a=.686*a)
   v.curve([(-381.,1042.),(-75.,1016.,65.,1081.,197.,1055.),
      (259.,981.,372.,986.,411.,1029.),(438.,972.,531.,949.,596.,985.),
      (718.,932.,813.,977.,852.,1042.),(933.,1019.,994.,1044.,1047.,1097.),
      (1272.,1149.),(1289.,1369.),(-367.,1398.),()],0xff172c59,a=.851*a)
  return
 # A different silhouette overhead. The rim rounds away into the opening,
 # with no flat cut through the stars.
 with v.at(1347.+111.*s,-off):
  v.curve([(-158.,-198.),(-86.,-8.,3.,39.,147.,41.),
    (192.,102.,301.,127.,393.,78.),(477.,101.,538.,112.,582.,102.),
    (628.,147.,731.,179.,848.,123.),(1160.,52.),(1061.,-209.),()],0xff294982,a=.798*a)
  v.curve([(-8.,-311.),(5.,-137.,188.,42.,330.,27.),
    (413.,80.,482.,73.,528.,55.),(651.,108.,725.,88.,778.,39.),
    (1171.,-41.),(1128.,-234.),()],0xff1c3267,a=.914*a)
def field(v):
 if START<v.t<149.876:horizon(v,Course(v.t))
 prior_field(v)

def filaments(v,q):
 x,y,r=q.disk
 s=q.seconds;g=q.visit
 if g<.001:return
 with v.at(x,y,r/478.):
  v.disc(.0,.0,477.68)
  wall(v,-479.,-482.,479.,484.,[tint(0xff82b4fe,.288*g),tint(0xff4f7fde,.173*g),tint(0xff203579,.69*g)],[.0,.46,1.])
  pool(v,-283.,-221.,371.,399.,DUST,.46*g)
  pool(v,-324.,-169.,178.,259.,WARM,.158*g)
  # The approaching star catches on a thin rim before the iris takes it.
  theta=degrees(atan2(q.light.imag-y,q.light.real-x))
  v.arc(.0,.0,465.,theta-66.,107.,C,1.42,.343*g)
  v.arc(.0,.0,459.,theta-24.,44.,DUST,2.73,.331*g)
  with v.at(153.*s-181.,-17.*s):
   v.curve([(-902.,318.),(-674.,288.,-495.,313.,-243.,300.),
      (-51.,288.,174.,269.,462.,319.),(636.,350.,852.,387.,1226.,233.),
      (1311.,643.),(-972.,714.),()],0xff264a9d,a=.303*g)
   v.curve([(-937.,403.),(-529.,371.,-293.,463.,-59.,383.),
    (226.,287.,436.,379.,613.,385.),(882.,394.,1033.,356.,1149.,306.),
    (1173.,681.),(-983.,664.),()],0xff264683,a=.364*g)
  # A reflection in the lower arc suggests the skyline below without
  # introducing another subject or letting the figure lose her silhouette.
  for j,(xx,yy,wid)in enumerate(((-284.,211.,123.),(-201.,247.,78.),(-188.,342.,237.),
       (-288.,273.,93.),(235.,-248.,107.),(246.,-322.,207.),(307.,-101.,59.))):
   a=.314+.18*sin(2.1*s+.357*j)
   x1=xx-186.+(s*(68.+(j%3)*19.)+73.*j)%338.
   if s>0.:
    a*=S(x1,xx-186.,xx-141.)*(1.-S(x1,xx+104.,xx+151.))
   with v.at(x1,yy,1.,-8.+9.*sin(1.113*s+1.182*j)):
    wavelet(v,.0,.0,wid*.614,3.4,L,a*g)
  for j,(xx,yy,r0) in enumerate(((-189.,311.,3.6),(-321.,176.,3.),(-273.,339.,1.9),
     (277.,-188.,2.4),(358.,-109.,3.1),(-126.,-262.,2.),(189.,-321.,4.1))):
   u=.57+.37*sin(3.15*s+2.11*j)
   x1=xx+39.*sin(.89*s+j)
   v.dot(x1,yy,r0,C,g*.579*u)
   if j in(1,6):v.star(x1,yy,r0*4.2,C,.539*u*g,12.,1.14)
def lit(v,T=None,power=1.,flood=(.0,.0)):
 if 145.403<v.t<147.617:filaments(v,Course(v.t))
 prior_lit(v,T,power,flood)
def gold(v,S0=None):
 t=v.t
 if S0 is not None or not START<t<148.312:return prior_gold(v,S0)
 q=Course(t)
 x,y,r,_,_=q.star
 gain=S(t,144.726,145.316)*(1.-S(t,147.721,148.312))
 if gain>.001:
  h=gain*(.277+.361*q.touch+.251*q.lesson)
  pool(v,x,y,3.06*r,2.91*r,P,.456*h)
  pool(v,x,y,1.73*r,1.68*r,WARM,.614*h)
  e=breath(t,145.046,145.321,145.789)
  if e>.002:
   # One line only. It contracts towards the leaf when it takes off,
   # then falls away as the reaching arm becomes the line of action.
   points=[xy(complex(*film.lamp(max(145.046,t-i*.0138))[:2]))for i in range(21)]
   if t>145.103:
    v.poly(points,P,2.98,.72*e)
    for j,k in enumerate((9,13,19)):
     if t-k*.0138>145.045:v.dot(*points[k],4.67-.58*j,C,(.73-.15*j)*e)
 prior_gold(v,S0)
def narrow(v,mag=1.11,k=0):
 prior_narrow(v,mag,k)
 t=v.t
 if not 147.269<t<147.575:return
 g=breath(t,147.269,147.402,147.575)
 fingertip=film.finger(t)
 pool(v,*xy(fingertip),37.,32.,AMBER,.407*g)
 ray(v,*xy(fingertip-2.72j),10.4*g,.922*g,-9.,1.138)


def registered(t):
 # Match the opening of the iris to the actual cel, not its nominal centre.
 # Offsets here are measured in the paper drawing, at three times the cel.
 p=pendant.pose(t)
 a=1.-S(t,148.004,148.169)
 return p._replace(base=p.base+p.axes*(6.67-5.09j)*a)
def knuckle(v):
 # As the fingers underneath the nearer paw withdraw, the small arc
 # between the pad and wrist lengthens into the edge resting on the moon.
 t=v.t
 if not (147.617<=t<148.173):return prior_near(v)
 h=S(t,147.943,148.162)
 x0=lerp(297.,324.,h);y0=lerp(583.,510.,h)
 def mixp(a,b):return tuple(lerp(x,y,h)for x,y in zip(a,b))
 p=[(384.,522.),(328.,452.,201.,464.,159.,530.),
    (134.,578.,184.,602.,221.,593.),
    mixp((244.,573.,263.,549.,x0,y0),(258.,589.,268.,531.,x0,y0)),
    mixp((337.,599.,376.,556.,382.,517.),(361.,508.,371.,515.,382.,517.))]
 v.curve(p,pendant.cat.FUR)
 v.curve(p[:3],N,11.)
 v.curve([(219.,588.),
    mixp((249.,571.,261.,548.,x0,y0),(257.,581.,261.,529.,x0,y0)),
    mixp((263.,559.,252.,589.,221.,599.),(268.,536.,259.,592.,221.,599.)),()],N)
 for x,y in ((165.,576.),(193.,592.)):
  v.curve([(x,y),(x-3.,y-14.,x+2.,y-24.,x+12.,y-29.),
       (x+6.,y-21.,x+3.,y-9.,x+7.,y+2.),()],N)

def vignette(v,t,z,r,p,f):
 # The glass is centred on the sleeping kitten, not on a screen circle.
 # Protect the two ears and the folded paws as the shoulder and sleeve recede.
 if f<=.0:return
 cut=S(t,147.721,147.994)
 with v.at():
  v.c.saveLayer(None,sk.Paint(BlendMode=sk.BlendMode.kDstIn))
  v.all(C,1.-f)
  radius=r*(1.+1.462*(1.-cut))
  glow=sk.Paint()
  def alpha(a):return tint(C,a*(1.-cut))
  glow.setShader(sk.GradientShader.MakeRadial(xy(z),radius,
    [alpha(.925),alpha(.91),alpha(.78),alpha(.05),alpha(.0)],[.0,.17,.417,.89,1.]))
  v.c.drawCircle(*xy(z),radius,glow)
  with v.at():
   v.disc(*xy(z),r)
   p.place(v)
   pendant.cat.chest(v)
   pendant.cat.relax(v,t,.0)
   v.end()
  v.end()

def aperture(v,t):
 if not 147.617<=t<148.173:return prior_paint(v,t)
 # The projection of the original hand-painted cel and the moving clock
 # pendant have the same optical centre. Trade over as the eyelid closes.
 cx,cy,r=film.centre(t)
 z,T,cr=pendant.focus(t)
 p=registered(t)
 alpha=S(t,147.952,148.054)
 q=S(t,148.1,148.428)
 if alpha<1.:
  blue=1.-S(t,147.671,148.004)
  v.dot(cx,cy,r-21.,U,blue)
  filaments(v,Course(t))
  v.dot(*xy(z),cr,U,S(t,147.657,147.962))
  f=S(t,147.645,147.998)
  v.c.saveLayer(None,None)
  prior_lit(v,T,.955)
  vignette(v,t,z,cr,p,f)
  v.end()
  k=breath(t,147.706,147.899,148.05)
  if k>.001:
   h=cr+78.*(1.-f)
   v.arc(*xy(z),h,211.+79.*f,136.*k,L,1.38,.47*k)
 v.dot(cx,cy,r,L,.43*S(t,148.291,147.926),2.)
 if alpha>.0:
  v.c.saveLayerAlpha(None,round(p.opaque*alpha*255))
  pendant.cradle(v,t,p)
  with v.at():
   v.disc(*xy(p.hub),p.radius)
   p.place(v)
   pendant.cat.relax(v,t,q)
   v.end()
  v.end()
 v.dot(*xy(p.hub),p.radius+6.*q,mix(P,L,q),(.90-.47*q)*p.opaque*S(t,147.722,147.998),2.88)

def watch(v,t):
 if 147.826<t<END:
  x,y,r=film.centre(t)
  z=complex(x,y)
  active=S(t,147.843,148.286)*(1.-S(t,149.636,150.605))
  k=breath(t,147.839,148.167,148.813)
  # Let the descending star wake up the glass at twelve, then leave the
  # six moving points completely alone for the one-second exposure.
  v.dot(x,y,r-13.,0xff172f60,.316*active)
  pool(v,x,y-r,96.,87.,P,.289*k)
  if k>.005:
   for side in (-1.,1.):
    arc=107.*S(t,148.029,148.741)
    if arc>.001:
     v.arc(x,y,r-8.,-90.,side*arc,P,3.64,.599*k)
     v.dot(*pt(x,y,r-8.,-90.+side*arc),4.8,C,.883*k)
 prior_dial(v,t)
def meteor(v,t,j,k=1):
 if 147.93<t<END and k==1:
  clock=second.Q['dsecond'][1][j]
  u=t-clock
  if -.421<u<.884:
   i=j//2
   side=(-1,1)[j%2]
   theta=turn((37.,26.,17.)[i])
   progress=sat((u+.418)/.646)
   d=1.-(1.-progress)**2.48
   h=S(t,clock-.241,second.STOP)
   span=(1.-d)*583.+102.*(1.-h)
   r=(52.,74.,41.)[i]*(.58+.42*d+.193*event(u,-.154,.307))
   z=complex(960.+side*(618.,687.,618.)[i],(174.,504.,820.)[i])
   vec=complex(side*theta.real,-theta.imag)
   p=z+span*vec
   if -225.<p.real<2145.:
    col=SILK if side<0 else AMBER
    gain=breath(u,-.381,.026,.797)*(1.-S(t,150.402,150.611))
    pool(v,*xy(p),r*2.95,r*2.724,col,.216*gain)
    pool(v,*xy(p),r*1.31,r*1.34,col,.23*gain)
    for j0 in range(3):
     q=p+(28.+j0*41.+(55.+23.*j0)*progress)*vec+1j*vec*(16.+7.*sin(pi*progress+j0))*(-1. if j0==1 else 1.)
     v.dot(*xy(q),2.46+.406*j0,C if not j0 else col,.722*gain)
 prior_meteor(v,t,j,k)

def exchange(v,version=4):
 # The meteor leaves the branch while the lifted fingertip is already
 # perceptible ahead of it. Let the old leaves overlap the new silhouette.
 t=v.t
 if version!=4 or not 145.204<t<145.847:return prior_exchange(v,version)
 behind=1.-(1.-S(t,144.768,145.604))*(1.-.475*S(t,145.211,145.424))
 focus.background(v,t,behind)
 focus.shutter(v,t,version)
 illumination=S(t,145.204,145.806)
 depth=1360.+393.*S(t,145.27,145.642)
 film.lit(v,power=.955,flood=(illumination,-depth))
 out=S(t,145.036,145.407)
 if out<1.:
  v.c.saveLayerAlpha(None,round(255*(1.-out)))
  with v.at(-21.*out,46.*out):focus.tree.branchlayer(v,t,False)
  v.end()
 focus.tree.lyrics(v,t)
 film.lyrics(v,S(t,145.259,145.436))
 film.gold(v)

def install():
 global prior_exchange,prior_near,prior_dial,prior_meteor,prior_paint,prior_field,prior_cloud,prior_lit,prior_narrow,prior_gold
 if getattr(film,'_ns_flight',False):return
 prior_field=film.field;prior_cloud=film.cloud;prior_lit=film.lit
 prior_narrow=film.narrow;prior_gold=film.gold
 film.cloud=spindrift;film.field=field;film.lit=lit
 film.narrow=narrow;film.gold=gold
 prior_dial=second.dialface;prior_meteor=second.meteor;prior_paint=pendant.paint
 second.dialface=watch;second.meteor=meteor;pendant.paint=aperture
 prior_near=pendant.cat.near
 pendant.cat.near=knuckle
 prior_exchange=focus.enter
 focus.enter=exchange
 film._ns_flight=True
