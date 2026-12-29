"""The star field is the drawing. Stars keep their position through
the whole change from a sky to a little dog in that sky."""
from polaris import *
from canis import crescent
from starwash import Dust,linefalloff
from math import log
from dataclasses import dataclass
from functools import cached_property

# Even the first lights have more than one way to read.
TRAILS=(
 (.188,.606,'curl trail plume tail rump',.75),
 (.306,.773,'rump back neck ruff tip crown ear',.0),
 (.512,.811,'ear brow muzzle ridge jaw',.0),
 (.493,.868,'rump heel base',.0),
 (.558,.926,'back hip elbow badge',.86),
 (.653,.924,'base brisket breast arm wrist toe',.0),
 (.708,.944,'neck badge jaw',.0),
 (.773,.979,'badge mid toe',.0))
ACCENTS=dict(eye=.76,curl=1.,plume=.58,tail=.19,rump=.53,hip=1.,elbow=.46,
             base=.86,tip=1.,ear=.886,brow=.34,neck=.0,ruff=.37,trail=.485,
             heel=.70,badge=1.29,muzzle=.81,breast=.26,toe=1.08,wrist=.18,jaw=.41)
TEMPLES=('curl','heel','ear','tip','badge','toe','hip','base','plume','rump','muzzle')
MOON=1060.+125.j

def point_time():
 events={}
 for t,b,line,last in TRAILS:
  seq=line.split()
  for j,n in enumerate(seq):
   h=lerp(t,b,j/(len(seq)-1))
   events[n]=min(events.get(n,5.),h)
 events['eye']=.837
 return events
ARRIVE=point_time()
def closest(z,A,B):
 q=B-A
 if not q:return abs(z-A)
 return abs(z-(A+q*sat(((z-A)/q).real)))
def pearl(v,z,r,hue,opacity,ray=.0):
 x,y=xy(z)
 if r*opacity<.17:return
 if ray>.05:
  v.star(x,y,ray,hue,opacity*.9,.0,1.26)
  v.star(x,y,ray*.58,C,opacity*.9,.0,1.19)
 v.dot(x,y,r,hue,opacity)
def noontide(v,z,r,hue,a):
 if a>.03:haze(v,z,r,hue,a)
def countour(m):
 # One continuous path, with none of the tiny gaps inside the fur.
 outline=sk.Path(m.edge)
 path=sk.PathMeasure(outline,True,1.72)
 q=np.linspace(.0,path.getLength(),1201)[:-1]
 pts=np.array([m.view(complex(*path.getPosTan(k)[0]))for k in q])
 return pts

@dataclass(frozen=True)
class Plate:
 base:Setup
 density:float=1.
 light:float=1.
 ground:float=.67
 thread:float=1.
 ink:float=1.
 fieldblue:int=0xff254581
 haze:float=.463
 offset:float=.0
 tint:int=0xff345798
 disk:bool=True
 mist:Dust=Dust()
 @cached_property
 def stroke(self):return countour(self.base)
 @cached_property
 def marks(self):return [(self.base.guide[n],t)for n,t in ARRIVE.items()]
 @cached_property
 def grains(self):
  r=rseed(20967)
  a=[]
  # Locally increasing density, without tracing a dotted outline.
  n=len(self.stroke)
  for i in range(147):
   j=round((i+r.random())/147*n)%n
   z=self.stroke[j]+complex(r.gauss(.0,16.),r.gauss(.0,17.))
   if any(abs(z-x)<32. for x,_ in self.marks):continue
   if any(abs(z-x)<28. for x,*_ in a):continue
   u,q=min(self.marks,key=lambda s:abs(s[0]-z))
   t=q+abs(u-z)/1118.+r.uniform(-.053,.069)
   a.append((z,t,r.uniform(1.77,3.71),r.uniform(0.,tau),r.uniform(2.7,5.),r.choice([L,SNOW,C,P])))
  return a
 @cached_property
 def field(self):
  # Interrupted band of faint stars from the tail to the moon.
  rng=rseed(80924)
  pts=[]
  avoid=[z for z,*_ in self.grains]+[z for z,_ in self.marks]
  protect=avoid+[MOON]
  for j in range(round(1210*self.density)):
   x=rng.uniform(.0,1920.)
   n=rng.random()
   y=rng.uniform(.0,1080.) if n<.623 else rng.gauss(839.-.55*x,163.)
   if y<4. or y>1076.:continue
   z=x+1j*y
   r=1.26+rng.random()**1.68*2.714
   big=rng.random()<.071
   space=48. if big else (22.+3.*r if n<.623 else 14.+3.1*r)
   if abs(z-MOON)<113.:continue
   if any(abs(z-a)<space for a in protect):continue
   if big and any(abs(z-a)<97. for a in avoid):continue
   if n>.623:r*=.691
   if z.real>1018. and 115.<z.imag<851.:r*=.821
   if 586.<z.real<1020. and z.imag<416.:r*=.74
   k=rng.uniform(.23,.66)
   ink=rng.choice([SNOW,L,L,C,BEAD])
   pts.append((z,r,k,rng.uniform(2.,4.61),rng.uniform(.0,tau),ink,big))
   protect.append(z)
  return pts
 @cached_property
 def clean(self):
  # Nodes at the centers of the starry body are still visible on the coat.
  return tuple((z,r,phase) for z,r,k,f,phase,col,big in self.field
    if self.base.edge.contains(*xy(((z-self.base.origin)/self.base.size-ORIGIN)/SCALE)) and
    (z.imag>561. or z.real<387.) and r>1.491)
 @cached_property
 def stage(self):
  r=sk.PictureRecorder()
  c=r.beginRecording(sk.Rect.MakeLTRB(-60.,-60.,2011.,1148.))
  v=Paper(c,BEGIN,1.)
  v.all(D)
  haze(v,427.+525.j,773.,self.fieldblue,self.haze)
  haze(v,934.+207.j,554.,self.fieldblue,.267)
  if self.ground:
   v.curve([(-48.,1024.),(412.,966.,734.,1113.,1037.,988.),
      (1287.,886.,1572.,997.,2035.,821.),(2142.,1211.),(-188.,1268.),()],0xff26447d,0.,self.ground)
   v.curve([(-55.,1113.),(436.,978.,844.,1102.,1137.,1026.),
      (1483.,944.,1632.,1058.,2001.,915.),(2001.,1181.),(-188.,1132.),()],0xff162749,0.,self.ground)
  return r.finishRecordingAsPicture()
 @cached_property
 def rendering(self):
  r=sk.PictureRecorder()
  c=r.beginRecording(sk.Rect.MakeLTRB(-20.,-20.,1181.,1100.))
  v=Paper(c,BEGIN,1.)
  self.base.paint(v)
  return r.finishRecordingAsPicture()
 @lru_cache(3)
 def starplate(self,w):
  info=sk.ImageInfo.Make(w,round(w*9/16),sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
  sheet=sk.Surface.MakeRaster(info)
  c=sheet.getCanvas()
  c.scale(w/1920.,w/1920.)
  c.drawPicture(self.stage)
  c.drawPicture(self.mist.veil)
  return sheet.makeImageSnapshot()
 def cloudfield(self,v):
  # This layer has no moving points. Record it at the exact sampling
  # density of the current camera. For skewed plates, keep full curves.
  a,b,c,d,e,f,g,h,i=v.c.getTotalMatrix().get9()
  w=round(a*1920)
  if b==c==d==f==g==h==.0 and a==e and i==1. and abs(w-1920*a)<.0003 and 240<=w<=4400:
   with v.at():
    v.c.resetMatrix()
    v.c.drawImage(self.starplate(w),.0,.0)
  else:
   v.c.drawPicture(self.stage)
   v.c.drawPicture(self.mist.veil)
 def draw_sky(self,v,u,moon=True):
  self.cloudfield(v)
  self.mist.flood(v,u,False)
  # Let the lettering hold cleanly once the words come in.
  calm=S(u,.024,.682)
  for z,r,k,f,phase,col,big in self.field:
   x,y=xy(z)
   r*=1.123
   a=(.96+.316*sin(u*f+phase))*k*1.17
   if 1002.<x<1859. and 138.<y<859.:
    a*=1.-(1.-linefalloff(x,y))*calm
   ray=3.6*r*(.63+a*.93)if big else .0
   pearl(v,z,r,col,a,ray)
  if self.disk and moon:
   light=breath(u,2.14,2.423,2.758)
   haze(v,MOON,148.+15.*light,P,.142+.13*light)
   crescent(v,MOON,58.,light)
 def stars(self,v,u):
  for z,t,r,g,k,c in self.grains:
   a=breath(u,t-.15,t+.068,t+.447)
   q=.5+.16*sin(u*k+g)
   e=1.-.761*S(u,1.077,1.429)
   pearl(v,z,r*(1.+.56*a),c,(q+.28*a)*e,(4.3+4.9*q)*a)
  for i,(name,t) in enumerate(ARRIVE.items()):
   z=self.base.guide[name]
   k=ACCENTS.get(name,.0)
   keep=1. if name in TEMPLES else .416
   if name in ('brow','eye','nose','muzzle','ridge','mid','jaw','neck','brisket','wrist'):keep=.0
   glow=S(u,t-.174,t+.015)
   spike=breath(u,t-.14,t+.023,t+.246)
   wink=breath(u,1.17+.091*(i%13),1.35+.091*(i%13),1.605+.093*(i%13))
   if name=='badge':wink=breath(u,1.816,2.017,2.294)
   if name=='toe':wink=breath(u,1.453,1.725,2.126)
   if name=='tip':wink=breath(u,2.075,2.317,2.608)
   f=sin(t*87+u*(2.54+.21*(i%9)))
   clearing=S(u,1.029,1.272)
   if name=='eye':clearing=S(u,.98,1.179)
   life=lerp(1.,keep,clearing)
   a=lerp( .691+.175*f,.95,glow)*life
   if a<.015:continue
   r=3.57+.94*f+(1.9+.88*k)*glow+1.3*spike
   h=(.37+.63*k)*glow*(11.1+9.2*k+3.4*f+14.*spike+11.*wink)
   if name=='badge':h+=9.*wink
   hue=C if i%4 in (0,2) else BEAD
   if k>.46 and glow>.01:
    haze(v,z,2.38*h,hue,min(1.,(.166+.27*spike+.14*wink)*self.light)*glow*life)
   pearl(v,z,r,hue,a,h)
 def guides(self,v,u):
  for t,end,line,last in TRAILS:
   if u<t:continue
   names=line.split()
   gain=(u-t)*(len(names)-1)/(end-t)
   surf=lerp(1.,last,S(u,.834 if t<.7 else .96,1.139 if t<.7 else 1.293))
   for i in range(len(names)-1):
    if gain<=i:break
    q,p=[self.base.guide[n]for n in names[i:i+2]]
    z=lerp(q,p,sat(gain-i))
    heat=breath(gain,i,i+.84,i+2.21)
    w=self.thread*(3.63+.75*heat-.56*S(u,1.1,1.45))
    v.line(*xy(q),*xy(z),mix(0xffa8caff,C,.27+.713*heat),w,.876*surf)
 def paint_light(self,v,u):
  # Soft edges in the light mask cross at different times. The regions
  # that turn warm first are the tips of both ears and the tail curl.
  bounds=sk.Rect.MakeLTRB(29.,11.,1020.,1041.)
  v.c.saveLayerAlpha(bounds,round(255*self.ink))
  v.c.drawPicture(self.rendering)
  p=sk.Paint()
  p.setBlendMode(sk.BlendMode.kDstIn)
  v.c.saveLayer(bounds,p)
  for name,a,b,r in (('curl',.917,1.481,580.),('ear',.89,1.452,527.),
      ('toe',1.001,1.509,514.),('base',1.071,1.583,488.),('badge',.988,1.673,538.)):
   if u<a:continue
   z=self.base.guide[name]
   h=sat((u-a)/(b-a))
   w=120.+r*h
   ink=sk.Paint(Alphaf=S(u,a,a+.382))
   alpha=max(.014,min(.86,1.-307./w))
   ink.setShader(sk.GradientShader.MakeRadial(xy(z),w,
        [WH,WH,0x86ffffff,0x00ffffff],[.0,alpha,.5+.5*alpha,1.]))
   v.c.drawCircle(*xy(z),w,ink)
  v.end()
  v.end()
 def form(self,v,u):
  m=self.base
  g=S(u,.664,1.021)
  if u<1.476 and g>.001:
   m.silhouette(v,self.tint,.0,g*.671)
   m.silhouette(v,SNOW,3.6,.723*g*(1.-S(u,1.167,1.435)))
  if u>.898:
   if u<1.532:
    self.paint_light(v,u)
   else:
    v.c.drawPicture(self.rendering)
   show=S(u,1.092,1.339)
   for z,r,phase in self.clean:
    v.dot(*xy(z),r*.86,C,(.46+.16*sin(u*3.1+phase))*show)
 def see(self,v,u):
  self.draw_sky(v,u)
  self.form(v,u)
  self.guides(v,u)
  self.stars(v,u)
