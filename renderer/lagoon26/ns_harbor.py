"""From the skylight to the inlet.
The shutters, distant houses, water, lantern, seven moons and stellar tracks are
projected separately. Every visible reflection has a corresponding light source.
"""
from paper import *
from indicate import xy,turn
from graphics import coast
from relay import pool,ray,tint,wavelet
from nightquay import wall
from night import SB
from sunlace import fade
from dataclasses import dataclass
from functools import cached_property
import f_moon as f
import portlight as lens
import rooflight as roof
import shutter
DEEP=0xff142757
WARM=0xffffd68c
SKY=0xff385db5
PIN=962.+461.j
BEGIN=132.985
TEN=136.136
END=141.266
STARLIT=138.808
@dataclass(frozen=True)
class Tide:
 t:float
 @cached_property
 def u(self):return self.t-TEN
 @cached_property
 def progress(self):return res(self.t,TEN,END)
 @cached_property
 def forward(self):return S(self.t,135.342,136.599)
 @cached_property
 def rotation(self):return S(self.t,135.739,136.524)
 @cached_property
 def horizon(self):return lerp(750.7,895.,self.forward)
 @cached_property
 def scale(self):return lerp(.55,1.,self.forward)
 @cached_property
 def lamp(self):return complex(1430.-7.*self.u,self.horizon-218.*self.scale)
 @cached_property
 def swivel(self):return 1.77*self.u
 @cached_property
 def flare(self):return max(0.,sin(self.swivel))**4
 @cached_property
 def weight(self):return S(self.t,133.619,134.45)
 @cached_property
 def eventide(self):return S(self.t,135.281,136.582)
 @cached_property
 def hue(self):return mix(SKY,D,self.eventide)
 @cached_property
 def stars(self):return S(self.t,135.794,136.636)*(1.-S(self.t,139.895,141.12))
 @cached_property
 def first_moon(self):
  b=self.rotation
  x=lerp(1122.-9.*cos(.799*self.u),self.location(0).real,b)
  y=lerp(346.,self.location(0).imag,b)-39.*sin(pi*b)
  r=lerp(95.,32.,b)
  return complex(x,y),r
 def location(self,j):return PIN+399.*turn(207.+j*20.+6.*self.progress)
 @cached_property
 def river(self):
  # In a time-lapse the glitter path follows the centroid of the exposures.
  # Fade the first image gently into the entire path, never jump the reflection.
  arc=[self.location(i).real for i in range(7)]
  w=[1.]+[S(self.u,.07+.27*i,.805+.27*i)*(1.+2.4*sin(pi*i/6.)) for i in range(1,7)]
  route=sum(x*g for x,g in zip(arc,w))/sum(w)
  transition=S(self.t,135.807,136.738)
  eased=lerp(self.first_moon[0].real,lerp(arc[0],route,S(self.t,136.278,138.53)),transition)
  return eased
 @cached_property
 def drift(self):return 9.2*self.u+41.*self.forward

def crescent(v,z,r,phase,col,op,tangent=-13.):
 # Orthographic sphere. The terminator is an ellipse which collapses to a
 # diameter at both quarter moons. No sky-coloured clipping circles.
 if op<.001 or r<.09:return
 k=.55228475
 p=cos(phase*pi)
 direction=1. if phase<1. else -1.
 with v.at(*xy(z),r,tangent):
  if abs(phase-1.)<.0001:
   v.dot(.0,.0,1.,col,op)
  else:
   with v.at(.0,.0,direction,.0,1.):
    v.curve([(.0,-1.),(k,-1.,1.,-k,1.,.0),(1.,k,k,1.,.0,1.),
      (k*p,1.,p,k,p,.0),(p,-k,k*p,-1.,.0,-1.),()],col,a=op)
def moon_arc(v,q):
 t=q.t
 p=q.progress
 move=q.rotation
 orbit=1.-S(t,139.578,140.482)
 z,r=q.first_moon
 base=lerp(.34,.293,move)
 if orbit>.001:
  radius=r*(.67+.33*orbit)
  if q.weight>.001:
   spot=z+turn(22.-34.*move)*r*.611
   pool(v,*xy(spot),r*2.41,r*2.21,0xffffdd9b,.091*orbit*q.weight)
   pool(v,*xy(spot),r*1.3,r*1.51,0xffffe5c1,.158*orbit*q.weight)
  crescent(v,z,radius,base,mix(C,P,move),orbit,lerp(22.,-12.,move))
 if t<136.287 or orbit<=.001:return
 entry=S(t,136.287,136.589)
 order=(.293,.5,.712,1.,1.288,1.5,1.707)
 for i in range(1,7):
  if i==3 and t>STARLIT:continue
  pos=q.location(i)
  # Proportional to the true angular size across the seven exposures.
  w=fly(q.u,.07+i*.27,.609,1.06)
  if w<=.001:continue
  a=entry*orbit
  R0=32.*w*(.67+.33*orbit)
  k=event(q.u,.269+i*.27,.894)
  for s,g in ((2.1,.091),(1.37,.115)):
   pool(v,*xy(pos),s*R0,s*R0,P,a*g*(.55+.45*k)*(1.-S(t,138.543,138.791) if i==3 else 1.))
  crescent(v,pos,R0,order[i],P,a,(-10.+3.3*i))
 # Retain the fine moving rule; let it grow into place behind the moons.
 length=125.7*S(q.u,.093,2.089)
 v.arc(*xy(PIN),345.,203.+6.*p,length,P,1.96,.72*entry*orbit)
 if length>.03 and length<125.699:
  x,y=pt(*xy(PIN),345.,203.+6.*p+length)
  v.dot(x,y,3.1,P,.79*entry*orbit)

@lru_cache(None)
def atlas():
 rng=rseed(20261226)
 fibers=[]
 for i in range(133):
  a=rng.uniform(0.,360.)
  r=rng.uniform(486.,1107.)
  ink=C if i%11==0 else WARM if i%13==0 else SB if i%2 else 0xff8cb2ff
  op=rng.uniform(.22,.74)
  rise=rng.uniform(.29,1.)
  width=rng.uniform(1.1,2.72)
  fibers.append((r,a,rise,width,op,ink))
 return fibers
def trails(v,q):
 if q.stars<.001:return
 k=arrive(q.u,.07,2.58)
 phase=ease(q.progress)
 arc=2.9+63.*phase
 for i,(rad,a,g,w,op,color) in enumerate(atlas()):
  stop=a+arc+q.u*3.41
  x,y=pt(*xy(PIN),rad,stop)
  life=op*q.stars
  length=k*arc*g
  if length>.01:
   v.arc(*xy(PIN),rad,stop-length,length,color,w,.43*life)
   v.arc(*xy(PIN),rad,stop-length*.61,length*.61,color,w,.36*life)
   v.arc(*xy(PIN),rad,stop-length*.23,length*.23,color,w,.34*life)
  if x<-16. or x>1936. or y<-16. or y>q.horizon+6.:continue
  v.dot(x,y,1.27*w,color,life)
  if i%11==0 or i%13==0:
   u=.5+.5*sin(2.71*q.u+i*12.26)
   v.star(x,y,5.4+7.1*u,color,life,8.3*q.u,1.147)

@lru_cache(1)
def sky_nodes():
 rng=rseed(91380)
 return [(rng.random()*2180.-110.,rng.random()*904.,rng.uniform(.64,2.27),rng.uniform(.31,.84),rng.uniform(.0,tau))for _ in range(146)]
def wind(v,q):
 t=q.t
 w=q.weight
 l=q.horizon
 # The previous shore casts a pale blue band of twilight across the inlet.
 if not w:return
 wall(v,-140.,l-807.,2084.,l+23.,[tint(0xff1b3269,.0),tint(0xff4667aa,.161*w),tint(0xff507acc,.583*w),tint(0xff98bee4,.87*w)],[0.,.42,.818,1.])
 for i,(x,y,r,a,phase) in enumerate(sky_nodes()):
  x=x+5.74*q.u-17.*q.forward
  fade0=S(abs(complex(x,y)-q.first_moon[0]),q.first_moon[1]+13.,q.first_moon[1]+33.)
  fade1=S(max(abs(x-960.)/601.,abs(y-424.)/271.),.713,1.057)
  faint=lerp(.932,.53*fade1,q.eventide)
  shadow=S(abs(abs(complex(x,y)-PIN)-399.),51.,83.)
  level=w*faint*fade0*a*(.721+.271*sin(2.019*q.u+phase))*lerp(1.,shadow,q.eventide)
  if level>.007:
   v.dot(x,y,r,L if i%3 else C,level)
   if i%21==0:v.star(x,y,r*6.9,C,level,.0,1.21)
def headlands(v,q):
 l=q.horizon;w=q.weight
 # Grounded layers at different distances.
 with v.at(-.29*q.drift,l,1.,.0,.56+.44*q.scale):
  v.curve([(-248.,-156.),(135.,-141.,244.,-59.,372.,-78.),
   (511.,-98.,591.,-22.,838.,-29.),(987.,-31.,1110.,-116.,1250.,-111.),
   (1395.,-106.,1519.,-134.,1666.,-171.),(1850.,-219.,2017.,-198.,2178.,-261.),
   (2181.,55.),(-243.,55.),()],0xff385490,a=.935*w)
  v.curve([(-250.,-183.),(101.,-113.,160.,-112.,310.,-56.),
    (447.,-4.,621.,-31.,731.,-8.),(814.,13.,869.,42.,926.,36.),
    (1044.,12.,1178.,-43.,1246.,-54.),(1422.,-85.,1514.,-78.,1648.,-114.),
    (1890.,-181.,1962.,-162.,2117.,-194.),(2136.,58.),(-252.,52.),()],0xff253d78,a=.954*w)
  for x,y,stretch in ((231.,-125.,138.),(393.,-99.,225.),(1114.,-167.,142.),(1681.,-233.,212.),(1741.,-195.,87.)):
   v.bar(x+8.1*q.u,y,stretch,0.,L,2.23,.164*w)

def base(v,q):
 v.all(q.hue)
 wind(v,q)
 trails(v,q)
 headlands(v,q)
 moon_arc(v,q)
 f.copper(v,q.u)
 city(v,q)
def years(v,u,d,p):
 if not BEGIN<=v.t<END:return original_harbor(v,u,d,p)
 base(v,Tide(v.t))
def world(v,t,x,i):
 if not BEGIN<=t<END:return original_world(v,t,x,i)
 if t<133.804:
  v.all(SKY)
 else:base(v,Tide(t))
 edge=1.-S(t,134.037,134.315)
 if edge>.001:
  # Keep the slight clearance between closed shutters and sill in
  # shade. The moving gold reflection must not escape under the wood.
  with v.at(*xy(x.center),x.size,x.bank):
   v.c.concat(x.matrix())
   v.box(-364.,335.,728.,33.,roof.JAMB,.0,edge)
   v.box(-364.,-369.,728.,31.,roof.JAMB,.0,edge)
 lamp=S(t,133.716,133.9)*(1.-S(t,134.086,134.353))
 if lamp>.002:
  px,py=xy(x.aim())
  pool(v,px,py,164.,187.,P,lamp)
  pool(v,px,py,85.,109.,C,lamp)
  v.star(px,py,68.,C,lamp,x.bank,1.16)
class Louver(roof.Lens):
 """The last star in the jar reflects in the brass and the inner edges.
    Bind the spill to the hinged surface rather than the projected opening."""
 def face(self,v,side,theta,front,i):
  super().face(v,side,theta,front,i)
  if not front:
   # The wood passes into the shadow of the camera. Keep the upright
   # edge in focus and let the moving slats lose contrast as they pass.
   a=.638*S(self.t,135.536,136.057)
   if a>.003:
    with v.at():
     v.c.concat(self.matrix(theta,side,-roof.THICK))
     v.clip(.0,-roof.HEIGHT,roof.WIDTH,2.*roof.HEIGHT)
     v.clipshape(roof.CLIP,True)
     v.box(.0,-roof.HEIGHT,roof.WIDTH,2.*roof.HEIGHT,D,.0,a)
   return
  dt=self.t-133.895
  tap=S(dt,-.156,.05)*(1.-S(dt,.145,.665))
  if tap<.002:return
  x=roof.WIDTH
  y=roof.YKEY
  with v.at():
   v.c.concat(self.matrix(theta,side,roof.THICK))
   v.clip(.0,-roof.HEIGHT,x,2.*roof.HEIGHT)
   v.clipshape(roof.CLIP,True)
   pool(v,x+12.,y,275.,293.,P,tap*.291)
   pool(v,x-16.,y,176.,203.,0xffffe989,tap*.211)
   v.path(roof.CLIP,C,8.13*(1.+.274*tap),.907*tap)
   for j in range(6):
    yy=-275.+64.*j
    shine=tap*exp(-((yy-y)/171.)**2)
    e=S(dt,-.01,.398)
    start=236.-178.*e
    v.line(start,yy,254.,yy,C,3.63,.838*shine)
    v.line(start+(.0 if start>235. else 17.),yy,254.,yy,P,2.28,.713*shine)
   pool(v,305.,73.,38.,54.,P,.482*tap)
   v.dot(305.,73.,11.89,C,tap)
   v.dot(305.,73.,23.,P,tap*.416,1.47)
def design(t,i):
 # The plane of the window moves quicker than both the lighthouse and moon.
 # The layers separate over a single move after both shutters have settled.
 if 133.712<=t<134.592:return Louver(t),.0,.0
 if not 135.39<=t<136.82:return original_design(t,i)
 obj=Louver(t)
 b=S(t,135.419,136.544)
 obj.center-=complex(328.,-3.9)*b
 zoom=1.+2.369*(.074*b+.926*b*b)
 obj.size*=zoom
 obj.bank*=1.-b
 return obj,S(t,136.149,136.392),S(t,136.117,136.365)
def lagoon(v,q):
 top=q.horizon
 u=q.u
 x=q.river
 tx=q.lamp.real
 h=1098.-top
 SAND=0xffffe5a5
 with v.at(0.,top):
  v.clip(-30.,.0,1980.,h)
  wall(v,-38.,0.,1980.,337.,[0xff36579a,0xff284785,0xff1d3266,0xff162b59],[0.,.177,.635,1.])
  pool(v,x,6.,219.,396.,0xff72aaf8,.398)
  pool(v,x,3.,93.,217.,SAND,.166)
  pool(v,tx,2.,78.,232.,P,.134+.192*q.flare)
  for i in range(112):
   tip=((i*1.618034+.218)%1.)
   a=q.u*(1.731+.34*sin(i*7.1))+i*3.7519
   px=(i*.732051%.9999)*2090.-68.+13.*sin(.761*a)-q.drift*(.41+tip**3.)
   py=(7.+317.*tip**1.054)*(1.137-.137*q.scale)+1.91*cos(a)
   color=(0xff72a1ff,DEEP,0xff6b90dc,0xff6490ef)[i%4]
   if py<h+5.:
    z=.5+.355*cos(a)
    wavelet(v,px,py,17.+68.*tip*z,2.8+3.9*tip*(.4+z),color,(.31 if i%4!=1 else .736)*z)
  # Quay lights reach the water at the foot of each lit house. A denser
  # sequence of luminous slivers forms the path beneath the waxing moon.
  for i,hub in enumerate((x,tx)):
   for j in range(49 if not i else 23):
    b=2.7182818*j+1.891*i
    wave=1.086*b+q.u*(3.468+.745*cos(b))
    f=(j+.366)/(49. if not i else 23.)
    py=4.8+(237. if not i else 188.)*f**1.382+2.34*cos(.842*wave)
    if py>=h+4.:continue
    w=.516+.484*cos(wave)
    w2=.575+.425*cos(.89*wave+1.33)
    jolt=sin(1.971*b)*(.683+.317*w2)+.247*sin(.973*wave)
    px=hub+jolt*((48.+96.*f) if not i else (21.+21.*f))
    line=(8.+(26.+36.*f)*w) if not i else (8.+(11.+16.*f)*w2)
    a=(.091+.91*w**1.691) if not i else (.167+.644*w**1.191)*(.463+.47*q.flare)
    c=(C if j%4 else P) if not i else (WARM if j%4 else C)
    wavelet(v,px,py,line,3.88+5.57*f*w2,c,a)
    if j%11==7:
     v.oval(px,py,line*.614,1.87+1.262*w,c,a*.77)
    if not i and j in (13,27,36):
     f0=.44+.56*cos(.817*wave-j*.171)
     if f0>.04:ray(v,px,py,9.96*f0,f0*.954,-4.,.952)
  for j in range(12):
   px=x+24.*sin(8.943*j)+9.75*sin(3.39*u+j)
   py=7.42+14.7*j+1.13*cos(3.721*u+j)
   y=.487+.433*sin(4.06*u+j*1.825)
   v.oval(px,py,8.+2.9*j*y,1.03+.92*y,WARM if j%3==0 else C,.69*y)
 from nightquay import hamlet,rooftops
 b=q.u+3.7
 with v.at(-14.-q.drift*.251,top,1.):
  hamlet(v,b,.0)
  for i,(xx,w,y,g,f)in enumerate(rooftops()):
   if i%3==2 or y<12.:continue
   for j in range(4):
    z=6.+3.74*j+1.13*j*j
    a=i*9.6-3.812*j+b*(3.99+f)
    xxp=xx-b*4.2+w*.28+(1.8+j*1.46)*sin(.86*a)
    wavelet(v,xxp,z+1.4*sin(a),5.+j*2.6+3.*cos(a),3.16+.873*cos(a),P if i in(4,9,13)else L,(.52+.227*cos(a))*(1.-j*.168))

def lantern(v,q):
 tx,ty=xy(q.lamp)
 s=1.15*q.scale
 with v.at(tx,ty,s):
  # Foundation, a pair of approaching steps and a door halfway up the beach.
  v.poly([(-118.,190.),(-67.,165.),(91.,157.),(142.,167.),(248.,162.),(389.,158.),(438.,143.),
   (507.,122.),(569.,121.),(645.,102.),(661.,190.)],D)
  v.poly([(175.,172.),(298.,151.),(368.,159.),(469.,141.),(613.,84.),(655.,94.),(652.,189.),(398.,179.)],D)
  coast(v,0.,173.,1.,D,C,R)
  # Near-side gallery and the single glowing window below the lantern.
  v.line(-36.,.0,36.,.0,D,2.94)
  for m in (-35.,-26.,26.,35.):
   v.line(m,.0,m,14.,D,2.64)
  v.sq(-5.,55.,8.,14.,D,1.12)
  v.sq(-5.,54.3,5.7,9.,P,.55,.87)
  v.sq(-2.,141.,7.6,9.3,P,.313,.72)
  for x,w,y in ((89.,29.,24.),(121.,31.,33.),(148.,21.,25.)):
   v.poly([(x-w*.5,172.),(x-w*.5,172.-y),(x,163.-y),(x+w*.5,172.-y),(x+w*.5,172.)],D)
   v.sq(x-4.,182.-y,5.,6.,P,1.12,.886)
   if w>24:v.sq(x+4.,182.-y,5.,6.,C,1.12,.63)
  lens=cos(q.swivel)
  reach=841.*lens
  if abs(lens)>.005:
   beam=sk.Paint(AntiAlias=True)
   beam.setShader(sk.GradientShader.MakeLinear([(0.,0.),(reach,27.)],
     [tint(0xfffff4db,.332),tint(0xfffff4db,.19),tint(0xfffff4db,.083),tint(0xfffff4db,.0)],[.0,.32,.672,1.]))
   v.c.drawPath(shape((.0,-7.),(reach,41.),(reach,179.),(.0,7.),()),beam)
  intensity=.48+.52*q.flare
  pool(v,0.,.0,109.,89.,P,.033+.173*q.flare)
  pool(v,0.,.0,58.,58.,0xffffd983,.321*intensity)
  if q.flare>.02:
   v.dot(0.,0.,36.+11.*q.flare,C,.19*q.flare,1.6)
   v.oval(.0,.0,51.*q.flare,2.71,C,.89*q.flare)
  ray(v,0.,0.,9.8+16.*q.flare,intensity,3.*q.u,.93)
def city(v,q):
 lagoon(v,q)
 lantern(v,q)

def enter(v,i=2):
 t=v.t
 if not 135.34<t<136.819:return origin_enter(v,i)
 lens.outside(v,t)
 lens.room(v,t,i)
 # The poetry belongs to the dark wall. Let it drift out with the timbers
 # so the slats never cut across the strokes of the last word.
 if t<135.915:
  glide=S(t,135.579,136.204)
  with v.at(-226.*glide,244.98*glide,1.-.537*glide):
   with fade(v,1.-S(t,135.631,135.894)):lens.key.text(v)
def angle(t):
 if 135.52<t<136.36:return (5 if 135.749<t<136.268 else 3,.231)
 return prior_angle(t)
def install():
 global origin_enter,original_harbor,original_world,original_design,prior_angle
 if getattr(f,'_ns_harbor',False):return
 original_harbor=f.harbor;original_world=lens.world;original_design=lens.design
 origin_enter=lens.enter
 prior_angle=shutter.samples
 f._ns_harbor=True
 f.harbor=years;lens.world=world;lens.design=design
 shutter.samples=angle
 lens.enter=enter
