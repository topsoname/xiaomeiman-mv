"""Look through the enamel flower before the first click.
Five independently tilted facets draw one last view of the shore.
The pivots and withdrawal come from the Blender unit in the same folder.
The little red pin is the existing lit miniature, unchanged.
"""
from paper import *
from rp_tint import field,gradient,edge
from brises import wash
from functools import wraps,lru_cache
from copy import copy
from pathlib import Path
import numpy as np,hashlib,json
import firstroll as lens
import petalblank253 as rail
import stormpetrel34 as move,homebay,lead6_tide as tide
from wings import soar
from types import FunctionType
def palette(src,**params):
 return FunctionType(src.__code__,dict(src.__globals__,**params),src.__name__,src.__defaults__,src.__closure__)
def slope(v,x0,x1,y0,y1,inks,stops):
 return tide.gradient(v,x0,x1,y0,max(1085.,y1),inks,stops)
surface=palette(tide.surface,gradient=slope)
waves=palette(tide.tide,surface=surface)

RIG='FlowerSea01'
STAMP='5c698417de655dbb7726d767c262a25e74469c7fe5410c6306b0fe8c4ba3cda8'
PROOF=1
def proof(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def read():
 home=Path(__file__).resolve().parent
 core=home/'blender'
 receipt=core/(RIG+'.json')
 assert proof(receipt)==STAMP
 d=json.loads(receipt.read_text('utf8'))
 assert d['name']==RIG and d['err']<.0002
 assert proof(core/(RIG+'.npz'))==d['table']
 with np.load(core/(RIG+'.npz'),allow_pickle=False)as x:
  assert np.array_equal(x['frame'],np.arange(-4,221)/4.)
  z=np.column_stack((x['camera'],x['source'],x['plates'].reshape(-1,80)))
 assert z.shape==(225,84)
 return z
def state(t):
 m=read()
 i=max(1.,min(222.99,t*240.+4.))
 j=int(i);f=i-j
 a,b,c,d=m[j-1:j+3]
 q=b+.5*f*((c-a)+f*((2.*a-5.*b+4.*c-d)+f*(-a+3.*b-3.*c+d)))
 return q[0],q[1:4]/np.linalg.norm(q[1:4]),q[4:].reshape(5,4,4)
def atsea(v,t):
 h=move.Shore(214.2+t,homebay.Light())
 f=.557+.122*S(t,-.4,1.07)
 hh=540.+(h.h-540.)*f;sy=540.+(h.sy-540.)*f
 for m,d in [('h',hh),('hor',hh),('sy',sy),('r',h.r*f),('f',h.f*f)]:
  object.__setattr__(h,m,d)
 object.__setattr__(h,'shore',lambda x,k=1.:960.+(x-960.)*1.514*f+9.*h.u-42.)
 homebay.sky(v,h)
 homebay.sunshine(v,h)
 tide.promontory(v,h,homebay.vapour)
 waves(v,h,homebay.water)
 with v.at():
  v.clip(.0,h.h+189.,1920.,1080.)
  gradient(v,(0.,h.h+191.),(0.,h.h+277.),[op(0xff214995,.0),op(0xff214995,.553)])
 # The strongest glint follows the swell of the actual sea.
 for j,x in enumerate((818.,1092.,1158.)):
  g=event(t,(-.201,-.029,.217)[j],(.735,.701,.653)[j])
  y=h.h+(152.,72.,98.)[j]*min(1.,f*1.16)
  v.star(x-2.*sin(t*5.+3.*j),y,(28.,23.,14.)[j]*g,WH,.963,.0,1.39)
 flight=1.-S(t,.267,.504)
 if flight and PROOF!=3:
  with wash(v,flight):
   u=t*1.042
   soar(v,971.+126.*u,187.-8.*u+5.*cos(u*6.),77.,.06+1.26*u,.662,0xff2c4c74,-5.+6.*u)
   soar(v,904.+123.*u,157.+5.*sin(u*4.),42.,-.11+1.76*u,.761,0xff446083,-2.-10.*u)
 field(v,960.,540.,225.,227.,C,.287)
def path(points):
 return shape(tuple(points[0]),*[tuple(q)for q in points[1:].reshape((-1,6))],())
blank=rail.split(rail.shape(*rail.DIAL[:2]),8)
def plate(M,L,D):
 def proj(pts):
  return pts[:,:2]*(rail.Z/(D-pts[:,2:3]))*[1.,-1.]+[960.,540.]
 normal=M[:3,2]
 top=blank@M[:3,:3].T+M[:3,3]
 back=top-normal*rail.FILM
 floor=back-(back[:,2:3]-rail.BASE)/L[2]*L
 # The chamfer faces the moving source and is brightest near grazing.
 light=M[:3,:3].T@L
 u=blank[::3,:2]@light[:2]
 weights=np.exp((u-u.max())/4.7);weights/=weights.sum()
 return path(proj(top)),path(proj(back)),path(proj(floor)),light,weights@proj(top)[::3]

def lamps(v,t):
 if t>=.705:return
 D,L,poses=state(t)
 a=1.-S(t,.19,.705)
 k=rail.Z/D
 if PROOF in (1,3,4):a=a**.629
 sets=[plate(M,L,D)for M in poses]
 face=sk.Path()
 with wash(v,a):
  field(v,960.,540.,804.,731.,P,.162)
  # Transmitted light falls on the backing paper, not on the next plate.
  for top,bottom,base,c,tip in sets:
   face.addPath(top)
   m=sk.Paint(pm(0xff945a2f,.077 if PROOF!=2 else .047))
   m.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,37.*k))
   v.c.drawPath(base,m)
  for top,bottom,base,c,tip in sets:
   m=sk.Paint(pm(0xffb56531,.066))
   m.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,13.*k))
   v.c.drawPath(bottom,m)
   v.path(bottom,mix(0xffcc9755,P,c[2]*.631),a=.691)
  with v.at():
   v.clipshape(face)
   f=.143+.857*k
   with v.at(960.*(1.-f),540.*(1.-f),f):atsea(v,t)
  # The polished lip brightens along the actual sunward arc of each cut.
  for top,bottom,base,c,tip in sets:
   v.path(top,WH,a=.273,sw=k*2.7)
   v.path(top,C,a=(1.-sat(c[2]))*.395)
   edge(v,top,-4.3*k,-6.*k,0xffa35827,.141)
   edge(v,top,3.9*k,5.1*k,WH,.766)
   if PROOF!=4:
    with v.at():
     v.clipshape(top)
     p=sk.Path(top)
     p.offset(8.1*k,10.*k)
     v.clipshape(p,True)
     field(v,*tip,135.*k,128.*k,WH,.727)
def install():
 prev=lens.sign
 @wraps(prev)
 def glint(v,t):
  if t>=1.102:return prev(v,t)
  lamps(v,t)
  x=copy(v)
  # The focus guides stop on the first sound. The old dial can then take over.
  stop=.213*S(t,.107,.624)+.787*S(t,.204,.684)
  def guide(i,j):
   return 960.+i*(720.-548.*stop),540.+j*(460.-288.*stop)
  def markers(q,c,sw=0,a=1,close=False):
   if len(q)==3 and c==N and sw==4.33:
    a=(.537+.463*S(t,.179,.579)) if t<.579 else a
    i=1. if q[1][0]>960. else -1.
    j=1. if q[1][1]>540. else -1.
    xx,yy=guide(i,j);z=54.-11.*stop
    q=[(xx-i*z,yy),(xx,yy),(xx,yy-j*z)]
   return v.poly(q,c,sw,a,close)
  def block(x0,y0,w,h,c,r=0.,a=1.,sw=0.):
   if w==71. and h==71. and c==C:
    i=1. if x0>960. else -1.
    j=1. if y0>540. else -1.
    xx,yy=guide(i,j)
    x0=xx-22.*i-35.5;y0=yy-22.*j-35.5
    a*=S(t,.56,.647)
   return v.box(x0,y0,w,h,c,r,a,sw)
  def glimmer(x,y,r,c,*args,**kw):
   if c!=N or t>.72:return v.star(x,y,r,c,*args,**kw)
  def boss(x,y,r,c,*args,**kw):
   if t<.72 and r>36. and c==R:
    if PROOF!=2:return v.dot(x,y,53.+11.*S(t,.0,.417),R,(1.-S(t,.094,.319))*.729,3.)
    return
   if c==N and t<.772:
    return v.dot(x,y,r,c,a=args[0]*S(t,.438,.736),sw=args[1])
   return v.dot(x,y,r,c,*args,**kw)
  x.poly=markers;x.star=glimmer;x.dot=boss;x.box=block
  return prev(x,t)
 lens.sign=glint
