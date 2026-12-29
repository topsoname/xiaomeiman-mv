"""Let the underside of the cloud borrow the light from the stationary
sun. Group its paint before clipping, so no dark hairline can open
between the reflected gold and the emerging flash.
"""
from paper import S, sk, pm, WH, P, N, D, mix, sin, event
from indicate import turn
from relay import pool,tint
from nightquay import wall
import weather, thunderhead as th, wx_storm as storm

EARLY,LATE=30.060,32.449
DIP=th.K(30.882,403.,31.002,406.,31.09,425.,31.145,444.,31.234,495.,
    31.308,540.,31.383,565.,31.455,572.,31.553,578.)
BOUNDS=sk.Rect.MakeLTRB(-364.,-278.,364.,166.)

def travel(t):
 pose=weather.path(t)
 if 30.992<t<31.544:
  # Ease through the closed eyelids, then give the lower edge a little
  # more time to settle. Keep the last plunge and the thunder cue intact.
  w=S(t,30.992,31.107)*(1.-S(t,31.432,31.544))
  pose=pose.copy()
  pose[1]+=(DIP(t)-th.COVER(t))*w
 return pose

def reflection(v,edge,pose,t,level):
 x,y,k,a,h=pose
 z=(th.SUN-complex(x,y))*turn(-a)
 u,b=z.real/k,z.imag/h
 r,s=th.RADIUS/k,th.RADIUS/h
 # In cloud space the sun projects as an ellipse. Only the arc directly
 # in front of that disk should light up as the two first make contact.
 pool(v,u,97.,1.33*r,87.,storm.HONEY,.275*level)
 pool(v,u,103.,.899*r,49.,storm.WARM,.128*level)
 lift=5.51*(.905+.069*S(t,31.2,31.445))
 with v.at(.0,-lift):
  v.clipshape(edge,True)
  with v.at(u,b+lift,r,.0,s):
   g=.866*level
   brush=sk.Paint(pm(WH))
   brush.setShader(sk.GradientShader.MakeRadial((0.,0.),1.398,[
       tint(P,g),tint(P,.948*g),tint(P,.719*g),tint(P,.069*g),tint(P,.0)],
       [.0,.553,.668,.831,1.]))
   v.c.drawCircle(.0,.0,1.398,brush)

def body(v,t,pose,edge):
 # The existing cool plate and scallops. The same exterior coverage
 # applies to all layers once, including the much brighter lower rim.
 with v.at():
  v.clipshape(edge)
  v.c.saveLayer(BOUNDS,None)
  v.c.drawRect(BOUNDS,pm(N))
  hi=mix(storm.DUST,storm.SEAGLASS,.169)
  wall(v,-359.,-238.,359.,128.,
    [tint(hi,.983),tint(storm.DUST,.584),tint(N,.0),tint(D,.62)],
    [.0,.339,.768,1.])
  with v.at(3.27,9.61,.989,0.,.982):
   v.path(edge,N)
   v.clipshape(edge)
   wall(v,-386.,-232.,386.,153.,
      [storm.LAPIS,tint(N,.19),tint(D,.701)],[.0,.46,1.])
   storm.scallops(v,t,1.)
  # Transfer the glint into the original lightning cue at the midpoint.
  q=1.-S(t,31.504,31.726)
  warm=(1.-q)*(1.-S(t,31.943,32.402))
  if warm>.0:
   flash=event(t,31.579,.436)
   center=19.*sin(t*5.)
   radius=193.-94.*S(t,31.068,31.717)+48.*flash
   pool(v,center,112.,radius*1.69,126.,storm.HONEY,(.233+.167*flash)*warm)
   with v.at(.0,-4.73*(1.+.6*flash)):
    v.clipshape(edge,True)
    pool(v,center,110.,radius*1.92,83.,P,.908*warm)
  direct=q*S(t,30.087,30.217)
  if direct>.001:reflection(v,edge,pose,t,direct)
  v.end()

def reveal(v,t,pose,edge):
 # Antialiasing changes by about one pixel. Use a premultiplied dissolve
 # only on entry and exit to avoid switching a whole outline in one frame.
 m=round(255.*S(t,EARLY,30.198)*(1.-S(t,32.242,LATE)))
 if m==255:return body(v,t,pose,edge)
 if m==0:
  v.path(edge,N)
  return storm.dye(v,edge,t)
 with v.at():
  v.c.saveLayer(BOUNDS,None)
  v.c.saveLayerAlpha(BOUNDS,255-m)
  v.path(edge,N)
  storm.dye(v,edge,t)
  v.end()
  v.c.saveLayer(BOUNDS,sk.Paint(Alphaf=m/255.,BlendMode=sk.BlendMode.kPlus))
  body(v,t,pose,edge)
  v.end()
  v.end()

def shadow(v,t,pose,edge):
 # A soft penumbra sits behind the two firmer painted bands.
 h=S(t,30.106,30.227)*(1.-S(t,31.331,31.581))
 if h>.001:
  with v.at():
   v.disc(th.SUN.real,th.SUN.imag,th.RADIUS-.58)
   with v.at(*pose):
    for offset,alpha in ((22.,.041),(18.,.053),(14.,.057)):
     with v.at(.0,offset):v.path(edge,0xff972657,.0,alpha*h)
 storm.cast(v,t,pose,edge)

def install():
 if getattr(storm,'_noon11_front',False):return
 storm._noon11_front=True
 before=weather.maincloud
 def cloud(v,t):
  if not EARLY<t<LATE:return before(v,t)
  pose=travel(t)
  edge=weather.silhouette(t)
  shadow(v,t,pose,edge)
  with v.at(*pose):
   storm.lightning(v,t)
   th.gilt(v,t,edge)
   reveal(v,t,pose,edge)
   weather.cloudface(v,t)
   storm.blush(v,t)
 weather.maincloud=cloud
