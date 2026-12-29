"""The same arc tucks in the sleeper and closes the eyelid.

Intervals are on the film's 60 Hz clock. The matte travels independently of
the small pendulum, and is drawn in the rolling cradle's local coordinates.
Keep the original strokes, pose rig, exposed sky, wire and star.
"""
import numpy as np
from paper import sk,S,lerp,pm
import eyedream as eye
from moonpaw import xy
P=eye.P
def contour(m,t):
 h=eye.center(t,m)
 bottom,top=eye.contours(t,m,h)
 return top-xy(h-m.hub)
def half(y,d):
 q=y.copy();q[:,1]+=d
 z=sk.Path()
 z.addPoly([(95.,1111.),(95.,q[0,1]),*map(tuple,q.tolist()),(1038.,q[-1,1]),(1038.,1111.)],True)
 return z
def paint(v,path,c,gain):
 if gain<.001:return
 p=sk.Paint(pm(c,gain))
 p.setBlendMode(sk.BlendMode.kSrcATop)
 v.c.drawPath(path,p)
def glow(v,y,d,run):
 # A single coloured strip on the lit side. Do not print stacked
 # bands over the dark ink. Tie the light to the turning hem.
 n=len(y);m=16
 sep=np.linspace(0.,1.,m+1)
 warm=sep*sep*(3.-2.*sep)
 vertices=np.repeat(y[None,:,:],m+1,axis=0)
 vertices[:,:,1]+=d[None,:]+2.-run[None,:]*(1.-sep[:,None])
 offset=(np.arange(n-1)+n*np.arange(m)[:,None]).reshape(-1,1)
 indices=(offset+np.array([0,1,n,n,n+1,1])[None,:]).reshape(-1).tolist()
 colour=[((P&0xffffff)|(int(round(255.*a))<<24))for a in warm for j in range(n)]
 strip=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,list(map(tuple,vertices.reshape(-1,2).tolist())),None,colour,indices)
 mat=sk.Paint(Color=0xffffffff)
 mat.setBlendMode(sk.BlendMode.kSrcATop)
 v.c.drawVertices(strip,mat)

def lift(v,m,t,oldkit):
 f=t*60.
 if f>=9236.98:return
 # Handoff into the existing animated inside contour of the eyelid.
 arc0=contour(m,t)
 arc=arc0.copy()
 x=arc0[:,0]-m.hub.real
 j=np.arange(len(x))/(len(x)-1.)
 sides=np.sin(j*np.pi)
 weight=S(f,9219.29,9230.5)*(1.-S(f,9230.5,9236.98))
 centre=96.-68.*S(f,9230.5-4.23,9230.5+3.35)
 mag=156.*weight*sides**1.614*np.exp(-.5*((x-centre)/143.)**2)
 mag+=10.*weight*sides**1.4*np.exp(-.5*((x-103.)/86.)**2)
 spread=np.exp(-.5*((x-79.)/78.)**2)
 lapped=S(f,9222.1,9227.1)*(1.-S(f,9227.1,9231.33))
 mag+=27.*lapped*spread*sides**1.61
 arc[:,1]-=mag
 if weight>.0003:
  v.poly([tuple(k)for k in arc]+[tuple(k)for k in (arc0+[0.,1.26])[::-1]],P)

 # Reach the curled tail from below. Keep the tips of the fingers
 # around the thread until the star breaks free. C1 on both sides.
 u=np.clip((x+83.)/157.,0.,1.)
 left=u*u*(3.-2.*u)
 g=np.clip((259.-x)/198.,0.,1.)
 right=1.-(1.-.42)*(1.-g*g*(3.-2.*g))
 swift=left*right
 begin=9220.41-8.8*swift
 frac=np.clip((f-begin)/(9233.21-.77*swift-begin),0.,1.)
 frac+=(1.-frac)*frac*frac*1.8*np.exp(-.5*((x-21.)/72.)**2)
 frac=np.minimum(frac,1.)
 overlap=267.*(1.-frac*frac*(3.-2.*frac))
 # The far rim curves steeply under the back. Start well clear of it.
 delay=np.clip((x-188.)/89.,.0,1.)
 overlap+=93.*delay*delay*(3.-2.*delay)*(1.-S(f,9217.62,9223.57))
 q=S(f,9221.31,9244.52)
 tilt=q*(.972+.028*q)+105./302.*S(f,9228.51,9234.1)

 # Pin the occluder to the moving moon. The cat is drawn once. Warm the
 # last few pixels of fur directly, with no transparency through the face.
 if f<9233.92:
  with v.at():
   v.clipshape(half(arc,overlap-.3),True)
   v.c.saveLayer(sk.Rect.MakeLTRB(92.,20.,1039.,961.),None)
   with v.at(*xy(m.hub+complex(15.,302.)*tilt),lerp(1.,.853,q),15.5*tilt):
    v.c.translate(*xy(-m.hub))
    with v.at(*xy(m.hub),1.,m.roll):
     oldkit(v,m)
   if f>9223.:paint(v,sk.Path.Rect(sk.Rect.MakeLTRB(90.,0.,1037.,930.)),P,.096*S(f,9223.,9230.))
   z=S(f,9221.18,9224.77)
   run=34.*(1.-z)+(72.+.63*42.*spread*lapped)*z-5.*.56*z
   edge=overlap-.81*47.+run*.5
   glow(v,arc,edge,run)
   paint(v,half(arc,edge+1.74),P,1.)
   v.end()
 if weight>.0003:
  z=sides**2
  top=arc.copy()
  top[:,1]+=6.*z
  part=arc.copy()
  part[:,1]+=(10.+10.*np.exp(-.5*((x-centre)/111.)**2))*z
  inside=.5*(overlap-.52*47.+np.sqrt(81.+(overlap-.52*47.)**2))
  gloss=np.exp(-.5*((x-41.+117.*S(f,9225.8,9232.1))/142.)**2)
  top[:,1]+=inside*.93+gloss*3.
  part[:,1]+=inside*.93+gloss*3.
  a=weight*.48*S(f,9220.2,9224.91)
  v.poly([tuple(k)for k in top]+[tuple(k)for k in part[::-1]],0xfffff4ce,a=a)

def install():
 if getattr(eye.amber,'_warmtuck',False):return
 import moonpaw,oa_cradle
 oldkit=moonpaw.kit
 original=eye.amber
 underlying=eye.crescent
 def kit(v,m):
  if not 9217.21<v.t*60.<=eye.BEGIN*60.:return oldkit(v,m)
  with v.at(0.,0.,1.,-m.roll):
   v.c.translate(*xy(-m.hub))
   lift(v,m,v.t,oldkit)
 def amber(v,m,u,t):
  if not eye.BEGIN<t<153.907:return original(v,m,u,t)
  if t<153.746:oa_cradle.cradle(v,m,m.hub,371.,u)
  lift(v,m,t,oldkit)
 def lower(v,t,m,hub,x,y):
  underlying(v,t,m,hub,x,y)
  if 153.907<=t and t*60.<9236.98:
   with v.at(*xy(hub-m.hub)):
    lift(v,m,t,oldkit)
 amber._warmtuck=True
 moonpaw.kit=kit
 eye.amber=amber
 eye.crescent=lower
