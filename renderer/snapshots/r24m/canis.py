"""The same fixed stars, before and after you find the animal."""
from paper import *
from indicate import xy,turn
from breezy import breath
from dataclasses import dataclass,replace
from functools import cached_property
BEGIN=141.266

CHART=dict(
 lobe=365+122j,crest=491+188j,ear=549+95j,brow=608+177j,
 stop=646+201j,nose=768+146j,lip=758+240j,
 smile=653+321j,jaw=788+309j,chin=633+453j,
 eye=573+272j,ruff=324+371j,nape=414+447j,neck=409+507j,
 spine=335+572j,loin=216+685j,rump=187+823j,
 heel=254+929j,shoe=424+945j,hind=392+866j,hip=441+791j,
 chest=664+685j,tuck=564+832j,foot=636+945j,ankle=593+875j,
 post=513+945j,elbow=483+722j,collar=623+509j,
 tail=92+626j,curl=99+477j,top=201+409j,coil=296+480j,
 tip=250+574j,inside=190+527j,arm=690+544j,thumb=826+435j,
 paw=887+419j,toe=929+478j,wrist=909+527j,bend=765+663j)
STEPS=['inside tip coil top curl tail loin rump heel shoe post foot ankle tuck chest bend wrist toe paw thumb arm collar chin jaw smile lip nose stop brow ear crest lobe ruff nape neck spine loin',
       'shoe hind hip','post elbow','nape collar']

CHART.update(lobe=334+112j,crest=483+189j,ear=559+122j,brow=618+189j,stop=650+209j,
 nose=765+144j,lip=763+226j,smile=654+301j,jaw=796+305j,
 ruff=313+357j,nape=418+449j,neck=409+495j,chin=653+434j,spine=332+572j,
 hip=381+754j,hind=346+854j,elbow=472+716j,tuck=589+773j,ankle=567+870j,
 thumb=811+435j,paw=884+408j,toe=921+449j,wrist=888+531j,
 arm=674+542j,collar=603+512j,chest=691+667j,bend=746+647j,
 tip=244+561j,coil=281+466j,inside=189+504j,top=178+411j,curl=82+495j,tail=105+619j)
# Let the lights show where we should look. A few frames later, the
# guide lines take root in one star and join the adjacent one.
ROUTES=(
 (.218,.634,'inside tip coil top curl tail loin'),
 (.261,.716,'nape neck spine loin rump heel shoe'),
 (.392,.793,'nape ruff lobe crest ear brow stop nose'),
 (.642,.918,'nose lip smile jaw chin collar nape'),
 (.543,.975,'shoe post foot ankle tuck chest'),
 (.681,1.117,'chest bend wrist toe paw thumb arm collar'),
 (.818,1.067,'shoe hind hip'),
 (.89,1.104,'post elbow'))
SOURCES=('top','tip','loin','nape','lobe','ear','nose','jaw','collar','paw','bend','foot','heel','eye')
def timings():
 events={}
 for start,end,r in ROUTES:
  row=r.split()
  for j,n in enumerate(row):
   t=lerp(start,end,j/(len(row)-1))
   events[n]=min(events.get(n,20.),t)
 events['eye']=.951
 return events
ARRIVAL=timings()

@dataclass(frozen=True)
class Chart:
 weight:float=1.
 wash:float=.72
 sky:int=0xff253f79
 height:float=.94
 ray:float=1.
 light:float=1.
 moon:float=1.
 fill:int=0xff3a61b9
 dot:float=1.
 bright:int=0xffffd570
 horizon:float=1.
 offset:float=4.
 @cached_property
 def pts(self):
  return {n:(z-(486.+520.j))*self.height+complex(493.,520.+self.offset) for n,z in CHART.items()}
 @cached_property
 def contour(self):
  return shape(*[xy(self.pts[n])for n in STEPS[0].split()[2:]],xy(self.pts['tip']),xy(self.pts['inside']),())
STD=Chart()

def glimmer(v,z,r,hue=C,a=1.,style=0):
 if r<.1:return
 x,y=xy(z)
 if style:v.star(x,y,r*1.34,hue,a*.31,45.,1.)
 v.star(x,y,r*.91,hue,a,.0,1.26)
 v.dot(x,y,.179*r,C,a)
def haze(v,z,r,hue,a):
 if r<=.03 or a<.002:return
 # Soft starlight limited to the two largest lights.
 p=sk.Paint(pm(hue,a))
 col=hue&0xffffff
 p.setShader(sk.GradientShader.MakeRadial(xy(z),r,[hue,(78<<24)|col,col],[.0,.36,1.]))
 v.c.drawCircle(*xy(z),r,p)
def distance(z,a,b):
 p=b-a
 k=sat(((z-a)/p).real)
 return abs(z-(a+p*k))
@lru_cache(8)
def field(mode):
 rng=rseed(874)
 pts=[]
 segs=[]
 for r in STEPS:
  knots=[mode.pts[n]for n in r.split()]
  segs+=list(zip(knots,knots[1:]))
 for i in range(316):
  x=rng.uniform(7.,1907.)
  y=rng.uniform(13.,1066.)
  z=x+1j*y
  r=rng.uniform(1.7,4.07)
  if 1040.<x<1840. and 151.<y<840.:continue
  if 777.<x<1089. and y<329.:continue
  if abs(z-mode.pts['eye'])<79.:continue
  if any(abs(z-a)<61. for a,*_ in pts):continue
  if x<1100. and min(distance(z,a,b) for a,b in segs)<42.:continue
  pts.append((z,r,rng.uniform(.0,tau),rng.uniform(2.,3.92)))
 return pts

def sky(v,u,m):
 v.all(D)
 haze(v,498.+579.j,556.,m.sky,m.wash*.635)
 for i,(z,r,p,k) in enumerate(field(m)):
  a=.46+.25*sin(u*k+p)
  if i%17==5 and (z.real>979. or z.imag<127.):
   glimmer(v,z,r*(2.15+a),C,.46+.58*a)
  else:v.dot(*xy(z),r,C if i%3 else L,a)
 if m.horizon:
  v.curve([(-48.,1017.),(216.,963.,668.,1079.,949.,983.),
        (1130.,926.,1592.,965.,2006.,797.),(2086.,1160.),(-30.,1138.),()],0xff203664,0.,m.horizon)
  v.curve([(-55.,1091.),(436.,960.,762.,1102.,1137.,1026.),
        (1483.,944.,1632.,1058.,2001.,915.),(2001.,1181.),(-188.,1132.),()],0xff182d5a,0.,m.horizon)
def crescent(v,z,r,lit=0.):
 with v.at(*xy(z),r/100.,-14.):
  v.curve([(-69.,-72.),(14.,-81.,65.,-3.,27.,50.),
       (.0,87.,-41.,93.,-87.,52.),(-49.,144.,80.,124.,103.,37.),
       (132.,-67.,20.,-142.,-69.,-72.),()],mix(P,C,lit*.45))

def twinkle(v,u,m):
 # Anchor points never move, including the glints at the jaw.
 for j,(name,z)in enumerate(m.pts.items()):
  t=ARRIVAL[name]
  rise=S(u,t-.142,t+.063)
  pulse=breath(u,t-.16,t,t+.171)
  voice=0.
  if name in ('eye','collar','chin','smile','lip','jaw','nose','lobe','ear','tip'):
   key={'eye':1.989,'collar':1.874,'chin':1.942,'smile':2.014,'lip':2.081,'jaw':2.098,
        'nose':2.137,'lobe':2.267,'ear':2.241,'tip':2.353}[name]
   voice=breath(u,key-.125,key,key+.217)
  fluct=sin(3.347*u+j*1.365)
  level=.33+.17*sin(4.66*u+4.41*j)
  a=level+(1.-level)*S(u,t-.232,t+.02)
  is_big=name in SOURCES
  r=3.61+2.91*rise+1.7*pulse+.91*fluct
  if is_big:
   h=4.7+(12.67+2.9*fluct)*rise+8.74*pulse+12.*voice
   if name in ('eye','nose','collar'):h+=4.84*rise
   hue=(C if name in ('lobe','heel','eye','bend','inside','tip','ear') else m.bright)
   if name in ('nose','collar','eye','jaw') and rise>.0:
    haze(v,z,2.44*h,hue,(.22+.30*voice)*rise*m.light)
   glimmer(v,z,m.ray*h,hue,a)
   v.dot(*xy(z),r*.856,hue,a)
  else:
   if voice>.01:glimmer(v,z,m.ray*voice*18.,m.bright)
   v.dot(*xy(z),r*m.dot,C,a)

def join(v,u,m):
 for start,end,row in ROUTES:
  if u<start:continue
  seq=row.split()
  n=len(seq)-1
  k=sat((u-start)/(end-start))*n
  for i in range(n):
   if k<i:break
   q,p=(m.pts[nm]for nm in seq[i:i+2])
   z=lerp(q,p,sat(k-i))
   heat=breath(k,i,i+.8,i+1.98)
   v.line(*xy(q),*xy(z),mix(0xffc1d9ff,C,.18+.72*heat),(.93+.28*heat)*3.91*m.weight,.868+.13*heat)
def lightcall(v,u,m):
 q=m.pts['smile']
 end=complex(1018.,131.)
 w=breath(u,2.22,2.389,2.643)
 if m.moon>.01:
  haze(v,end,134.+38.*w,P,.12+.22*w)
  crescent(v,end,54.*m.moon,w)
 glimmer(v,end-33.+6.j,15.+24.*w,P)
 for i,(x,y,t,r)in enumerate(((831.,268.,2.128,28.),(868.,225.,2.202,24.),(920.,189.,2.274,17.1))):
  z=(x+1j*y-(486.+520.j))*m.height+complex(493.,520.+m.offset)
  a=breath(u,t-.116,t,t+.21)
  v.dot(*xy(z),3.3,L,.48+.49*a)
  if a>.015:
   haze(v,z,r*1.89,P,.29*a)
   glimmer(v,z,r*a,P)
def play(v,u,m=STD):
 sky(v,u,m)
 gain=S(u,.844,1.194)
 if gain>.002:
  v.path(m.contour,m.fill,.0,gain*.405)
 join(v,u,m)
 twinkle(v,u,m)
 lightcall(v,u,m)
