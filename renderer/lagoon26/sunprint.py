"""The first glimmer at the advancing shutter becomes the sea in the first exposure."""
from paper import *
from relay import pool,ray,tint
import firstroll as lens,shutterpost as layout,shutter,softstop26 as cues
from indicate import keys
normal=lens.stage
etch=lens.optic
trigger=layout.controls
default=shutter.samples
def approach(t,design=0):
 if t<2.11 or design!=0:return normal(t,design)
 z,h,r=normal(t,0)
 # Leave space above the ears. Ease into the last 11% over one full beat.
 lean=S(t,2.205,3.345)
 settle=S(t,3.837,4.602)
 y=S(t,2.113,2.761)
 lift=(147.*y+42.*lean)*(1.-S(t,3.817,4.716))
 a=-2.32*event(t,2.192,.704)+.527*event(t,3.429,.521)
 return z+.112*lean-.12*settle,540.+lift,a
def reflect(v,t,u,z,r):
 etch(v,t,u,z,r)
 if 3.616<t<4.35:
  # The blades open onto coated glass. Keep just one edge as the
  # photograph is exposed all the way to the limits of the lens.
  q=.56-.53*event(u,1.38,.42)+.147*S(t,3.91,4.23)
  spin=96.+41.*S(u,.0,2.325)+74.*S(u,.515,1.218)
  with v.at(0.,0.,193./300.,spin):
   v.poly([pt(.0,.0,180.*q+1.,45*i+45.*q)for i in range(8)],0xff1b345e,0.,S(t,3.616,3.718),True)
 k=S(t,2.213,2.795)*(1.-S(t,4.182,4.421))
 if k<=.001:return
 e=S(t,2.233,3.411)
 pinch=cues.e(t,3.436,3.617,3.878)
 run=S(t,3.61667,4.336)
 tinge=cues.e(t,3.568,3.701,4.114)
 with v.at():
  v.disc(0.,0.,119.8)
  mat=sk.Paint(pm(WH))
  mat.setShader(sk.GradientShader.MakeLinear([(-91.,-92.),(75.,91.)],[tint(0xff80d4ff,.34*k),tint(0xff6db7f1,.055*k),tint(0xff2474c9,.266*k),tint(0xff8ebbff,.176*k)],[.0,.4,.88,1.]))
  v.c.drawCircle(0.,0.,124.,mat)
  q=73.-116.*e+39.*run
  vy=42.+57.*e-100.*run
  pool(v,q,vy,99.,57.,0xff9dc9f8,.197*k)
  with v.at(0.,vy,1.,-18.+24.*e):
   v.curve([(-125.,-18.),(-61.,3.,66.,4.,125.,-18.),(56.,8.,-43.,11.,-125.,-18.),()],0xffffdf91,0.,k*(.221+.537*tinge))
   for i in range(7):
    dx=23.*sin(i*5.85+t*2.18)
    v.oval(q+dx,8.+i*5.5,9.+11.61*cos(t*3.22+i*.99)**2,1.71,WH,k*(.38+.195*sin(t*3.5+i*.914)))
   pool(v,q,2.,52.,17.,P,(.146+.518*tinge)*k)
   ray(v,q,2.,3.83+12.*tinge,k*.775,-15.*e)
  a=-42.+26.*e
  v.arc(0.,0.,114.,a-104.,53.,C,2.65,k*.629)
  v.arc(0.,0.,111.,a-105.,32.,L,1.13,k*.58)
  v.arc(0.,0.,116.,a+74.,51.,0xffa6cbfa,2.41,k*.677)
  if pinch>.0 or tinge>.0:
   pool(v,1.,0.,43.,43.,R,.281*pinch)
   pool(v,.0,.0,132.,93.,P,.228*tinge)
   ray(v,0.,0.,21.*tinge+19.3*run,tinge,-11.,1.36)
 with v.at():
  v.disc(0.,0.,123.,True)
  v.disc(0.,0.,196.)
  h=1.-S(t,3.338,4.037)
  a=-164.+43.*h
  v.arc(0.,0.,190.,a+105.,57.,P,2.,.78*k)
  v.arc(0.,0.,190.,a+204.,64.,L,2.,.72*k)
def feel(v,t,m):
 trigger(v,t,m)
 rise=cues.e(t,3.25,3.46,3.622)
 touch=S(t,3.214,3.41)*(1.-S(t,3.855,3.955))
 pop=cues.e(t,3.529,3.628,3.88)
 x,y=layout.xy(m.top)
 if touch>.0:
  with v.at():
   v.clip(x-32.,y-4.6,64.,m.p(-223.,-1.,206.).imag-y+11.)
   pool(v,x+3.,y,46.,21.,D,touch*.48)
   v.oval(x+2.,y-.5,55.,9.,0xff9e2d32,rc(t)*.65)
 p=m.p(-255.,-66.,135.)
 if pop>.0:
  pool(v,*layout.xy(p),44.,44.,P,.697*pop)
  v.dot(*layout.xy(p),10.,0xffffefae,pop)
  v.dot(*layout.xy(p),4.9,WH,pop)
def rc(t):return S(t,3.362,3.423)*(1.-S(t,3.827,3.972))
def traceup(v,t,m):
 f=S(t,1.826,2.84);slide=S(t,2.476,3.718)
 for s in (-1,1):
  l=286.+380.*f-36.*slide
  y=m.o.imag;x0=s*355.;x1=s*l
  v.line(x0,y,x1,y,N,2.95,f)
  v.dot(x1,y,9.1*f,R)
  # Light passes along the register just after the exposure.
  tap=S(t,3.622,4.283)
  shine=cues.e(t,3.625,4.037,4.592)
  if shine>.0:
   q=lerp(x0,x1,tap)
   v.line(x0,y,q,y,R,3.37,shine)
   ray(v,q,y,13.65*shine,shine,-9.,.94)
def bloom(t):
 return keys(t,((lens.EARLY,.0,.0),(4.098,74.,617.),(4.22,176.,1213.),
        (4.381,432.,1841.),(4.638,886.,1369.),(4.831,1085.,765.),(lens.LATE,1132.,.0)))
def first_view(v,port,choice=3):
 t=v.t
 z,cy,rot=approach(t)
 r=bloom(t)
 if t<4.929:layout.opening(v)
 if r<=.01:return
 k=S(t,3.935,4.143)
 lip=S(t,4.086,4.461)*(1.-S(t,4.649,4.961))
 far=S(t,3.985,4.489)
 # The first shutter has a photographic red line, then a sliver of light
 # around the glass, then the blue strait is free of the aperture.
 if lip>.0:
  v.dot(960.,cy,r+9.,0xff243762,.473*lip,26.)
  v.dot(960.,cy,r+3.,0xff365a92,.166*lip,43.)
 with v.at():
  v.disc(960.,cy,r)
  import windward
  x,y,_=windward.loc(t)
  sight=lerp(.873,1.,far)
  # Settle on the foreground walk before the bottom lip of the glass
  # reaches the paving. A guard band avoids revealing the cottages
  # below that lip on high-sample exposures.
  water=lerp(cy-63.,470.,S(t,3.981,4.591))
  with v.at(960.,water,sight):
   with v.at(-lerp(x-23.,960.,far),-470.):
    port(v)
    v.box(-96.,1113.,2112.,470.,N)
  if k>.0 and t<4.414:
   hot=cues.e(t,4.038,4.194,4.414)
   pool(v,973.,cy-29.,287.,286.,0xffffeda7,.407*hot)
   ray(v,957.,cy-18.,10.1*hot,hot*.934,-9.)
 v.dot(960.,cy,r,R,k,12.1*k)
 v.dot(960.,cy,r-6.9,0xffffedcf,lip,2.47)
 v.arc(960.,cy,r+2.,206.,66.,0xfff7bb80,2.65,lip)
 v.arc(960.,cy,r+7.,14.,39.,C,3.42,lip)
def angle(t):
 if 2.151<t<2.72:return 5,.302
 if 3.03<t<3.316 or 3.844<t<4.138:return 5,.363
 if 4.137<=t<4.81:return 7,.31
 return default(t)
def install():
 if getattr(layout,'_sunprint',False):return
 layout.install();layout._sunprint=True
 lens.stage=approach;lens.optic=reflect
 layout.controls=feel;layout.beams=traceup
 lens.open_sea=first_view
 shutter.samples=angle
