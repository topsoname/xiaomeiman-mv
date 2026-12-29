"""An exercise in drawing the same face across the turn.
Landmarks are in the skull's unrolled x, y plane. The drawing is constructed
for that exposure from scratch. It is independent of the front and profile
bitmaps. All coordinates follow the head, except the wind and the flower.
"""
from celstage import *
from functools import lru_cache
ANGLES=(0,22,44,65,86,108,126,145)
P=NAVY
B=0xfffef2e2
G=0xfffffaed
E=0xfffb583c
@lru_cache(None)
def function(through):
 return K(*[z for a,x in zip(ANGLES,through) for z in (a,x)])
def eye(v,left,x,y,h,w,iris,glance,f=1):
 if w<.085 or h<.078:return
 # Positive x reversal for the far eye keeps the thickest ink at the outside.
 with v.at(x,y,w*(1 if left else -1),-2 if left else 4,h):
  v.curve([(-29,-27),(-17,-42,11,-43,26,-29),(8,-38,-13,-36,-25,-24),()],P)
  v.curve([(-23,-20),(-13,-31,13,-30,18,-21),(-1,-29,-11,-26,-23,-20),()],P)
  lines=[(-23,7),(-23,-16,-5,-25,10,-19),(18,-17,21,-7,24,2),(10,14,-6,19,-21,14),()]
  win=shape(*lines)
  v.path(win,G)
  with v.at():
   v.clipshape(win)
   with v.at(glance,1,iris,6,1.0):
    v.oval(0,0,31,40,P)
    v.oval(2,3,16,32,SOLES)
    v.oval(-1,-9,8.6,9.2,G)
    v.dot(7,1,2.13,G)
    v.oval(1,12,12.6,6.8,B)
  v.curve([(-31,10),(-17,7,-30,-9,-9,-19),(2,-24,14,-20,21,-11),
           (12,-17,0,-17,-10,-10),(-18,-3,-18,9,-20,13),(-22,15,-27,14,-29,13),
           (-25,12),()],P)
  v.curve([(-23,-2),(-27,1,-31,-1,-34,-5),(-30,3,-25,5,-20,3),()],P)
  v.curve([(-19,-9),(-23,-7,-27,-9,-29,-13),(-28,-7,-22,-5,-19,-5),()],P)
  v.curve([(-13,-15),(-17,-14,-19,-17,-21,-21),(-20,-14,-19,-12,-16,-12),()],P)
  v.curve([(-13,16),(-3,17,13,12,25,5),(14,14,-5,18,-13,16),()],P)
  for j in (0,1):
   v.line(-22+j*4,15,-25+j*4,17+j,P,1.15)
 # Small hatching follows the plane below the eye rather than the pupil.
 if f>.01:
  with v.at(x-2,y+29,min(1.,w),0,1.):
   for i in (-1,0,1):v.line(-3.8+9*i,3.8,2.9+9*i,-4.7,E,2.25)
def smile(v,x,y,w,a):
 # The upper edge pitches up at the corner nearest the camera.
 with v.at(x,y,w,.9-.162*a,1.):
  edge=shape((-28,-12),(-25,-17,15,-20,27,-15),
             (28,-3,21,19,7,20),(-5,22,-24,3,-28,-12),())
  v.path(edge,P)
  with v.at():
   v.clipshape(edge)
   v.curve([(-26,-12),(-12,-18,17,-18,23,-15),(18,-12,15,-11,-4,-11),(-17,-10,-24,-7,-26,-12),()],G)
   v.curve([(-23,5),(-14,-7,18,-14,25,-2),(29,21,4,27,0,20),()],E)
  v.path(edge,P,1.9)
def features(v,angle,hair=False):
 a=abs(angle)
 def q(*keys):return function(keys)(a)
 ex=q(-41,-25,12,58,101,125,130,116)
 ey=q(20,20,15,8,1,-2,-2,-1)
 fx=q(41,60,85,116,135,155,154,154)
 fy=q(20,19,11,4,0,0,0,0)
 nose=q(1,34,69,105,134,138,132,115)
 ny=q(49,47,42,34,24,20,18,17)
 edge=q(102,96,104,119,131,127,114,99)
 mouth=q(-1,28,59,86,116,125,123,108)
 my=q(85,82,77,71,64,57,55,52)
 chin=q(1,27,59,86,111,118,113,98)
 cy=q(136,136,132,127,117,108,100,88)
 ear=q(-91,-78,-64,-45,-13,32,66,91)
 top=q(-84,-69,-50,-21,8,49,78,95)
 root=q(-98,-91,-73,-49,-18,20,52,88)
 # Profile turn pushes the bridge and the nose into the silhouette.
 lift=S(a,47,76)
 bridge=lerp(edge-1,nose-14,lift)
 lip=lerp(edge-1,nose-6,lift)
 contour=shape((ear,58),(ear-9,32,root,-47,top,-65),
    (top+7,-94,bridge-12,-116,bridge-3,-48),
    (bridge+4,-30,bridge+2,ny-11,bridge+4*lift,ny-7),
    (bridge+4*lift,ny-4,lerp(edge,nose+2,lift),ny-2,lerp(edge,nose,lift),ny+1),
    (lerp(edge,nose,lift),ny+5,lip+1,ny+13,lip,my-18),
    (lip-lift,my-14,lip+lift*2,my-12,lip+lift*2,my-9),
    (lip+lift,my+3,lip-2-2*lift,my+8,lip-6+2*lift,my+14),
    (lerp(lip-19,lip-8,lift),lerp(my+36,my+24,lift),lerp(chin+31,chin+14,lift),cy-9,chin+6,cy-2),
    (chin,cy+1,chin-9,cy,chin-14,cy-2),
    (chin-52,cy-11,ear+7,85,ear,58),())
 v.path(contour,B)
 v.path(contour,P,3.25)
 with v.at():
  v.clipshape(contour)
  # A short stroke becomes part of the silhouette at the profile.
  with v.at(nose,ny,1.-S(a,60,73),-13,1.):
   v.curve([(-5,-10),(-6,-3,3,-1,1,0),(-1,-5,-5,-8,-5,-10),()],P)
   v.curve([(0,2),(4,6,1,11,0,12),(-.3,9,-2,6,0,2),()],P)
  eye(v,True,ex,ey,.9+.1*S(a,51,80)-.27*S(a,95,139),q(1.,1.,1.,.93,.7,.50,0.,0.),q(.99,.98,.79,.81,.66,.49,.36,.36),q(2,4,4,6,8,8,9,10))
  eye(v,False,fx,fy,.9-.16*S(a,36,65),q(1.,.88,.63,.05,0.,0.,0.,0.),.95,q(-2,2,4,7,11,12,12,12))
  smile(v,mouth,my,q(1.,1.,.912,.66,.50,.27,0.,0.),a)
 if hair:
  bangs(v,a,ear,top,ey,ex,edge,angle)
 else:
  v.oval(ear-5,49,48,54,B);v.oval(ear-5,49,48,54,P,3)
 return ear
def back(v,a,t):
 # Wind sweeps left in the first quarter-turn, right as her head catches up.
 # We draw the two banks independently, using the same exposed parting.
 b=abs(a)
 flow=tanh1((t-1.33)*20.4)
 bias=-sin(radians(a))
 centre=bias*25.
 side=1. if a>0 else -1.
 v.oval(centre-10*sin(radians(a)),-13,260,265,P)
 # Dark nape against the neck, split into curls below the ear.
 cx=centre*2.3
 with v.at(cx,24+20*S(abs(a),110,151),.72+.25*S(abs(a),110,151),-5*flow,1.):
  v.curve([(-84,11),(-142,150,-38,83,-19,103),(-35,89,-50,98,-64,67),
   (-26,101,34,116,69,88),(39,98,27,73,31,54),(78,117,102,62,117,67),
   (95,57,68,16,87,-37),()],P)
 crown=30*sin(radians(a-18))
 with v.at(crown,-118):
  h=2.95*sin(t*15)
  v.curve([(-16,16),(-23,-36,-72,-40,-95,-10),(-76,-46,-18,-43,-9,16),()],P)
  v.curve([(-28,7),(-43,-50,28,-63,54,h-18),(20,-60,-36,-48,-21,11),()],P)
 # Two separate fans. The one in front of the face withdraws at the profile.
 for side in (-1,1):
  near=side*a<=0
  retract=S(b,36,72)*(1.-S(b,99,160)) if not near else 0.
  span=(1.-.87*retract)*(.843+.173*side*flow*S(b,36,68)+.056*sin(t*9.1+side)+.221*side*(1.-S(b,36,64)))
  reach=1.-retract*.39
  with v.at(centre*reach,0,side,side*2.1*flow,1):
   with v.at(-74*retract,-7,.945+.02*span,0,reach):
    v.curve([(-5,-121),(70,-167,128,-64,139,-14),(150,60,183,91,109,131),
     (139,102,124,87,113,69),(115,126,48,165,40,125),(-3,-88),()],P)
    v.curve([(2,-124),(164,-120,127,69,190,35),(122,63,164,-84,2,-124),()],P)
    v.curve([(101,-55),(166,39,206,54,177,113),(190,42,144,45,101,-55),()],P)
   if retract<.903:
    with v.at(60.-40*retract,-31*retract,span,0,1.-retract*.72):
     wave=19.*sin(t*11.93+side*.77)
     v.curve([(-31,-102),(40,-117,52,-44,112,-61+wave),
           (150,-71+wave,178,-77+wave,203,-43+wave),(173,-68+wave,155,-68+wave,114,-49+wave),
           (38,-24,25,-91,-31,-102),()],P)
     v.curve([(-2,-85),(66,-63,51,41,150,7+wave),
           (191,-9+wave,203,24+wave,181,49+wave),
           (202,12+wave,172,17+wave,149,28+wave),(77,62,48,33,-2,-85),()],P)
     v.curve([(3,-46),(72,-15,66,40,133,53+wave),(195,67+wave,174,111+wave,135,101+wave),
           (176,106+wave,154,70+wave,111,70+wave),(27,75,-2,2,3,-46),()],P)
     v.curve([(-2,-69),(34,51,79,39,102,92+wave),(120,134+wave,73,136+wave,62,120+wave),
           (91,124+wave,96,94+wave,65,82+wave),(-5,52,-11,15,-2,-69),()],P)
     v.curve([(5,-18),(30,80,67,140,13,141+wave*.54),(43,121,-14,123,-12,49),()],P)
     v.curve([(8,-92),(69,-82,71,-9+wave,151,-1+wave),(78,10+wave,55,-65,8,-92),()],P)
     v.curve([(-41,-86),(56,-159,76,-34,156,-79+wave), (72,-44,33,-141,-41,-86),()],P)
     v.curve([(34,-46),(105,28,155,6+wave,137,85+wave),
          (145,55+wave,144,24+wave,90,17),(52,11,42,-19,34,-46),()],P)
     v.curve([(12,-55),(31,-11,35,43,87,61+wave*.8),(31,50,30,1,12,-55),()],B)
     v.curve([(-11,-83),(46,-168,135,-72,79,-41+wave*.45), (127,-76,52,-159,-11,-83),()],P)
     v.curve([(17,-77),(54,-32,57,-26,91,-9+wave*.65),(47,-20,38,-47,17,-77),()],B)
     v.curve([(-25,-60),(-66,0,102,134+wave,5,142), (95,113+wave,-62,18,-25,-60),()],P)
     v.curve([(9,12),(34,67,77,56,73,117+wave*.54), (64,64,22,72,9,12),()],B)
     v.curve([(-5,34),(19,101,44,77,43,114+wave*.4),(32,91,-4,89,-5,34),()],B)
def bangs(v,a,ear,top,ey,ex,edge,angle):
 def q(*keys):return function(keys)(a)
 # Near ear, rim and concha.
 with v.at(ear-1,49,q(.6,.9,1.,1.,1.,.81,.5,.05),-17,1):
  v.curve([(17,-18),(-1,-43,-31,-32,-24,-4),
       (-21,15,-2,33,19,16),(21,1),(17,-18)],B)
  v.curve([(17,-18),(-1,-43,-31,-32,-24,-4),
       (-21,15,-2,33,19,16)],P,3.25)
  v.curve([(-15,-4),(-16,-24,5,-27,8,-4),(3,-12,-9,-23,-15,-4),()],P)
  v.curve([(5,-7),(-4,-8,-3,9,5,5),(-3,16,-12,-6,5,-7),()],P)
 # Scalp and fringe. The fringe rotates with the skull.
 p=q(-24,-21,13,37,59,81,91,94)
 with v.at(p,-94,q(.98,1.,.88,.76,.573,.437,.351,.26),0,q(1.,1.,.971,.911,.823,.796,.75,.74)):
  v.curve([(-28,-8),(16,-59,114,-24,149,57),
   (135,26,106,10,88,6),(128,36,116,72,156,83),
   (102,91,112,34,53,18),(66,34,106,70,88,101),
   (99,49,14,34,-28,-8),()],P)
  v.curve([(-23,-12),(41,-6,118,79,69,108),
     (91,82,45,62,14,40),(23,63,40,77,59,89),
     (18,86,-26,54,-23,-12),()],P)
  v.curve([(-11,-4),(-23,36,-2,63,11,95),(-39,52,-18,17,-50,58),
     (-41,17,-66,-20,-11,-4),()],P)
  v.curve([(-46,38),(-36,64,-47,66,-15,105),(-32,88,-49,78,-46,38),()],P)
  v.curve([(-14,-17),(-11,7,18,19,36,21),(13,19,-14,10,-14,-17),()],G)
  v.curve([(-8,-2),(4,19,36,40,48,66),(29,44,-5,22,-8,-2),()],B)
  v.curve([(-25,10),(-32,29,-23,56,-13,63),(-22,50,-31,45,-25,10),()],B)
 # A bank of hair in front of the ear, with fine stray strokes.
 f=q(.741,.842,.866,1.,1.247,1.08,.83,.72)
 with v.at(ear-1,42,f,0,1):
  v.curve([(-36,-92),(-4,-123,51,-157,76,-121),
     (39,-124,17,-104,22,-82),(33,-65,19,-52,40,-36),
     (13,-48,22,-66,13,-75),(7,-23,30,-34,25,9),
     (19,33,9,39,31,61),(7,49,12,32,16,4),
     (8,-18,-31,-38,-32,-1),(-43,-58),()],P)
  v.curve([(10,-71),(12,2,79,16,64,49),
     (67,18,10,21,10,-71),()],P)
  v.curve([(-8,-96),(-57,-4,47,-9,62,6), (39,-4,-43,-8,-8,-96),()],P)
  v.curve([(5,-87),(-18,-54,13,-37,12,-12), (6,-35,-20,-56,5,-87),()],G)
  v.curve([(-16,-93),(-25,-58,-31,-22,-65,-8),(-33,-36,-38,-36,-16,-93),()],B)
 # The cheek is occluded by the near locks as the nape comes into view.
 if a>94.:
  r=S(a,96,155)
  with v.at(ear,4,1.,0,1.):
   v.curve([(-102,-116),(112*r,-178,75*r,32,40*r,-6),
        (21+54*r,34,24+56*r,75,-9+38*r,109),
        (40*r,74,-23,61,-113,104),()],P)
def tanh1(x):return float(np.tanh(x))
def draw(v,s,a,hair):
 sign=-1 if a<0 else 1
 if hair:back(v,a,s.t)
 with v.at(0,0,sign,0,1):
  if abs(a)<116.:features(v,a,hair)
 if abs(a)>=116 and hair:
  # The high and low tips slip past the silhouette at different moments.
  b=abs(a)
  flow=tanh1((s.t-1.327)*24)
  r=S(b,106,144)
  sign=1 if a>=0 else -1
  with v.at(0,0,sign,0,1):
   v.curve([(-31,-119),(78,-158,124,-74,122,-28),
       (139,9,159,79,102+12*r,108),(124,74,76,85,59,120),
       (-36,156,-50,114,-74,133),(-133,32,-113,-58,-31,-119),()],P)
   if b<129.:
    v.curve([(4,-82),(113,-109,97,64,147,90),
       (132,75,126,74,118,64),(131,94,113,107,94,115),
       (107,90,40,24,4,-82),()],P)
  with v.at(0,3,1,13*flow,1):
   v.curve([(-43,-125),(-16,-69,5,-98,46,-62),(2,-88,-17,-65,-43,-125),()],G)
   v.curve([(-38,-81),(-149,-24,-46,51,-105,97),(-61,59,-125,-51,-38,-81),()],G)
   v.curve([(15,3),(68,71,48,103,98,104),(35,103,61,84,15,3),()],G)
   v.curve([(-79,70),(-47,128,0,116,1,128),(-5,111,-47,117,-79,70),()],G)
 if hair and -54<a<161:
  rad=33*(1.-S(a,134,158))*S(a,-54,-42)
  asp=.74+.26*abs(cos(radians(a-40)))
  x=-108.*cos(radians(a))+20*sin(radians(a))
  y=-49+22*sin(radians(a))**2
  with v.at(x,y,asp,-7,1.):v.flower(0,0,rad,E,G,-7+3*sin(s.t*14))
