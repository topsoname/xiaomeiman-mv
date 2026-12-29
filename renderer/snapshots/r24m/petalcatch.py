"""The sixth exposure. A travelling flower becomes the flower in her hair."""
from paper import *
from indicate import keys,xy,turn
from acting_curves import Curve as K
LAUNCH=70.558
REST=72.5582
ACT=71.621
SNAP=71.296
PIN=1016.83+615.16j
def pounce(t):
 # Centre of mass follows one arc. The reach turns the wrist last.
 u=t-LAUNCH
 z=complex(keys(u,((-.22,318.,352.),(.09,410.,258.),(.591,513.,161.),(.968,565.,133.),
                      (1.205,593.,81.),(1.493,605.,.0),(1.945,582.,-87.),(2.49,518.,-138.))),
         keys(u,((-.233,1091.,-1024.),(.0,878.,-811.),(.683,501.,-266.),(.999,459.,.0),
              (1.46,519.,269.),(2.013,744.,529.),(2.564,1108.,833.))))
 a=keys(u,((-.163,-10.,-13.),(.169,-13.4,.0),(.845,-4.4,19.),(.954,-2.1,24.),
        (1.084,2.25,31.),(1.243,4.47,.0),(1.811,-3.92,-7.1),(2.076,-4.61,.0),(2.429,-2.82,8.)))
 h=727.+78.*S(u,-.13,2.25)
 return z,h,a
def reach(v):
 z,h,a=pounce(v.t)
 v.art('jump',*xy(z),h,.5,.5,a,True)
LOBES=(
 (48.38, 3.71, 59.2, 28.39, 45.6, 42.52),
 (34.61, 56.12, 12.5, 49.3, 7.42, 33.47),
 (8.83, 48.39, -3.64, 66.1, -20.13, 61.97),
 (-40.0, 57.38, -39.62, 30.08, -26.66, 18.32),
 (-40.6, 28.27, -61.66, 18.52, -61.95, 1.35),
 (-64.39, -16.57, -43.96, -30.81, -27.95, -21.84),
 (-38.04, -36.02, -32.54, -59.37, -14.81, -64.16),
 (3.14, -70.06, 18.17, -49.82, 12.07, -33.15),
 (18.18, -47.67, 39.78, -52.82, 49.18, -39.12),
 (61.63, -24.11, 48.76, -0.26, 30.02, 0.66))
FLOWER=shape((30.02,.66),*LOBES,())
def blossom(t):
 x=keys(t,((70.416,933.,145.),(71.052,1012.,58.),(71.195,1017.,.0),
      (71.539,996.2,-68.),(71.591,993.62,4.),(71.618,996.,220.),
      (71.768,1042.,253.),(72.079,1073.,.0),(72.407,1032.,-176.),(REST,PIN.real,.0)))
 y=keys(t,((70.416,387.,-320.),(71.287,215.,.0),(71.592,262.,183.),
     (71.771,298.,207.),(72.076,383.,398.),(72.362,546.,603.),(REST,PIN.imag,.0)))
 spin=keys(t,((70.335,-147.,43.),(70.897,-134.,34.),(71.276,-99.,111.),(71.617,-74.,51.),
   (71.908,-34.,129.),(72.219,-9.6,52.),(72.47,-1.5,20.),(REST,.0,.0)))
 # A freely turning petal returns to the same projected profile as
 # the one in her hair. During the turn one edge is foreshortened.
 roll=keys(t,((70.373,.803,.0),(71.221,.931,.0),(71.592,1.,.0),
    (71.903,.691,.0),(72.149,.869,.92),(72.509,1.,.0)))
 k=keys(t,((70.483,.836,.11),(71.286,1.099,.1),(71.543,1.128,.0),
   (71.623,1.075,.0),(71.749,1.137,.0),(72.009,1.047,-.17),(REST,1.,.0)))
 return x+1j*y,k,spin,roll
def floret(v):
 z,k,spin,b=blossom(v.t)
 if v.t>REST:
  z=clasp(v.t)
  u=res(v.t,72.731,75.031)
  spin+=3.*u
  k*=1.+52./794.*u
 with v.at(*xy(z),k,spin,k*b):
  v.path(FLOWER,R)
  v.dot(.0,.0,15.08,C)

from graphics import cloud
from breezy import breath
def backdrop(v,option=1):
 t=v.t;u=t-LAUNCH
 x,y=493.+17.*S(u,.08,1.95),548.-41.*S(u,-.19,1.131)
 rad=425.+26.*S(u,.0,1.45)
 if option==0:
  v.all(C)
  v.dot(x,y,rad,L)
  return
 sky,ground,foam=((L,C,C),(P,C,C),(C,L,L),(L,R,C),(0xff8eaff6,C,L))[option-1]
 v.all(ground)
 v.dot(x,y,rad,sky)
 with v.at(x,y):
  v.disc(0.,0.,rad)
  cloud(v,-243.+u*14.,-272.,245.,foam)
  cloud(v,323.-u*14.,165.,279.,foam)
  if option in (3,5):
   cloud(v,-278.+u*46.,328.,461.,C)
  for j,(px,py,r,a)in enumerate(((-101.,-214.,21.,.23),(-150.,-179.,9.,.334),
           (167.,251.,18.,.846),(.0,266.,10.,1.092),(-257.,-109.,14.,1.589))):
   v.star(px,py,r*breath(u,a-.32,a,a+.414),C if option!=3 else R,1.,12.*u,1.26)
def scene(v,option=1,still=False):
 t=v.t
 backdrop(v,option)
 floret(v)
 if still:freeze(v)
 else:reach(v)

@lru_cache(maxsize=1)
def print_cel():
 # A Skia recorded picture normally keeps the rig's working pixels. Keep
 # a private copy of this particular exposure before drawing more times.
 from motion import _rig
 img=imagefile('jump')
 r=_rig('jump')
 s=sk.Surface(1254,1254)
 r.render(s.getCanvas(),SNAP,img,1254.,1254.,sk.Paint(AntiAlias=True),sampler('linear'),True)
 return sk.Image.fromarray(r.raster,img.colorType(),img.alphaType(),copy=True)

def freeze(v):
 z,h,a=pounce(SNAP)
 with v.at(*xy(z),-1.,a,1.):
  v.c.translate(-.5*h,-.5*h)
  v.c.drawImageRect(print_cel(),rect4(.0,.0,h,h),sampler('linear'),sk.Paint(AntiAlias=True))

def snap(v):
 v.clip(-360.,-360.,720.,720.)
 v.c.scale(720./1030.,720./1030.)
 v.c.translate(-633.,-483.)
def inside(v):
 with v.at():
  snap(v)
  scene(v)
@lru_cache(maxsize=1)
def negative():
 rec=sk.PictureRecorder()
 c=rec.beginRecording(sk.Rect.MakeLTRB(-478.,-478.,478.,478.))
 v=Paper(c,SNAP,1.)
 snap(v)
 scene(v,still=True)
 return rec.finishRecordingAsPicture()
def impression(v):v.c.drawPicture(negative())

def glint(v):
 t=v.t
 hit=breath(t,ACT-.027,ACT+.083,ACT+.411)
 if hit<.001:return
 # Two short rays open along the tangent to the passing paw.
 for j,(x,y,w,r) in enumerate(((896.,170.,25.,-12.),(946.,169.,16.,19.))):
  q=res(t,ACT,ACT+.368)
  z=complex(x+q*38.,y-q*34.)
  a=turn(r-90.)
  v.line(*xy(z),*xy(z+a*hit*w),R,6.6*hit)
def jump(v):
 scene(v)
 glint(v)

def clasp(t):
 # Project the small cream centre through the incoming shot camera.
 u=res(t,72.731,75.031)
 return 1305.-85.*u+1098.j+turn(-4.+3.*u)*(794.+52.*u)/1024.*(433.+376.88j-.495*1536.-1024.j)
def window(z,r,a,petals):
 # A circle with five smooth lobes. Both the radius and its derivative
 # agree at the join. Close the last few degrees with the same tangent.
 def edge(u):
  k=turn(u+a)
  radius=r*(1.+petals*cos(5.*radians(u)))
  slope=r*(-5.*petals*sin(5.*radians(u)))
  return z+radius*k,k*(1j*radius+slope)
 count=40
 s=tau/(3*count)
 w,d=edge(.0)
 h=sk.Path();h.moveTo(*xy(w))
 for j in range(count):
  y,g=edge(360.*(j+1)/count)
  h.cubicTo(*xy(w+s*d),*xy(y-s*g),*xy(y))
  w,d=y,g
 h.close()
 return h
def bloom(v,s,A,B):
 from cut import drawshot
 t=v.t
 if s<=.001:
  drawshot(v,A);return
 if s>=.993:
  drawshot(v,B);return
 z=clasp(t)
 r=keys(s,((.0,.0,.0),(.12,51.,677.),(.28,231.,1520.),
           (.62,846.,1731.),(.913,1232.,614.),(1.,1261.,.0)))
 angle=-38.+22.*S(s,.11,.916)
 k=.146*(1.-S(s,.341,.938))
 path=window(z,r,angle,k)
 drawshot(v,A)
 with v.at():
  v.clipshape(path)
  drawshot(v,B)

def sleep(v,s,A,B,mode=2):
 from cut import drawshot
 t=v.t
 fade=S(t,72.352,72.662)
 if fade<.99999:drawshot(v,A)
 if fade>.0:
  v.all(C,fade)
  floret(v)
 if t<72.551:return
 gap=S(t,72.551,73.087)
 if mode==1:
  v.c.saveLayerAlpha(None,round(255.*gap))
  drawshot(v,B)
  v.end();return
 z=clasp(t)
 if mode==2:
  alpha=S(t,72.577,72.918)
  border=lerp(-138.,1211.,S(t,72.552,73.092))
  width=393.
  v.c.saveLayerAlpha(None,round(255.*alpha))
  drawshot(v,B)
  p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  lo=max(.0,border)
  hi=border+width
  p.setShader(sk.GradientShader.MakeRadial(xy(z),hi,
       [0xffffffff,0xbfffffff,0x40ffffff,0x00ffffff],
       [lo/hi,.35+.65*lo/hi,.65+.35*lo/hi,1.]))
  v.c.drawRect(sk.Rect.MakeLTRB(-10.,-10.,1930.,1090.),p)
  v.end();return
 angle=-38.+22.*gap
 radius=1261.*gap
 k=.173*(1.-S(gap,.38,.897))
 path=window(z,max(.1,radius),angle,k)
 with v.at():
  v.clipshape(path)
  drawshot(v,B)
