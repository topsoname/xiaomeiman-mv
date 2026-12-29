"""Frosted emulsion, print 07. Use curved guides from the mirror in
SilverBeam02 instead of flipping the previous drawing in screen space."""
from paper import *
from dataclasses import dataclass,replace
import hashlib
import rp_album as desk
import imprint
import harbour as cat
from rp_tint import field,gradient,edge
from pathlib import Path
base=Path(__file__).resolve().parent
@dataclass(frozen=True)
class Gauge:
 strength:float=.491
 diff:float=1.6
 silver:float=.313
 warmth:float=.284
 point:float=1.157
 line:float=8.44
 fringe:float=.745
 eye:float=1.
 flash:float=.0
 def mod(self,**v):return replace(self,**v)
A=Gauge()
tests=[None,A.mod(strength=0.,warmth=0.),A,A.mod(strength=.511,diff=.58,silver=.553,warmth=.525),
 A.mod(strength=.365,diff=2.65,silver=.421,point=1.269,warmth=.72),
 A.mod(strength=.62,diff=1.428,silver=.25,warmth=.57,point=1.126,eye=1.24,flash=.99)]
tests.extend([A.mod(strength=.548,diff=1.18,silver=.35,warmth=.537,point=1.21,eye=1.112,flash=.792),
 A.mod(strength=.521,diff=.93,silver=.629,warmth=.381,point=1.09,flash=.46),
 A.mod(strength=.558,diff=.91,silver=.411,warmth=.647,point=1.339,eye=1.402,flash=1.),
 A.mod(strength=.0,diff=0.,silver=.35,warmth=.537,point=1.21)])
tests.extend([tests[6].mod(warmth=.816,fringe=.677,point=1.244,diff=1.05,eye=1.18,flash=.677),
 tests[6].mod(warmth=.63,fringe=.702,point=1.272,diff=1.237,eye=1.125,flash=.428,silver=.45,strength=.55),
 tests[6].mod(warmth=.60,fringe=.63,point=1.19,diff=1.42,eye=.77,flash=.52,silver=.403,strength=.473)])
mark=[None]
def use(q):mark[0]=q
@lru_cache(1)
def book():
 path=base/'blender'/'SilverBeam02-glass.npz'
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='68defe6b2925543d654269dfb4c022d7e3d2778d5196a497b1cfed65dd6ed226'
 with np.load(path,allow_pickle=False) as f:data={i:f[i]for i in f.files}
 ids=np.cumsum([0]+data['counts'].tolist())
 data['index']=dict(zip(data['names'].tolist(),[slice(i,j)for i,j in zip(ids,ids[1:])]))
 return data
@lru_cache(300)
def sample(t):
 f=book()
 pos=(t-f['t'][0])*240.
 i=min(max(0,int(pos)),len(f['t'])-2)
 u=sat(pos-i)
 def frame(k):return f[k][i]*(1.-u)+f[k][i+1]*u
 return tuple(map(frame,['paper','sun','paw','eye','express']))
def path(a,base):
 out=[];k=0
 for p in base:
  n=len(p)//2
  out.append(tuple(a[k:k+n].ravel().tolist()))
  k+=n
 assert k==len(a)
 return shape(*out)
def axis(a,b):return degrees(atan2(a[1]-b[1],a[0]-b[0]))
def portrait(v,m,t,sheet,lamp,sight,life):
 ix=book()['index']
 def get(name):return sheet[ix[name]]
 for i,w in enumerate((cat.DARK,cat.FOLD)):
  p=path(get('outer%d'%i),cat.PINNA)
  cat.ink(v,p,cat.FUR,m.line*.911)
  with v.at():
   v.clipshape(p)
   v.path(path(get('fold%d'%i),w),cat.INK)
 cat.ink(v,path(get('hull'),cat.HULL),cat.FUR,m.line*.918)
 # Lead the final 6 degree inclination with the eyes. Keep their lower
 # lids resting in the fur. No blink during the tiny anticipation.
 aim=sample(t-.022)[1][0]
 for j,r in enumerate((-1,1)):
  c,l,h,b,a=get('eye%d'%j)
  width=np.linalg.norm(l-h)/26.
  high=np.linalg.norm(b-a)/22.74
  tilt=axis(l,h)-r*1.84
  d=aim-c
  tx=-d[0]/np.linalg.norm(d)*1.8-.42*sight[j,0]
  ty=d[1]/np.linalg.norm(d)*.84-.5*sight[j,1]
  tx=max(-.68,min(.68,tx))*m.eye
  look=complex(tx,ty)
  with v.at(*c,-3.46*width,tilt,3.37*high):
   cat.iris(v,r,life[3+j],look,.0)
   if m.flash>.01:
    px=look.real*3.95;py=look.imag*1.6-2.84
    v.star(px+3.42,max(py-2.44,-7.28*life[3+j]),3.24,P,m.flash*.811,0.,1.04)
    v.star(px+3.42,max(py-2.44,-7.28*life[3+j]),2.59,WH,m.flash,0.,1.09)
  cheek=get('cheek%d'%j)
  for f,g in zip(cheek[::2],cheek[1::2]):v.line(*f,*g,cat.ACC,4.16,.59)
 a,b,u,w=get('nose')
 yaw=axis(u,w)
 s=np.linalg.norm(w-u)/20.
 with v.at(*a,-s,yaw,s):v.path(shape(*cat.NOSE),cat.INK)
 with v.at(*b,-s,yaw,s):cat.line(v,0.,.96)
 for j in range(6):
  a,b,c=get('w%d'%j)
  n=m.fringe
  d=2.*b-.5*(a+c)
  def p(u):
   q=(1-u)**2*a+2.*u*(1-u)*d+u*u*c
   return complex(*q)
  cat.stroke(v,p(.0),p(.5*n),p(n),5.826-.536*(j%3))

def reflect(v,t,m,strength):
 paper,sun,paw,eye,state=sample(t)
 theta,size,a=state[:3]
 x,y=sun[0]
 w=strength*S(t,96.493,96.646)*(1.-S(t,97.282,97.543))
 k=m.strength*w*(1.-S(t,97.087,97.351))
 if k>.001 and paper[:,1].min()<348.:
  p=sk.Paint(Alphaf=k)
  if m.diff>.015:p.setImageFilter(sk.ImageFilters.Blur(m.diff,m.diff))
  v.c.saveLayer(None,p)
  portrait(v,m,t,paper,sun,eye,state)
  v.end()
 # Narrow facets pass once across the glass. The diagonal agrees with
 # the preceding bleach. The viewfinder registration corners stay still.
 if w*m.silver>.001:
  u=S(t,96.45,97.633)
  with v.at(x*.28-209.+346.*u,y*.13,1.,17.):
   colors=[op(WH,w*m.silver*k)for k in (.0,.162,.182,.035,.0,.045,.39,.416,.063,.0)]
   gradient(v,(-359.,.0),(427.,.0),colors,[.0,.103,.138,.155,.231,.316,.337,.605,.636,1.])
 if size<.05:return
 nx,ny=np.ptp(sun[1:],axis=0)
 size*=m.point
 p=a*strength
 field(v,x,y,nx*1.71,ny*1.83,P,p*.297)
 field(v,x,y,nx*.71,ny*.761,WH,p*.39)
 v.star(x,y,size*1.22,P,p*.924,theta,1.145)
 v.star(x,y,size*1.259,0xffc68428,p*.134,theta,1.145)
 v.star(x,y,size,WH,p,theta,1.134)
 v.star(x-1.42*size,y-.77*size,.258*size,C,p*.938,-theta*.457,1.14)

def heel(v,t,m,foot):
 if m.warmth<=.001:return
 _,sun,paw,_,state=sample(t)
 # The paw stands above the table. A beam angled from the upper left
 # reaches the raised knuckles before it reaches the blue surface.
 x,y=paw[0]
 dx,dy=x-foot.x,y-foot.y
 if dx*dx+dy*dy>404.**2:return
 a=radians(foot.angle)
 X=(dx*cos(a)+dy*sin(a))/foot.sx
 Y=(dy*cos(a)-dx*sin(a))/foot.sy
 p=m.warmth*state[2]*(1.-S(t,97.314,97.515))*S(t,97.179,97.271)
 if p<.001:return
 halo=np.ptp(paw[1:],axis=0)
 field(v,X,Y,halo[0]*1.91,halo[1]*1.965,0xffffd17e,p*.541)
 field(v,X,Y,halo[0]*.869,halo[1]*.74,WH,p*.842)
 v.star(X,Y,35.,WH,p*.913,8.-foot.angle,1.218)
def begin(m,catpaw):
 use(m)
 old=desk.blank
 def coated(v,t,strength):
  m=mark[0]
  if m is not None and 96.493<t<97.56:
   with v.at():
    v.clip(-373.,-416.,746.,746.,1.)
    reflect(v,t,m,strength)
  old(v,t,strength)
 desk.blank=coated
 if catpaw:
  original=imprint.Foot
  class Palm(original):
   def draw(self,v,shadow=True):
    if mark[0] is None or not 97.19<v.t<97.54:return super().draw(v,shadow)
    outline,seams=self.contours()
    p=shape(*outline)
    if shadow:self.cast(v,p)
    with v.at(self.x,self.y,self.sx,self.angle,self.sy):
     v.path(p,0xfffff3e2)
     with v.at():
      v.clipshape(p)
      gradient(v,(-122.,-108.),(153.,308.),[op(WH,.419),op(C,0.),op(0xffedc3a0,.327)],[.0,.427,1.])
      field(v,-87.,-86.,177.,116.,0xffffda94,.134)
      field(v,2.,-166.,230.,116.,0xffff7446,.068*self.bear)
      heel(v,v.t,mark[0],self)
     edge(v,p,-19.-4.*self.bear,-4.,0xff9cacc7,.262)
     edge(v,p,11.,10.,0xffffdb9b,.416)
     v.path(p,N,11.65)
     for i,z in enumerate(seams):self.seam(v,z,i)
  imprint.Foot=Palm
def install():
 begin(tests[11],'conch28_plant' in imprint.Foot.__module__)
