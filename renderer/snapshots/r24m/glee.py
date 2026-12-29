"""A wink travels from one face to another in the circle of the flower."""
from hankie import *
from graphics import cloud
from weather import th
ZERO=110.888

# Eye-line, head, chest. The sun is high to the right, just beyond her left ear.
YAW=K(.0,-4.3,.414,-2.5,.517,-1.5,.788,23.4,.938,25.,1.211,23.,1.395,8.,
      1.642,2.9,1.895,1.5,2.355,1.8,2.795,-.65)
PITCH=K(.0,-2.,.318,-7.5,.537,-6.1,.804,-19.9,1.085,-17.6,1.31,2.5,1.563,-6.,1.662,-8.,2.191,-4.,2.814,-3.2)
ROLL=K(.0,-11.,.473,-12.8,.809,-6.4,1.112,-5.5,1.336,-9.8,1.663,-14.3,2.186,-11.889,2.86,-9.)
targetX=K(.291,-.1,.432,-.04,.523,.876,.851,.77,1.109,.72,1.244,.1,1.479,.05)
targetY=K(.319,-.18,.432,-.25,.538,-.97,.618,-.927,1.156,-.86,1.371,-.01)
def expression(u):
 look=complex(targetX(u),targetY(u))
 lifted=S(u,1.342,1.676)
 near=breath(u,.618,.828,1.131)
 weight=breath(u,.972,1.374,1.657)
 perk=breath(u,1.385,1.71,1.992)
 mouth=.166*S(u,.668,.906)+.41*S(u,1.341,1.691)+.194*perk-.138*S(u,1.98,2.779)
 l=1.-S(u,1.351,1.525)
 r=1.-S(u,1.389,1.557)
 return Look(YAW(u),PITCH(u),ROLL(u),l,r,look,mouth,
        -3.84*near+4.13*weight-3.14*perk,3.6*near-2.05*weight+1.63*perk,
        .743+.257*lifted,lifted,.667*perk,-.213*near+.71*lifted)

@dataclass(frozen=True)
class Scene:
 dot:complex
 radius:float
 portrait:complex
 size:float
 horizon:float
 bank:float
 def head(self,u):
  show=S(u,-.092,.548)
  motion=1.-S(u,-.23,.644)
  k=breath(u,.373,.63,.902)
  b=breath(u,.932,1.318,1.541)
  a=S(u,1.3,1.666)
  h=breath(u,1.387,1.69,2.132)
  return self.portrait+complex(-38.*motion+27.8*show-.7*a,
          515.*motion-8.6*k+10.7*b-15.11*a-12.89-7.5*h+4.6*S(u,2.32,2.794))
 def sun(self,u):
  return self.dot+complex(-9.7*S(u,.368,.857),-11.*S(u,-.28,.472)+6.5*breath(u,.53,.939,1.329)-8.7*S(u,1.387,1.721))
 def pose(self,u):
  return replace(expression(u),roll=ROLL(u)+self.bank)
OPTIONS=(
 Scene(154.-132.j,112.,-123.+211.j,1.112,None,.0),
 Scene(172.-143.j,102.,-138.+179.j,1.008,158.,7.9),
 Scene(145.-146.j,98.,-126.+159.j,.933,186.,4.4),
 Scene(188.-136.j,94.,-139.+177.j,.967,241.,3.9),
 Scene(178.-155.j,92.,-135.+185.j,.953,88.,1.),
 Scene(182.-146.j,97.,-137.+168.j,.988,None,1.7),
 Scene(187.-132.j,96.,-103.+179.j,.969,62.,-3.6),
 Scene(183.-145.j,92.,-115.+184.j,.983,48.,-2.4),
 Scene(184.-145.j,94.,-104.+167.j,.921,44.,-3.4),
 )
def sol(v,u,o,appears=1.):
 # Reuse the eyelid from the crossing light at the beginning of the film.
 z=o.sun(u)
 giggle=breath(u,1.352,1.643,2.068)
 blink=S(u,.799,.977)*(1.-S(u,1.094,1.298))
 grin=S(u,1.395,1.674)
 notice=S(u,.243,.64)*(1.-S(u,1.336,1.664))
 with v.at(*xy(z),o.radius/200.,-6.7*notice+2.11*grin):
  r=3.8+15.*S(u,-.37,1.667)-3.27*S(u,1.821,2.949)
  for i in range(12):
   a=turn(i*30.+r)
   f=(24.+12.*(i%2)+5.*sin(u*3.511+i*2.)+16.4*giggle)*appears
   v.line(*xy(a*229.),*xy(a*(229.+f)),R,11.2*appears,appears)
  v.dot(.0,.0,200.,R)
  if appears<.002:return
  if appears<.99999:v.c.saveLayerAlpha(None,round(255*appears))
  with v.at(-16.*notice,13.*notice-3.2*grin):
   for j in [-1,1]:
    m=(blink if j==-1 else .065*blink)+grin
    th.lid(v,j*74.,-16.+7.*m,m,41.,True,1.)
    for h0 in [-1,0,1]:
     b=j*116+h0*16.
     v.line(b+4,18-8*m,b-6,34-8*m,C,5,.91)
   w=29.+9.46*grin
   v.curve([(-w,23),(-22,56.+6.*grin,22,56.+6.*grin,w,23)],N,9.46)
  if appears<.99999:v.end()
def scarf(g,u):
 n=breath(u,.432,.805,1.279)
 r=breath(u,1.331,1.8,2.354)
 return Cloth(complex(145.+.21*g.yaw,160.)*turn(.404*g.roll),.326*g.roll-11.,
       -.24-.346*r,.12+.451*n,-.11-.39*r,.515*n-.52,.693,.657)
def cat(v,u,o):
 z=o.head(u)
 g=o.pose(u)
 with v.at(*xy(z),o.size):
  c=scarf(g,u)
  ink(v,shape((-116.,65.),(-116.,183.,-133.,304.,-146.,392.),
      (212.,397.),(185.,255.,131.,161.,119.,73.),()))
  tails(v,c)
  collar(v,c,.0j)
  knot(v,c)
  h=Head(g)
  h.show(v,8.13,False)
  for a,b,d,w in cheeks(h):stroke(v,a,b,d,w)
def cheeks(h):
 for a,b,d,w in h.whiskers():
  # The left whiskers turn away from the picture plane.
  s=.861+.055*sin(radians(h.q.yaw)) if a.real<0 else .943
  yield a,a+(b-a)*s,d*s+a*(1.-s),w
def ocean(v,t,y):
 v.box(-445.,y,896.,524.,U)
 for j in range(9):
  x=(j*373+609)%886-443.
  if x<237.:continue
  h=y+16.+139.*(j*.413%1.)
  r=13.+21.*sin(5.73*j)**2+4.6*cos(t*2.87+j)
  v.line(x-r,h,x+r,h,C,2.41,.63+.28*sin(3.78*j+t*2.97))
def sky(v,u,o,light=True):
 v.all(L)
 cloud(v,-156.+12.*u,-202.,253.,C)
 if o.horizon is not None:
  ocean(v,u,o.horizon)
  if o.horizon>48.:cloud(v,414.-6.*u,o.horizon-38.,151.,C)
 if light:sol(v,u,o)
 cat(v,u,o)

MAIN=Scene(193.-146.j,90.,-88.+157.j,.883,17.,-3.75)
def aperture(v,u,o=MAIN,light=True):
 with v.at(503.,522.):
  v.dot(.0,.0,399.,C)
  with v.at():
   v.disc(.0,.0,389.)
   sky(v,u,o,light)
  v.dot(.0,.0,419.,C,1.,3.31)
  for j,(a,t0,apex,end,size) in enumerate(((-37.,.799,1.039,1.401,31.),(173.6,1.379,1.623,2.19,24.))):
   w=breath(u,t0,apex,end)
   if w>.01:v.star(*xy(419.*turn(a)),size*w,C,1.,6.*w,1.22)
def day(v,u,o=MAIN):
 v.all(P)
 aperture(v,u,o)
 bright(v,u)
def bright(v,u):
 from graphics import heads
 v.sing('bright',1309.,368.,124.,N,'m700',1.178,0,4,how='rise',r=2.18,amplitude=.47)
 v.sing('bright',1382.,624.,252.,N,'m900',1.087,4,how='bloom',r=-4.71,amplitude=.56,lead=.176)
 g=S(u,1.541,1.872)
 if g>.01:heads(v,1621.,533.,139.*(.84+.16*g),R,-37.7,g,12.9,3)
