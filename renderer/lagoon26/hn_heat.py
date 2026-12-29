"""The daylight transmitted through the sheets falls on the sand.
The warm disc recedes into the cat's first, still sunny thought.
"""
from hn_tint import *
from indicate import xy,turn
from graphics import gull
import gait, sunthrough as noon, sandthought as tide

def seabirds(v,t):
 u=t-noon.ORIGIN
 lift=262.*S(t,76.114,76.808)
 if lift>225.:return
 for i,(x,y,z,lag) in enumerate(((251.,112.,74.,.0),(107.,69.,48.,1.257),
                                (16.,132.,38.,2.087))):
  gull(v,x+u*167.,y-lift+17.*sin(u*1.82+lag),z,u+lag,
       mix(N,U,.055*i),4.7*sin(u+lag))

def glow(v,x,y,r,t):
 # The colour of the sky changes around the cloth. The skirt of gold
 # broadens into a simple field, with a softened edge at the horizon.

 # Warm the white of the sky before the saturated amber takes over. Shifting
 # hue through cream avoids a grey band between golden light and cool blue.
 if t>=77.332:
  v.all(P)
  return
 def sky_colour(base,storey):
  hint=S(t,76.447-storey,77.167-storey)
  amber=S(t,76.704-storey,77.271-storey)
  return mix(mix(base,0xfffff5dc,hint),P,amber)
 wash(v,(161.,.0),(901.,1238.),[sky_colour(0xff9ecdf6,.0),
        sky_colour(0xffbeddf5,.029),sky_colour(0xffdcedf6,.056)],[.0,.632,1.])
 halo(v,x,y,r*1.795,0xfffff8de,.397*(1.-S(t,76.312,76.978)))
 spread=S(t,76.382,77.019)
 if spread>.0:
  halo(v,x,y,r*(1.23+spread*.633),0xfffff0bc,.584*spread*(1.-spread)*3.)
  halo(v,x,y,r*(1.164+spread*.587),P,spread*.895)

def corona(v,t,u,a):
 # A handful of long brush strokes, tied to the disk. Let them breathe
 # instead of spinning the page. Leave air around the two sung lines.
 if a<.001:return
 for i in range(37):
  phase=i*2.312
  swing=sin(phase+3.21*u)
  spin=i*360./37.+5.72*u
  # Vanish as a ray approaches the shoreline.
  strength=a*S(sin(radians(spin)),-.156,-.308)
  if strength<.002:continue
  # Short and long dashes alternate with a gap to each side of the type.
  start=723.+31.*sin(phase)+21.*swing
  finish=916.+39.*cos(phase*2.54)+8.*swing
  if i%3: start+=30.+24.*sin(i*3.184)
  else: finish+=18.
  w=2.9+1.24*cos(phase)
  with v.at(0.,0.,1.,spin):
   v.curve([(start,.0),(start+25.,-1.41,finish-28.,-w,finish,-w),
            (finish+w*1.31,-w,finish+w*1.31,w,finish,w),
            (finish-25.,w,start+29.,1.06,start,.0),()],C,.0,strength*(.892+.108*cos(phase)))
   if i%4==2:v.dot(start-23.,.0,3.83+1.*swing,C,strength*.91)

def globe(v,t,x,y,w,h,angle,heat,rays):
 if min(w,h)<.001:return
 with v.at(x,y,w/932.,angle,h/932.):
  p=sk.Paint(AntiAlias=True)
  p.setShader(sk.GradientShader.MakeRadial((0.,0.),932.,[
      mix(0xffffd26f,0xfff94d38,heat),mix(P,0xfffa513b,heat),
      mix(0xffffcb64,0xffff7042,heat),mix(0xffffd879,0xffff9150,heat)],
      [.0,.69,.91,1.]))
  v.c.drawCircle(0.,0.,932.,p)
  with v.at():
   v.disc(.0,.0,932.)
   v.curve([(-940.,-86.),(-926.,-647.,-417.,-1083.,167.,-923.),
       (-324.,-961.,-834.,-744.,-940.,-86.),()],C,.0,.298-.186*heat)
  if heat<1.:
   v.arc(.0,.0,812.,216.,21.,C,19.22,.897*(1.-heat))
   v.dot(*pt(.0,.0,812.,243.),11.1,C,.91*(1.-heat))
  corona(v,t,t-noon.DAY,rays)

def waterline(u,x,y,a,period,speed,p=.0):
 return y+a*(sin((x+u*speed)*tau/period+p)+.23*sin((x-u*speed)*tau/(period*.58)+1.6))

def surf(v,u,y,a,period,speed,c,c2,p=.0,w=.0,opacity=1.):
 pts=[(x,waterline(u,x,y,a,period,speed,p)) for x in range(-32,1961,14)]
 if w>0.:
  v.poly(pts,c,w,opacity)
  return
 edge=polygon([*pts,(1972.,1321.),(-32.,1321.)])
 wash(v,(0.,y-a),(0.,y+a+111.),[c,c2],None,edge)
 return edge

def harbour(v,t):
 # A few small streaks of sunlight along a moving contour. Keep the sky
 # free of new objects while the four letters are still arriving.
 if t>=77.152:return
 a=t-noon.ORIGIN
 dy=234.*S(t,76.653,77.246)
 y=915.+dy
 far=surf(v,a,y,46.,927.,132.,0xff719fed,0xff4773de)
 sx,sy,r=noon.sky(t)
 with v.at():
  v.clipshape(far)
  for i in range(9):
   z=i*1.554+3.851*a
   xp=sx+69.*sin(z*.456)+31.*cos(z*.721)
   yp=waterline(a,sx,y,46.,927.,132.)+11.+i*10.27
   v.bar(xp,yp,39.+27.*cos(z),.0,C,3.47,.51+.31*sin(z))
  for i,(x,lag) in enumerate(((124.,34.),(248.,73.),(593.,41.),(723.,32.),(978.,41.),(1114.,67.),(1741.,30.))):
   xp=x+a*33.3
   yp=waterline(a,xp,y,46.,927.,132.)+lag
   v.bar(xp,yp,38.+19.*sin(a*3.42+i*2.14),.0,WH,3.61,.47+.17*sin(a*4.78-i))
 surf(v,a,1042.+dy,98.,1196.,159.,0xff214480,N)

def shadows(v,rig,phase,sx):
 x,y=rig.origin
 if y>1085.:return
 # A projective shadow on a horizontal plane: x is fixed for every pad
 # in contact, while the elevated tail reaches furthest towards camera.
 height=584.
 d=191.
 with v.at():
  v.clip(x-308.,y-7.,611.,142.)
  soft=sk.Paint(AntiAlias=True)
  soft.setImageFilter(sk.ImageFilters.Blur(2.39,2.17))
  v.c.saveLayer(None,soft)
  with v.at(x,y):
   transform=sk.Matrix()
   transform.setAll(1.,(sx-x)/height,.0, .0,-d/height,.0, .0,1./height,1.)
   v.c.concat(transform)
   v.c.translate(-x,-y)
   gait.draw(v,rig,phase,N,N)
  wash(v,(x,y),(x,y+74.),[op(0xff9d694b,.32),op(0xffb6744e,.176),op(0xffd37d51,.0)],
       [.0,.419,1.],None,sk.BlendMode.kSrcIn)
  v.end()
 for p in rig.paws:
  f=1.-S(p.lift,.0,25.)
  px,py=p.contact
  pool(v,px,py,22.+3.*f,4.+3.*f,0xff5e4a44,.342*f)

def walker(v,t,y,sun):
 u=t-noon.DAY
 if y>1292.:return
 phase=u*315./(232.*.72)
 rig=gait.pose(630.+315.*u,y,.72,phase,look=event(u,.17,1.88))
 shadows(v,rig,phase,sun)
 soft=1.-S(t,77.861,78.026)*(1.-S(t,78.28,78.464))
 gait.draw(v,rig,phase,N,R,soft)

def hem(v,t,dy,sun):
 u=t-noon.DAY
 # A warm strip lifts out of the blue surf. The double seam echoes the
 # billowing bed linen. Keep its crest away from the cat's ears and eyes.
 y=795.+dy
 if y>1120.:return
 surf(v,u,y,14.,1052.,99.,C,0xfffff2dc)
 surf(v,u,y+10.,14.,1052.,99.,0xfff5a160,C,w=4.4,opacity=.86)
 surf(v,u,y+18.,14.,1052.,99.,0xffffae67,C,w=1.86,opacity=.88)
 pool(v,sun,y+91.,556.,74.,WH,.427)
 walker(v,t,y+232.,sun)

def shot(v,t):
 x,y,r=noon.sky(t)
 glow(v,x,y,r,t)
 globe(v,t,x,y,r,r,.0,S(t,76.263,76.835),S(t,76.362,77.262))
 seabirds(v,t)
 noon.printwarm(v,t)
 harbour(v,t)
 hem(v,t,470.*(1.-S(t,76.308,77.213)),x)

_sun=tide.sunshine
def shine(v):
 t=v.t
 if not (77.473<=t<81.982):return _sun(v)
 u=t-noon.DAY
 q=S(t,78.527,79.284)
 a=1.-S(t,78.763,79.003)
 h=tide.thought(t,0)
 v.all(mix(P,C,S(t,78.501,79.027)))
 if h.x<.002:return
 x=lerp(960.,h.z.real,q)
 y=lerp(911.,h.z.imag,q)
 rad=932.*arrive(u,-.56,.88)
 w=lerp(rad,h.x,q);k=lerp(rad,h.y,q)
 globe(v,t,x,y,w,k,h.angle*q,1.,a)
 if a>.001:
  with v.at(lerp(960.,x,.455),lerp(911.,y,.415),1.-.394*q,-3.71*q,1.-.344*q):
   v.c.translate(-960.,-911.)
   v.sing('warm',960.,340.,108.,C,'m700',1.21,0,3,how='bloom',a=a)
   v.sing('warm',964.,584.,281.,C,'m900',1.22,3,how='pop',a=a)
   v.star(1344.,488.,48.*fly(u,1.07,.4),C,a,33.*u)
 f=S(t,78.746,79.427)
 pose=complex(lerp(960.,x,.455),lerp(911.,y,.415))+complex(-409.*(1.-.394*q),-261.*(1.-.344*q))*turn(-3.71*q)
 point=lerp(pose,h.z+(29.-155j)*h.x*turn(h.angle)/350.,f)
 point+=complex(-16.,-36.)*sin(f*pi)
 v.flower(*xy(point),lerp(64.*w/932.*fly(u,1.48,.44),37.*h.x/350.,f),C,R,lerp(u*35.,132.,f),h.opacity)
 pulse=S(t,78.926,79.151)
 if pulse>0.:
  fresh=h._replace(z=complex(x,y),x=w,y=k,angle=h.angle*q)
  tide.text_and_tide(v,0,fresh,h.opacity*pulse,False)
 if t<79.35:
  hem(v,t,348.*S(t,78.601,79.235),x)
 tide.dots(v,0,h)
def install():
 tide.sunshine=shine
