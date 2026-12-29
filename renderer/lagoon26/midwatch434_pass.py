"""A few people are getting home. The blue balcony and the red tile roof at dawn
are seen from the far side of the bay now. Light the room behind the right arch last.
"""
from functools import lru_cache,wraps
from dataclasses import dataclass
import math
import promenade235
from paper import S,sk,mix,polygon,Paper,rect4,sampler
import cv2,numpy as np
from relay import pool,wavelet
import nightquay as streets
import ns_harbor as port
import lunawater35 as sea

@dataclass(frozen=True)
class House:
 key:str
 mid:float
 lintel:float
 scale:float
 color:int
 depth:float
 orientation:float=.18

@dataclass(frozen=True)
class Study:
 k:float=1.
 fill:float=1.
 flare:float=1.
 angle:float=0.
 back:float=0.
 pink:float=.7
 lift:float=.0
 spill:float=1.
 lattice:float=1.
 begin:float=8279.
 ripple:float=.9
 quiet:float=1.

plan=Study(k=1.073,fill=1.192,flare=1.59,angle=.102,back=.006,
  pink=.773,lift=.27,lattice=.75,ripple=.882,spill=.505,quiet=1.71,begin=8276.)

@lru_cache(12)
def route(p):
 # near bank in the same handedness as the morning
 t=p.lift
 return tuple(House(*z)for z in (
  ('harbour',-10.,26.,.55,3,.57),
  ('porch',93.,29.,.39,2,.50),
  ('salt',149.,27.,.52,1,.5),
  ('shutters',415.,26.,.49,1,.64),
  ('baths',543.,13.,.415,2,.46),
  ('kiosk',480.,30.,.49,1,.55),
  ('gong',123.+7.*t,75.-t,.624,2,.286),
  ('hotel',45.,35.,.701,2,.18),
  ('west bend',120.-3.*t,25.+t,.531,3,.17),
  ('tree02',158.-5.*t,44.+2.*t,1.137,1,.14),
  ('tree01',331.+4.*t,48.+4.*t,1.17,1,.14),
  ('west turn',458.-6.*t,23.,.47,2,.21),
  ('post',504.,18.,.454,3,.32),
  ('quay',378.-4.*t,36.,.5,1,.19),
  ('linen',288.+7.*t,39.,.606,2,.16),
  ('terrace',213.+4.*t,57.,.739,3,.128),
  ))
@lru_cache(1)
def facades():
 s={}
 for b in promenade235.scene('R',True):
  def relative(q):
   x,y,z=tuple((a-d)/b.amp for a,d in zip(q,b.base))
   return x,y,z
  s[b.site.key]=tuple((k,tuple(relative(q) for q in points))for k,points in b.faces)
 return s
def moment(p,f):
 return (S(f,p.begin-22.,p.begin-3.),S(f,p.begin+1.,p.begin+21.),S(f,p.begin+24.,p.begin+49.))
def keylight(h,tag,x,z,n):
 k=h.key
 if tag=='shade' and not (k in ('quay','terrace','linen','hotel') and n%3==0):return None
 floor=round((-z-26.)/34.)
 if k=='terrace' and tag=='arch':
  if floor==0 and x>10.:return (3,1.)
  if floor==0 and x<-8.:return (0,.29)
  if floor==1 and x<-8.:return (2,.796)
  if floor==1 and abs(x)<11.:return (0,.26)
  return None
 if k=='gong' and tag=='arch':return (0,.52)
 if k=='linen' and tag=='pane' and x<0.:return (0,.47)
 if k=='quay' and tag=='pane' and x>0.:return (1,.77) if floor==0 else None
 if k=='hotel' and floor==0 and tag=='pane':return (0,.64 if x<-6. else .29)
 if k=='west bend' and floor==0 and tag=='pane' and x<-6:return (0,.79)
 if k=='west bend' and floor==0 and tag=='pane' and x>5.:return (0,.41)
 if k=='post' and x<5.:return (0,.31)
 if k=='west turn' and x>5.:return (0,.77)
 return None

@lru_cache(12)
def blocks(p,below=False):
 results=[]
 for i,h in enumerate(route(p)):
  b=h.key
  ink=[0xff162448,0xff162951,0xff1e376d,0xff193268][h.color]
  fog=h.depth*.799
  def distant(c):return mix(c,0xff355796,fog)
  side=distant(mix(ink,0xff091941,.437))
  face=distant(mix(ink,0xff32529c,.18))
  gable=distant(0xff132349)
  edge=distant(0xff31529a)
  roof=distant(0xff2a4784)
  if b in ('linen','gong','west turn'):roof=mix(roof,0xffae5258,p.pink*(1.-fog*.5))
  if b=='terrace':roof=distant(0xff345ba0)
  blue=distant(0xff0e1d41)
  iron=distant(0xff111f48)
  work=dict(wall=face,wall_e=side,lip_e=side,lip=iron,lip_t=edge,
   bar=iron,iron=iron,iron_e=iron,bar_e=iron,ridge=gable,ridge_e=side,
   roof_e=distant(mix(roof,0xff1b2744,.464)),roof=roof,slope=roof,sol=distant(0xff14234b),pine=distant(0xff142452),
   shade=blue,pane=blue,arch=blue,brick=iron,brick_t=side,brick_e=side,gleam=edge)
  s=h.scale*p.k
  a=h.orientation+p.angle
  c=math.cos(a);sn=math.sin(a)
  def proj(pt):
   x,y,z=pt
   u=x*c+y*sn
   v=y*c-x*sn
   # Project onto a second, inverted camera behind the water plane.
   # Both cameras share the quay line. Under the balcony we see the
   # bottom of the lip, and a little less of the red and slate tiles.
   slope=-.041 if below else .047+p.back
   return (h.mid+u*s,-h.lintel*p.k-z*s-v*slope*s)
  parts=[]
  for n,(tag,vs) in enumerate(facades()[b]):
   if tag.endswith('_e') and tag!='roof_e' and vs[0][0]<-2:continue
   if tag in ('iron_e','bar_e') or (below and tag=='lip_t'):continue
   points=tuple(proj(pt) for pt in vs)
   if min(y for x,y in points)>-2.7:continue
   if tag in ('arch','pane','shade','sol') and max(y for x,y in points)>-3.6:continue
   lit=None
   if tag in ('shade','pane','arch'):
    x,y,z=vs[0];lit=keylight(h,tag,x,z,n)
    if tag in ('shade','pane','arch') and h.mid<410. and max(y for x,y in points)>-6.1:continue
    if max(y for x,y in points)>-4.:lit=None
   parts.append((tag,points,work[tag],lit,n))
  results.append((h,parts))
 return results

def inks(h,tag,xy,lit,tune,p,j):
 k,a=lit
 x0,x1=[x for x,y in xy[:2]]
 x=(x0+x1)*.5
 y0=min(y for x,y in xy)
 y1=max(y for x,y in xy)
 hot=(k>0 or h.key in ('gong','west turn','west bend') or h.key=='hotel' and a>.5)
 w=a*tune[k]*p.fill*(1.-.33*h.depth)
 glass=(0xffffae58,0xffffedb5) if hot else (0xff7196da,0xffcee4ff)
 if k==3:glass=(0xffed9a5a,0xffffedb9)
 size=abs(x1-x0)
 return x,(y0+y1)*.5,w,size,hot,glass,k
def village(v,p,tune,below=False):
 lamps=[]
 with v.at():
  v.clip(-166.,-205.,850.,205.)
  for h,parts in blocks(p,below):
   for tag,xy,col,lit,n in parts:
    v.poly(xy,col)
    if lit:
     x,y,w,L,hot,glass,k=inks(h,tag,xy,lit,tune,p,n)
     if w<=0.:continue
     glow=min(1.,w*p.flare)
     lamp=0xffffbd66 if hot else 0xff99c3ff
     hotpeak=.35*glow if k==3 else .0
     pool(v,x,y,L*2.37,L*2.71,lamp,min(1.,w*p.flare*.68)*(.392+hotpeak if hot else .179))
     if k==3:pool(v,x,y,L*4.91,L*5.37,0xffef8456,glow*.18)
     paint=sk.Paint(AntiAlias=True,Alphaf=min(1.,w))
     paint.setShader(sk.GradientShader.MakeLinear([(x,y-L*.67),(x,y+.46*L)],list(glass)))
     v.c.drawPath(polygon(xy),paint)
     if tag=='arch' and h.key!='gong':
      v.line(x,y-L*.65,x,y+L*.66,col,.77,.68*p.lattice*min(w*4.,1.))
     if k==3:
      v.line(x-L*.428,y+L*.762,x+L*.492,y+L*.762,0xffffcd80,1.54,.762*glow)
     lamps.append((x,-y,w,L,hot,lamp,k))
    if tag=='slope' and h.key in ('terrace','linen','quay','west turn'):
     a,b,c,d=xy
     v.line(*c,*d,0xff8cb0ea,1.12,.54)
     v.line(*a,*b,0xff657ebc,.89,.44)
    if tag=='ridge' and len(xy)==4 and abs(xy[0][1]-xy[1][1])>6.:
     v.line(*xy[0],*xy[1],0xff789bd3,1.04,.46 if xy[0][0]<xy[1][0] else .26)
    if tag=='sol' and h.key=='gong' and len(xy)>5:
     x=.5*(xy[0][0]+xy[-1][0]);y=.5*(xy[0][1]+xy[-1][1])
     v.dot(x,y+.92,1.25,col,.99)
    if tag=='lip_t' and h.key=='terrace' and min(y for x,y in xy)<-10.:
     a,b,c,d=xy
     def pos(ax,bx,k):
      return tuple(u+(v-u)*k for u,v in zip(ax,bx))
     v.poly((pos(a,b,.77),pos(a,b,.95),pos(d,c,.92),pos(d,c,.74)),0xffffd880,.0,.77*tune[3])
  v.box(-144.,-5.8,545.,1.5,0xff6686c7,.0,.46)
  v.box(-144.,-5.,551.,5.,0xff14274f)
  v.box(-144.,-3.,724.,4.,0xff13274d)
  v.box(-147.,-3.48,727.,1.,0xff7199c9,.0,.41)
 return lamps

@lru_cache(16)
def negative(p,idx):
 # The reflected skyline is sampled from below. A light which is occluded
 # in this view cannot add a hot window to the middle of the harbour.
 w,h=704*2,136*2
 data=np.zeros((h,w,4),np.uint8)
 info=sk.ImageInfo.Make(w,h,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 out=sk.Surface.MakeRasterDirect(info,data,w*4)
 cv=out.getCanvas()
 cv.scale(2.,-2.);cv.translate(48.,.0)
 v=Paper(cv)
 tune=(1.,)+tuple(float(0<i<=idx)for i in range(1,4))
 village(v,p,tune,True)
 image=cv2.GaussianBlur(data,(13,5),sigmaX=3.94,sigmaY=1.49,borderType=cv2.BORDER_REPLICATE)
 return image
@lru_cache(1)
def grid():
 x=(np.arange(336,dtype=np.float32)[None,:]+.5)*2.-35.
 y=(np.arange(290,dtype=np.float32)[:,None]+.5)*.5
 # A little wider between peaks, towards the lens.
 phi=9.92*(np.sqrt(68.+y)-np.sqrt(68.))
 return x,y,phi
@lru_cache(7)
def echo(u,p,tune):
 x,y,ph=grid()
 # y is close to the quay. Screen-aligned wave facets carry a moving patch
 # of roof, then turn their face back to the sky as they rise.
 db=ph*.71+x*.0093-1.19*u+.63*np.sin(.044*x+u*1.27)
 r1=np.sin(db+.51*np.cos(db*.64+.02*x-u*.43))
 r2=np.cos(.94*ph-.019*x+u*2.13+.262*np.sin(.079*x+db))
 r3=np.cos(1.86*ph+.0396*x-1.85*u+1.66*np.cos(db*.51))
 tilt=.62*r1+.39*r2+.23*r3+.175*np.sin(1.11*db+1.645*u+.067*ph)
 drift=.51*np.cos(.81*db+u*.717)+.28*r1+.41*np.sin(db*.92-u*2.33)+.31*r3
 blend=1.-np.exp(-.102*y)
 xx=x+(1.7+.117*y)*drift*blend*p.quiet
 yy=y*.97+(5.31+.137*y)*blend*tilt*p.quiet
 wmap=((xx+48.)*2.-.5).astype(np.float32)
 hmap=(yy*2.-.5).astype(np.float32)
 idx=sum(z>=1. for z in tune)
 art=negative(p,idx)
 for j,k in enumerate(tune):
  if 0.<k<1.:
   art=cv2.addWeighted(art,1.-k,negative(p,j+1),k,0.)
 marks=cv2.remap(art,wmap,hmap,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
 clarity=1.-np.clip((y-22.)/95.,0.,1.)
 foam=.56+.44*np.cos(db*.52-tilt*.84)
 haze=1.-np.clip((x-466.)/130.,0.,1.)*.92
 brightness=np.clip(p.spill*clarity*haze*(1.-blend*(.56-.47*foam)),0.,.94)
 marks*=brightness[:,:,None]
 bitmap=np.uint8(marks+.5)
 return sk.Image.fromarray(bitmap,colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType,copy=True)
def cast(v,f,p,lamps):
 u=(f-8170.)/60.
 img=echo(u,p,moment(p,f))
 v.c.drawImageRect(img,rect4(-35.,0.,672.,145.),sampler("linear"))
 for i,(x,y,val,size,hot,lamp,k) in enumerate(lamps):
  a=val*p.ripple*(1.23 if k==3 else (.94 if hot else .56))
  pool(v,x,y*.61,14.,y*1.33,lamp,a*.224)
  for j in range(9):
   z=(j+.5)/9.
   m=.81*x+2.4*j
   w=(3.83+.34*math.sin(1.1*j+x*.065))*u+10.*math.sin(m)
   op=(.54+.437*math.cos(.74*w))*(1.-.39*z)
   wavelet(v,x+(2.1+z*8.9)*math.sin(w*.528),5.+z*y*1.47+2.24*math.cos(w),
     max(2.,size*.73)+(2.+z*5.)*op,1.84+z*.92,lamp,a*op*.47)

def install():
 old=port.lagoon
 if getattr(old,'_hg434',False):return
 from contextvars import ContextVar
 state=ContextVar('lane434',default=None)
 first=streets.hamlet
 @wraps(first)
 def street(v,u,h):
  frame=state.get()
  if frame is None:return first(v,u,h)
  frame[0]=True
  p=plan
  f=v.t*60.
  with v.at(-u*4.2,h):
   lights=village(v,p,(1.,)+moment(p,f))
   cast(v,f,p,lights)
 def under(fn):
  @wraps(fn)
  def glitter(v,*args,**kw):
   # The existing four slivers per roof belong to the old village.
   # The moon trail and the lighthouse are outside this span.
   phase=state.get()
   if phase is None or not phase[0]:return fn(v,*args,**kw)
  return glitter
 @wraps(old)
 def water(v,q):
  if not 8151.25<q.t*60.<8467.:return old(v,q)
  token=state.set([False])
  try:return old(v,q)
  finally:state.reset(token)
 water._hg434=True
 streets.hamlet=street
 port.wavelet=under(port.wavelet)
 sea.wavelet=under(sea.wavelet)
 port.lagoon=water
