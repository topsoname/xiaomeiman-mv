"""Clock, vectors, typography, cels. All locations in 1920 by 1080 design units."""
import skia as sk
from pathlib import Path
from math import pi,sin,cos,radians,atan2,degrees,hypot,sqrt,tau,floor,ceil,exp,atan
import random,functools,contextlib,os
import numpy as np
from functools import lru_cache
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
CHECK=ROOT/'build'
W,H=1920,1080
B=60/77
T0=.482
END=214.201
FPS=60
# Four printing plates: midnight, warm white, ponceau and cornflower.
N=0xFF152749; C=0xFFFFF8EA; R=0xFFFA513A; U=0xFF4773DE
D=0xFF101C3E; L=0xFFBAD8F4; J=0xFF86B9ED; P=0xFFFFCD68
F=0xFFFFB59D; X=0xFFFAE8D1; WH=0xFFFFFFFF
# Small display type printed over sky blue needs slightly denser ink.
R_ON_SKY=0xFFD73C2A; U_ON_SKY=0xFF426FD6
def sat(v): return max(0.,min(1.,v))
def lerp(a,b,u):return a+(b-a)*u
def mix(a,b,u):
 u=sat(u)
 return 0xff000000+sum(round(lerp((a>>s)&255,(b>>s)&255,u))<<s for s in (16,8,0))
def res(t,a,b):return sat((t-a)/(b-a)) if b!=a else float(t>=b)
def sc(x): x=sat(x);return x*x*(3-2*x)
def S(t,a=0.,b=1.):return sc(res(t,a,b))
def ease(x):return (1-cos(pi*sat(x)))*.5
def out(x):return 1-(1-sat(x))**3
def arrive(t,a=0.,d=.4):return out((t-a)/d)
def pop(x,k=1.65):x=sat(x)-1;return 1+(k+1)*x**3+k*x*x
def fly(t,a=0.,d=.4,k=1.55):return pop((t-a)/d,k)
def beat(t):return (t-T0)/B
def pulse(t,rate=1,lag=0):return (.5+.5*cos(tau*((t-T0-lag)/B*rate)))**4
def event(t,start,dt=.3):return sin(pi*sat((t-start)/dt))**2
def pt(x,y,r,angle):
 a=radians(angle);return x+r*cos(a),y+r*sin(a)
def rseed(n):return random.Random(n)
def readscore():
 q={}
 for ln in (HERE/'score.txt').read_text('utf-8').splitlines():
  if not ln.strip() or ln.startswith('#'):continue
  key,words,*times=ln.split();ts=list(map(float,times))
  assert len(ts)==len(words)+1 and ts==sorted(ts),(key,words,ts)
  q[key]=(words,ts)
 return q
Q=readscore()
@lru_cache(None)
def face(style):
 if style=='smile':return face('s800')
 if style in ('mono','monob','roman','ital','romanb'):
  win=Path(os.environ.get('WINDIR',''))/'Fonts'/dict(mono='consola.ttf',monob='consolab.ttf',roman='GARA.TTF',ital='GARAIT.TTF',romanb='GARABD.TTF')[style]
  if os.name=="nt" and win.is_file():return sk.Typeface.MakeFromFile(str(win))
  return face(dict(mono='s500',monob='s700',roman='m500',ital='m600',romanb='m800')[style])
 src='NotoSerifSC' if style.startswith('m') else 'NotoSansSC'
 wt=int(style[1:])
 f=sk.Typeface.MakeFromFile(str(HERE/'type'/f'{src}.ttf'))
 v=sk.FontArguments.VariationPosition
 c=v.Coordinates([v.Coordinate(0x77676874,wt)])
 a=sk.FontArguments().setVariationDesignPosition(v(c))
 return f.makeClone(a)
@lru_cache(None)
def font(style):
 f=sk.Font(face(style),256)
 f.setSubpixel(True);f.setHinting(sk.FontHinting.kNone);f.setLinearMetrics(True)
 return f
@lru_cache(None)
def glyph(ch,style):
 f=font(style)
 i=f.textToGlyphs(ch)[0]
 if i==0:raise ValueError('missing glyph '+ch+' '+style)
 path=f.getPath(i)
 if path is None or path.isEmpty():return None,0,0,0
 b=path.computeTightBounds()
 return path,(b.left()+b.right())*.5,(b.top()+b.bottom())*.5,b.width()
@lru_cache(None)
def imagefile(name):
 i=sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(str(HERE/'art'/(name+'.png'))))
 if i is None:raise FileNotFoundError(name)
 return i.makeRasterImage()
# Reassign a whole ink palette with a linear compositing matrix.
@lru_cache(60)
def plates(n,r,c):
 def rgb(v):return [((v>>k)&255)/255 for k in [16,8,0]]
 inp=np.asarray([rgb(i) for i in (0x162649,0xFF573D,0xFFF5E5)],float)
 goal=np.asarray([rgb(i) for i in (n,r,c)],float)
 matrix=np.linalg.solve(inp,goal).T
 return sk.ColorFilters.Matrix([*matrix[0],0,0,*matrix[1],0,0,*matrix[2],0,0,0,0,0,1,0])
def rect4(x,y,w,h):return sk.Rect.MakeXYWH(x,y,w,h)
def xywh(x,y,w,h):return rect4(x-w/2,y-h/2,w,h)
@lru_cache(512)
def paint(c,sw=0):
 p=sk.Paint(Color=int(c),AntiAlias=True)
 if sw>0:
  p.setStrokeWidth(sw);p.setStyle(sk.Paint.kStroke_Style);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def op(c,a):
 if a>=1:return c
 return (c&0xffffff)|(round(255*sat(a))<<24)
def pm(c,a=1,sw=0):return paint(op(c,a),sw)
def shape(*ops):
 p=sk.Path()
 for e in ops:
  if len(e)==2:
   if p.isEmpty():p.moveTo(*e)
   else:p.lineTo(*e)
  elif len(e)==4:p.quadTo(*e)
  elif len(e)==6:p.cubicTo(*e)
  elif len(e)==0:p.close()
 return p
def polygon(pts):
 p=sk.Path()
 if len(pts):
  p.moveTo(*pts[0])
  for xy in pts[1:]:p.lineTo(*xy)
 return p
@lru_cache(16)
def sampler(quality):
 if quality=='best':return sk.SamplingOptions(sk.CubicResampler.CatmullRom())
 if quality=='high':return sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)
 return sk.SamplingOptions(sk.FilterMode.kLinear)
class Paper:
 def __init__(self,cv,t=0,scale=1):
  self.c=cv;self.t=t;self.k=scale;self.b=beat(t);self.p=pulse(t)
 def push(self,x=0,y=0,s=1,r=0,v=None):
  c=self.c;c.save()
  if x or y:c.translate(x,y)
  if r:c.rotate(r)
  if s!=1 or v!=None:c.scale(s,s if v==None else v)
 def end(self): self.c.restore()
 @contextlib.contextmanager
 def at(self,x=0,y=0,s=1,r=0,v=None):
  self.push(x,y,s,r,v)
  try:yield self
  finally:self.end()
 def clip(self,x,y,w,h,r=0):
  b=rect4(x,y,w,h)
  if r:self.c.clipRRect(sk.RRect.MakeRectXY(b,r,r),True)
  else:self.c.clipRect(b,False)
 def disc(self,x,y,r,inv=False):
  p=sk.Path();p.addCircle(x,y,max(.001,r))
  self.c.clipPath(p,sk.ClipOp.kDifference if inv else sk.ClipOp.kIntersect,True)
 def clipshape(self,p,inv=False):self.c.clipPath(p,sk.ClipOp.kDifference if inv else sk.ClipOp.kIntersect,True)
 def all(self,c,a=1):
  self.c.drawPaint(pm(c,a))
 def box(self,x,y,w,h,c,r=0,a=1,sw=0):
  if w<=0 or h<=0 or a<=0:return
  rp=rect4(x,y,w,h)
  if r:self.c.drawRoundRect(rp,r,r,pm(c,a,sw))
  else:self.c.drawRect(rp,pm(c,a,sw))
 def sq(self,x,y,w,h,c,r=0,a=1,sw=0):self.box(x-w/2,y-h/2,w,h,c,r,a,sw)
 def dot(self,x,y,r,c,a=1,sw=0):
  if r>0 and a>0:self.c.drawCircle(x,y,r,pm(c,a,sw))
 def oval(self,x,y,w,h,c,a=1,sw=0):
  if w>0 and h>0 and a>0:self.c.drawOval(xywh(x,y,w,h),pm(c,a,sw))
 def arc(self,x,y,r,begin,span,c,w,a=1):
  if r>0 and span and w>0:self.c.drawArc(xywh(x,y,2*r,2*r),begin,span,False,pm(c,a,w))
 def line(self,x,y,X,Y,c,w=3,a=1):
  if a>0 and w>0:self.c.drawLine(x,y,X,Y,pm(c,a,w))
 def path(self,p,c,sw=0,a=1):
  if a>0:self.c.drawPath(p,pm(c,a,sw))
 def curve(self,ops,c,sw=0,a=1):self.path(shape(*ops),c,sw,a)
 def poly(self,points,c,sw=0,a=1,close=False):
  p=polygon(points)
  if close:p.close()
  self.path(p,c,sw,a)
 def trace(self,p,t,c,w,a=1,tail=0):
  pmr=sk.PathMeasure(p,False);l=pmr.getLength();s=sk.Path()
  pmr.getSegment(l*sat(tail),l*sat(t),s,True)
  self.path(s,c,w,a)
 def cross(self,x,y,r,c,a=1,w=2):
  self.line(x-r,y,x+r,y,c,w,a);self.line(x,y-r,x,y+r,c,w,a)
 def bar(self,x,y,n,theta,c,w,a=1):
  if n<=0:return
  x1,y1=pt(x,y,n/2,theta)
  self.line(x1,y1,2*x-x1,2*y-y1,c,w,a)
 def star(self,x,y,rad,c=R,a=1,r=0,thin=.95):
  if rad<.01 or a<=0:return
  self.push(x,y,rad/100,r,rad*thin/100)
  self.curve([(0,-100),(12,-24,24,-12,100,0),(24,12,12,24,0,100),(-12,24,-24,12,-100,0),(-24,-12,-12,-24,0,-100),()],c,0,a)
  self.end()
 def flower(self,x,y,r,c=R,inside=C,spin=0,a=1,open=1):
  if r<.1 or a<=0:return
  self.push(x,y,r,spin)
  for i in range(5):
   self.oval(0,-.48*open,.695,1.06*max(.1,open),c,a)
   self.c.rotate(72)
  if inside:self.dot(0,0,.224,inside,a)
  self.end()
 def art(self,name,x,y,h,ax=.5,ay=1,deg=0,flip=False,a=1,inks=None,sil=None,quality='linear'):
  if h<.3 or a<=0:return
  img=imagefile(name);w=img.width()*h/img.height()
  p=sk.Paint(AntiAlias=True);p.setAlphaf(sat(a))
  if sil is not None:p.setColorFilter(sk.ColorFilters.Blend(sil,sk.BlendMode.kSrcIn))
  elif inks is not None:p.setColorFilter(plates(*inks))
  self.push(x,y,-1 if flip else 1,deg,1)
  self.c.translate(-ax*w,-ay*h)
  if quality=='linear' and h*self.k>img.height()*1.07:quality='best'
  from motion import draw_cel
  if not draw_cel(self,name,img,w,h,p,sampler(quality),flip):
   self.c.drawImageRect(img,rect4(0,0,w,h),sampler(quality),p)
  self.end()
 def char(self,ch,x,y,sz,c,style='m900',a=1,r=0,sw=0,sx=1,sy=1,slant=0):
  if sz<1 or a<=.001 or ch.isspace():return
  p,cx,cy,_=glyph(ch,style)
  if not p:return
  size=sz*(1.1 if style=='smile' else 1)/256
  self.push(x,y,size*sx,r,size*sy)
  if slant:self.c.skew(slant,0)
  self.c.translate(-cx,-cy)
  self.path(p,c,sw/size if sw else 0,a)
  self.end()
 def word(self,text,x,y,sz,c=N,style='m900',gap=1.06,a=1,r=0,sw=0,align=0,vert=False,**kw):
  advance=sz*gap
  self.push(x,y,1,r)
  for i,ch in enumerate(text):
   d=(i-(len(text)-1)*(1+align)*.5)*advance
   self.char(ch,0 if vert else d,d if vert else 0,sz,c,style,a,sw=sw,**kw)
  self.end()
 def latin(self,text,x,y,sz,c=N,style='mono',spacing=.1,a=1,r=0,align=0):
  if a<=.001 or sz<1:return
  f=font(style);scale=sz/256;w=f.measureText(text)+(len(text)-1)*256*spacing
  self.push(x,y,scale,r)
  off=-(1+align)*w/2
  if not spacing:self.c.drawString(text,off,77,f,pm(c,a))
  else:
   for ch in text:
    self.c.drawString(ch,off,77,f,pm(c,a));off+=f.measureText(ch)+spacing*256
  self.end()
 def sing(self,key,x,y,sz,c=N,style='m900',gap=1.04,start=0,stop=None,vert=False,r=0,align=0,delay=0,how='bloom',a=1,sw=0,accent=None,amplitude=1,lead=.15,pace=1,off=0,base=0,slant=0):
  text,times=Q[key]
  if stop==None:stop=len(text)
  label=text[start:stop];count=len(label)
  self.push(x,y,1,r)
  for j,ch in enumerate(label):
   i=start+j
   ahead=lead[j] if isinstance(lead,(list,tuple)) else lead
   t=(self.t-times[start]-(times[i]-times[start])*pace-delay)+ahead
   if t<=0 and not base:continue
   h=sz*gap*(j-(count-1)*(1+align)*.5)
   ox,oy=(0,h) if vert else (h,0)
   u=arrive(t,0,.33);k=fly(t,0,.34,1.55);opacity=(base+(1-base)*S(t,0,.135))*a
   ang=0;z=1;sx=sy=1
   if how=='bloom':
    z=.72+.28*k;oy+=sz*.20*(1-k)*amplitude;ang=(1-k)*(-9 if j%2==0 else 9)
   elif how=='rise':
    oy+=sz*.48*(1-u)*amplitude
   elif how=='hit':
    z=1+.4*(1-u)*amplitude;ang=(1-u)*(-6 if j%2==0 else 5)
   elif how=='drift':
    ox+=sz*.5*(1-u)*amplitude;oy+=sz*.09*sin((self.t-times[i])*3)*S(t,0,.7)
   elif how=='stamp':
    z=1+.7*(1-u);opacity=a*S(t,0,.07)
   elif how=='float':
    oy+=sz*(.35*(1-u)+.08*sin(t*3.7));ang=5*cos(t*3.7);z=.84+k*.16
   elif how=='flip':
    sy=max(.02,k)
   elif how=='pop':
    z=max(.001,k);ang=(1-u)*-20
   elif how=='track':
    ox+=sz*.43*(1-u)
   elif how=='pulse':
    z=1+.135*event(t,.0,.36)
   if isinstance(c,(tuple,list)):ic=c[j%len(c)]
   else:ic=c
   if accent is not None:ic=mix(ic,accent,event(t,0,.38))
   self.char(ch,ox,oy+off,sz*z,ic,style,opacity,ang,sw,sx,sy,slant)
  self.end()
def setup(w=1920):
 h=round(w*9/16);data=np.empty((h,w,4),np.uint8)
 surface=sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(w,h,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType),data,4*w)
 cv=surface.getCanvas();cv.scale(w/1920,w/1920)
 return data,surface,cv
