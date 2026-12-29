"""The cat rests against the moon. The bob follows the original pendulum;
the forepaw, planted cheek and lower belly are never moved by the breath.
"""
from paper import *
from relay import pool,tint
from nightquay import wall
from indicate import xy
from acting_body import hinge,ramp,bell
from oa_breach import pump
import cradlemotion as c,moonpaw as paw,moonwake as dream,eyedream as dew
import motion,dawneye as dawn
START=151.625
NOTE=153.0082
DUSK=0xff254387
APRICOT=0xfffa9355
BELLY=0xffffe29b
PEARL=0xffa7d0ff
def envelope(t):
 return S(t,151.851,152.311)*(1.-S(t,153.558,153.732))
def sound(t):
 return pump(t,NOTE-.259,NOTE+.054,NOTE+.511)
def swell(t):
 # Preserve the underlying slow loop. Center this one exhale on the
 # measured purr, without driving the torso at audio frequency.
 natural=-8.2*sin(.364*tau*t-.121)-1.25*sin(.728*tau*t+1.81)
 wanted=4.7-14.7*S(t,152.334,152.844)+15.8*S(t,152.875,153.426)-5.8*S(t,153.45,153.714)
 blend=S(t,151.892,152.266)*(1.-S(t,153.765,153.964))
 return (natural-wanted)*blend/12.77
def stir(t):
 return -.201*pump(t,152.785,152.926,153.01)+.756*pump(t,152.931,153.033,153.209)-.15*pump(t,153.089,153.229,153.526)
def bind(r):
 motion._bind(r,'mooncat')
 motion.perform(r,'mooncat')
 # Weight goes down through the planted shoulder. The scarf ends and
 # second ear react more slowly than the little rise behind the knot.
 ribs=r.patch((635,37,1402,729),10)
 x,y=ribs.x,ribs.y
 b=ramp(699,266,y)*ramp(669,807,x)*ramp(1369,1167,x)
 ribs.pose(swell,.0142*(x-854)*b,-12.77*b)
 loose=ramp(442,170,y)*ramp(648,785,x)*ramp(1171,1067,x)
 ribs.pose(lambda t:swell(t-.067),4.81*loose,-5.83*loose)
 ear=r.patch((352,153,671,529),6)
 mask=ramp(397,221,ear.y)*ramp(369,438,ear.x)*ramp(641,556,ear.x)
 hinge(ear,481.,380.,mask,6.371,stir)
 face=r.patch((283,401,731,734),7)
 x,y=face.x,face.y
 mouth=bell(x,y,558.,622.,97.,73.)
 grin=bell(x,y,512.,571.,201.,143.)
 face.pose(lambda t:sound(t-.035),(.063*(x-551.)-.83)*mouth,
     -2.68*grin-3.9*mouth*ramp(0.,36.,np.abs(x-554.)+.37*(y-611.)))
 tail=r.patch((784,710,1284,959),8)
 curled=ramp(1166,869,tail.x)*ramp(730,807,tail.y)
 tail.pose(lambda t:pump(t,153.06,153.427,153.851),-6.83*curled,-8.15*curled)
@lru_cache(1)
def kit():
 return motion._Rig('mooncat',bind)
def hush(v,hub,r):
 a=envelope(v.t)
 if a<.001:return
 # Light on the sky also warms the paper just outside the crescent.
 with v.at(*xy(hub),r/371.):
  pool(v,3.,56.,554.,492.,0xff688bd9,.187*a)
  pool(v,2.,239.,506.,306.,0xffffdc96,.191*a)
  pool(v,3.,313.,318.,173.,0xffffa757,.134*a)
def cradle(v,m,h,r,u):
 a=envelope(v.t)
 if a<.002:return
 w=sound(v.t)
 hole,rad=dream.shape_at(u,m,h,r)
 with v.at():
  v.disc(*xy(h),r-.53)
  v.disc(*xy(hole),rad+.44,True)
  with v.at(*xy(h),r/371.,m.roll):
   wall(v,-376.,-216.,376.,377.,[tint(0xfffff3d2,.731*a),tint(0xffffe3a5,.574*a),
     tint(0xffffd581,.089*a),tint(0xfffe9b56,.529*a)],[0.,.46,.722,1.])
   pool(v,-61.,157.,216.,138.,0xfffff4cd,(.136+.163*w)*a)
   # Narrow reflected light on the round lower edge; its weight follows
   # the swinging star. Leave broad areas of the paper unmarked.
   v.arc(0.,0.,361.,77.-degrees(c.star_at(u)[1])*.61,44.,C,2.5,.434*a)
   v.arc(0.,0.,361.,128.-degrees(c.star_at(u)[1])*.61,8.9,C,2.1,.327*a)
   # The cheek and tucked paws carry more weight than the trailing tip.
   with v.at(*xy(c.CAT),c.SCALE,6.):
    v.c.translate(*xy(-c.BASE))
    k=a*S(u,.424,.61)
    pool(v,659.,722.,476.,156.,0xffde6046,.247*k)
    pool(v,1004.,751.,364.,152.,0xffc85d45,.184*k)
    v.curve([(263.,674.),(281.,777.,351.,817.,438.,817.),
             (544.,817.,581.,788.,641.,780.),(729.,761.,798.,718.,837.,716.),
             (906.,718.,996.,760.,1121.,725.),(1207.,694.,1253.,659.,1290.,569.),
             (1120.,564.,828.,636.,755.,614.),(534.,606.,373.,580.,263.,674.),()],
             0xffe57644,a=.315*k)
    j=pump(v.t,153.06,153.427,153.851)
    q=sin(.386*tau*v.t-1.87)
    with v.at(-5.9*j-5.*q,-6.4*j+3.4*q):
     v.curve([(838.,802.),(861.,892.,1005.,927.,1171.,828.),(1241.,786.,1332.,670.,1351.,571.),
              (1235.,729.,966.,825.,838.,802.),()],0xffe47b42,a=.267*k)
def glimmer(v,z,a,r):
 t=v.t
 if not 152.035<t<154.997:return
 q=S(t,152.042,152.367)*(1.-S(t,154.388,154.997))
 p=.69+.201*sound(t-.136)+.181*pump(t,153.655,153.928,154.212)
 pool(v,*xy(z),2.34*r,2.38*r,P,.326*p*q)
 pool(v,*xy(z),1.437*r,1.439*r,0xffffdfa5,.211*p*q)
def early(v,t):
 a=S(t,154.315,154.979)*(1.-S(t,155.554,155.87))
 if a<.001:return
 x,y,z=dawn.camera(t)
 with v.at(x,y,-z,0.,z):
  wall(v,-867.,-627.,880.,628.,[tint(0xff7499e7,.562*a),tint(0xffdeedfe,.189*a),
    tint(0xffffe1ba,.361*a)],[0.,.517,1.])
  # Daylight reaches the cheek before the reflected boat appears.
  pool(v,244.,299.,247.,152.,0xffffd6b2,.487*a)
  pool(v,231.,267.,135.,79.,0xffff9172,.226*a)
  pool(v,-274.,226.,194.,108.,0xffffdaae,.244*a)
def install():
 if getattr(dream,'_oa_cradle',False):return
 dream._oa_cradle=True
 paint=motion.draw_cel
 def act(v,name,img,w,h,p,sampling,mirrored=False):
  if name!='mooncat' or not START<v.t<153.905:return paint(v,name,img,w,h,p,sampling,mirrored)
  kit().render(v.c,v.t,img,w,h,p,sampling,mirrored)
  return True
 motion.draw_cel=act
 backdrop=dream.sky;rest=dream.printkit;bob=paw.lantern
 def sky(v,u,h,r):
  backdrop(v,u,h,r)
  if START<v.t<153.746:hush(v,h,r)
 def settled(v,m,h,r,u):
  if START<v.t<153.746:cradle(v,m,h,r,u)
  if START<v.t<152.046:
   g=S(v.t,151.865,152.046)
   if g>.001:
    v.c.saveLayerAlpha(None,round(g*255.))
    rest(v,m,h,r,u);v.end()
   return
  return rest(v,m,h,r,u)
 def lantern(v,bead,a,r=45.):
  glimmer(v,bead,a,r);bob(v,bead,a,r)
 dream.sky=sky
 dream.printkit=settled
 paw.lantern=lantern
 old=dew.amber;lashes=dawn.actor
 def amber(v,m,u,t):
  if not 153.717<v.t<153.907:return old(v,m,u,t)
  a=1.-S(t,153.717,153.858)
  if a>.001:
   v.c.saveLayerAlpha(None,round(255.*a))
   old(v,m,u,t);v.end()
 def eye(v,t,d,inside=None):
  if 154.309<v.t<155.881:early(v,v.t)
  return lashes(v,t,d,inside)
 dew.amber=amber
 dawn.actor=eye
