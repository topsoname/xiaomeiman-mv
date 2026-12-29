"""Finger cue in the sky. Rest pose in full-resolution pencil coordinates.
The sleeve sits on top of the arm. Keep the painted hand and articulate three
connected segments, with one outline around the moving elbow.
"""
from paper import *
from dataclasses import dataclass
from cmath import rect as polar
from bisect import bisect_right

CUE=174.82-173.39
A=433+396j
E=277+271j
W=175+187j
I=41.2+81.8j
INK=0xFF142442
SKIN=0xFFFDEDD9

def xy(z):return z.real,z.imag
def turn(a):return polar(1.,radians(a))
def stamp(a,b,c):return (*xy(a),*xy(b),*xy(c))
def keys(t,knots):
 # Cubic segments. Derivatives are in degrees/sec.
 if t<=knots[0][0]:return knots[0][1]
 if t>=knots[-1][0]:return knots[-1][1]
 k=bisect_right(knots,(t,1e5))-1
 p,x,v=knots[k]
 q,y,w=knots[k+1]
 s=(t-p)/(q-p)
 return lerp(x,y,sc(s))+(q-p)*s*(1-s)*(v*(1.-s)-w*s)
def lift(u):
 # Shoulder starts the sweep. A held check, then a small second impulse
 # to reach the petal. The wrist is last to come back to a stop.
 a=keys(u,((-.31,-9.,0),(.02,-7.,14.),(.44,1.1,0),(1.08,-3.05,0),
            (1.454,5.05,0),(1.78,-1.,-8.),(2.46,-6.2,0),(3.4,-4.4,0)))
 b=keys(u,((-.21,-24.,0),(.08,-21.,33.),(.56,-.1,0),(1.207,-9.7,0),
            (1.571,10.21,0),(1.91,-1.1,-15.),(2.66,-13.,0),(3.5,-6.,0)))
 c=keys(u,((-.08,-24.,0),(.16,-23.,16.5),(.62,-.81,0),(1.25,-11.1,0),
            (1.471,10.31,85.),(1.54,13.71,0),(1.82,2.3,-11.),(2.84,-16.,0),(3.51,-8.,0)))
 return a,b,c

@dataclass(frozen=True)
class Pose:
 a:float
 b:float
 c:float
 @property
 def elbow(self):return A+(E-A)*turn(self.a)
 @property
 def wrist(self):return self.elbow+(W-E)*turn(self.b)
 @property
 def tip(self):return self.wrist+(I-W)*turn(self.c)
def pose(u):return Pose(*lift(u))
def tip(u):return xy(pose(u).tip)

@lru_cache(None)
def armhole():
 # Leave the outer sleeve and the navy inner rim on the body layer.
 return shape((-7,-9),(422,-9),(418,298),(389,298),(374,312),
              (385,318),(394.5,332),(399.8,353,398.3,380,389,405),
              (356,385),(325,373),(-7,255),())
@lru_cache(None)
def inside():
 return shape((361.2,388),(360,334,366,319,384,314),
              (397,313,401,341,400,362),(399,390,387,427,367,418),
              (365,413,362,400,361.2,388),())
@lru_cache(None)
def exit_edge():
 return shape((-299,-300),(389,-300),(389,317),
              (392,322,393,326,394,331),(397.5,343,398.3,372,388.6,401),
              (384,418,375,440,372,447),(345,452),(-299,480),())
@lru_cache(None)
def hand():
 return shape((-7,-5),(231,-5),(225,115),(159.5,216),(-7,238),())
def sweep(v,p):
 el=p.elbow
 wr=p.wrist
 # Middle of each contour turns through half the bend at the elbow.
 upper=lambda z:A+turn(p.a)*(z-A)
 lower=lambda z:wr+turn(p.b)*(z-W)
 joint=lambda z:el+turn((p.a+p.b)*.5)*(z-E)
 knuckle=lambda z:wr+turn(p.c)*(z-W)
 n=turn((p.a+p.b)*.5)
 top=[xy(knuckle(183.+166.5j)),
       stamp(knuckle(209+187j),joint(300+250j)-n*(36+25.7j),joint(300+250j)),
       stamp(joint(300+250j)+n*(48+34.27j),upper(347+301j),upper(437+365j))]
 bot=[xy(knuckle(162.+205.3j)),
       stamp(knuckle(182+207j),lower(172+204j),lower(190+220j)),
       stamp(lower(212+239j),joint(259+291j)-n*(20+21j),joint(259+291j)),
       stamp(joint(259+291j)+n*(47+49.35j),upper(323+340j),upper(428+437j))]
 return top,bot
def draw(v,p):
 v.path(inside(),0xff162745)
 # The far side of the cuff is uncovered when the arm lowers.
 v.curve([(362,374),(361,338,363,318,379,310),(386,306,390,306,395,310),
          (395,317),(382,313,369,317,362,374),()],SKIN)
 v.curve([(362,374),(361,338,363,318,379,310),(386,306,390,306,395,310)],INK,3.48)
 v.curve([(367,343),(369,325,376,311,387,316),(398,321,401,360,389,403),()],INK)
 v.curve([(367,343),(369,325,376,311,387,316),(398,321,401,360,389,403)],INK,3.3)
 top,bot=sweep(v,p)
 with v.at():
  v.clipshape(exit_edge())
  base=shape(*top)
  base.lineTo(*bot[-1][-2:])
  for j,b in reversed(list(enumerate(bot[1:]))):
   base.cubicTo(*b[2:4],*b[:2],*bot[j][-2:])
  base.close()
  v.path(base,SKIN)
  v.curve(top,INK,4.39)
  v.curve(bot,INK,5.72)
 with v.at(*xy(p.wrist),1.,p.c):
  v.c.translate(-W.real,-W.imag)
  edge=sk.Paint(AntiAlias=True,ColorFilter=sk.ColorFilters.Blend(INK,sk.BlendMode.kSrcIn))
  # Recede the covered edge of the ink by four units. Two coincident
  # antialiased mattes leave a dark diagonal across the inside of the wrist.
  with v.at(-4.,0):
   v.clipshape(hand())
   v.c.drawImage(imagefile('aeronaut'),4.,1.05,sampler('best'),edge)
  v.clipshape(hand())
  v.c.drawImage(imagefile('aeronaut'),0,0,sampler('best'))
