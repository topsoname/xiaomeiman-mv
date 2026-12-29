"""One sketched-in kitten across the opening camera, the passing storm,
the two thoughts and the paper sail. Positions in this file are measured
in deck coordinates. The sleeves of the scarf follow the collar after a turn.
"""
from hankie import *
from curiosity import close

def kerchief(g,w,b,angle=0.,short=1.):
 a=.31*g.roll+angle
 knot_at=complex(130.+.467*g.yaw,154.5+2.12*g.lift)*turn(a)
 return Cloth(knot_at,a-4.5,w,.29*b+.14*w,.42*b+.41*w,.50*b,.682,.674*short,band=.805)

@dataclass(frozen=True)
class Bust:
 pose:Look
 center:complex=-46j
 size:float=.674
 breeze:float=.0
 slip:float=.0
 angle:float=.0
 short:float=1.
 pen:float=8.85
 @cached_property
 def head(self):return Head(self.pose)
 def ear_tips(self):
  # Sample the top third of both cubic outlines. Choose the support
  # point in world y, including independent ear turns and head roll.
  for s in (-1,1):
   p=self.head.ears(s).controls(PINNA)
   k=complex(*p[0])
   points=[]
   for row in p[1:4]:
    d=tuple(map(lambda i:complex(*row[i:i+2]),[0,2,4]))
    points.extend(cubic((k,)+d,21))
    k=d[2]
   yield self.center+min(points,key=lambda a:a.imag)*self.size
 def back(self,v,drift=.0):
  m=self.center
  # A single unbroken chest. All inner strokes terminate under the
  # jaw or beyond the rail, even when a breeze tips the head.
  p=shape((m.real-78.,m.imag+65.),(m.real-118.,m.imag+120.,-116.+drift,169.,-122.+drift,286.),
     (136.+drift,286.),(136.+drift,128.,m.real+113.,m.imag+147.,m.real+71.,m.imag+60.),())
  ink(v,p,FUR,self.pen*self.size)
  for s in (-1,1):
   x=s*64.+drift
   y=143.+.041*m.imag
   v.curve([(x-3.*s,y),(x+5.*s,y+15.,x+4.*s,222.,x+11.*s,243.),
           (x-3.*s,216.,x-8.*s,y+29.,x-3.*s,y)],INK)
 def ribbons(self,v):
  with v.at(*xy(self.center),self.size):
   tails(v,kerchief(self.pose,self.breeze,self.slip,self.angle,self.short))
 def face(self,v,stream=True):
  with v.at(*xy(self.center),self.size):
   c=kerchief(self.pose,self.breeze,self.slip,self.angle,self.short)
   if stream:tails(v,c)
   collar(v,c,.0j,1.019)
   knot(v,c)
   self.head.show(v,self.pen)
 def draw(self,v):
  self.back(v)
  self.face(v)

def sailor(u,act):
 glance=S(u,.155,.276)-.52*S(u,.474,.636)+.34*S(u,1.018,1.14)
 cope=breath(u,-.229,-.082,.13)
 pull=breath(u,.313,.589,.951)
 calm=S(u,1.056,1.553)
 v=1.-max(act.blink,act.smile)
 yaw=4.6-21.4*S(u,.214,.436)+9.7*S(u,.56,.778)-7.2*calm
 aim=complex(.157-.89*glance,-.38+.76*S(u,.45,.612)-.54*S(u,1.006,1.118))
 g=Look(yaw, -4.3-5.*S(u,-.217,.047)+13.2*S(u,.52,.749)-8.*calm,
   -.87+1.88*cope-1.71*pull,v,v,aim,.259*act.smile,act.ear*3.3,act.ear*1.84,
   .91+.09*calm,calm,.351,.0)
 return Bust(g,complex(2.3-.41-5.*pull,-42.8+4.51*cope-1.14*calm),.66,
             -.31+.257*sin(3.86*u),.36*sin(3.44*u+.39),2.6,.816,9.92)

def dawn(u):
 # The ear nearest the shutter hears it first. A tiny held glance
 # at the red button makes the last shot in the film a recollection.
 concentrate=S(u,.766,.879)-S(u,1.402,1.59)
 turnhead=S(u,.839,1.214)-S(u,1.443,1.79)
 hear=breath(u,.598,.758,1.041)
 stretch=breath(u,.28,.72,1.21)
 press=breath(u,1.361,1.526,1.901)
 shut=close(u,.243,.073,.058,.131)
 delighted=S(u,1.456,1.664)
 iris=1.-max(shut,delighted)
 yaw=6.5-3.46*S(u,.491,.735)-28.5*turnhead
 g=Look(yaw, -.3+10.4*turnhead-3.*delighted,
    2.1-8.81*turnhead+.47*hear-1.34*delighted,
    iris,iris,complex(.137-1.02*concentrate,-.095+.85*concentrate),.449*delighted,
    5.56*hear-3.12*press,2.29*hear-2.19*press,.965,delighted,.23)
 return Bust(g,complex(-8.4*turnhead,-41.6-2.82*stretch+4.*press),.662,
          -.4+.58*press,.42*stretch-.21*hear,2.41,.804,9.86)
