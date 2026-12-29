"""Contact and cast: both characters in the morning light.
An object pixel, its footprint and the centre of the sun all line up
in the projected view. Clip at the near rail before the horizon pole.
"""
from paper import *
import sunwatch,windowcat,gait

# Density, distance at which the cast gives way to sky fill, ink, penumbra.
COTTON=(.238,105.,0xff65657c,3.17)
BOOTS=(.516,30.,0xff384971,1.26)
MODE=2
import hashlib
from functools import lru_cache
import cv2
cv2.setNumThreads(1)
SOFT=(.152,.477,1.351,.157)
@lru_cache(24)
def tones(length,scale):
 # A small penumbra near the point of contact opens into reflected light.
 r=(np.arange(117*scale,dtype=np.float32)+.5)[:,None]/scale
 u=np.clip(r/length,0.,1.)
 return r,(1.-u)**2*(1.+.45*u)
@lru_cache(1)
def plates():
 p=Path(__file__).parent/'blender'/'EastWindow01-matte.npz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='3234f7c1a68c273ce8ed13f4f058ae1883aadcaf84cd9ca0a34c6e1c83c6821b'
 with np.load(p)as z:
  data,mats=z['data'],z['mats']
 assert len(mats)==len(data)==1565 and data[0,0]==1017.
 return data,mats
def light(t,dy):
 feed,maps=plates()
 j=min(1563,max(0,int(t*240.-4068.)))
 w=sat(t*240.-4068.-j)
 f,x,y,sx,sy,h,z=lerp(feed[j],feed[j+1],w)
 assert abs(dy-z)<.05
 return (sx,h,h-sy,x,y,lerp(maps[j],maps[j+1],w))
def projector(sun,b,u,y,l,k):
 # Reproject using the evaluated Blender camera and actor plane.
 H=sun[5][int(b>945.)]
 A=np.array(((1./k,0.,l+.5/k),(0.,1./k,b+.5/k),(0.,0.,1.)))
 G=np.array(((k,0.,-u*k-.5),(0.,k,-y*k-.5),(0.,0.,1.)))
 M=G@H@A
 return M/M[2,2]
# Three glazes. The top is matte limestone, the two thin bevels are sealed.
# Changes are limited to the sill under the direct reflection of the bay.
GLAZE=(.245,.574,.448,.128,.242)
def blade(v,x,y,w,h,col,a):
 if a<.00015:return
 with v.at(x,y,w,.0,h):
  vals=[sk.ColorSetARGB(min(255,round(255*a*z)),(col>>16)&255,(col>>8)&255,col&255)for z in (1.,.884,.408,.122,.0)]
  s=sk.GradientShader.MakeLinear([(-1.,0.),(1.,0.)],vals[::-1]+vals[1:],[0.,.114,.261,.443,.5,.557,.739,.886,1.])
  v.c.drawRect(sk.Rect.MakeLTRB(-1.,-.5,1.,.5),sk.Paint(Shader=s,AntiAlias=True))
def bounce(v,t,sun):
 gold,white,edge,lip,rim=GLAZE
 if max(GLAZE)==0.:return
 sx,h,d,x,y=sun[:5]
 a=S(t,17.53,18.491)*(1.-S(t,19.93,21.823))
 if a<=0.:return
 # The footprint crosses the back edge, spans the stone and leaves over the lip.
 with v.at():
  v.clip(730.,897.39,1200.,143.)
  for b,vv in ((899.,1.),(908.81,.514)):
   s=a*exp(-((y-b)/70.)**2)*vv
   blade(v,x,b,244.,2.8,0xffff9d50,edge*s)
   blade(v,x,b,89.,2.6,0xffffdda3,edge*s)
  with v.at():
   v.clip(720.,910.,1202.,117.)
   pool(v,x,y,459.,198.,0xffffce64,gold*a)
   pool(v,x,y,248.,111.,0xffffedac,gold*a)
   pool(v,x,y,127.,75.,WH,white*a)
  l=a*exp(-((y-1028.)/81.)**2)
  if l>.001:
   with v.at():
    v.clip(722.,1027.,1200.,8.)
    blade(v,x,1030.5,252.,7.,0xffd88658,lip*l)
    blade(v,x,1028.17,139.,2.34,0xffffc66f,rim*l)
    blade(v,x,1027.47,66.,.94,0xffffffdc,rim*l)

def cast(v,t,sun,pic,base,form,q0,q1,gain):
 sx,h,d=sun[:3]
 a,length,ink,blur=form
 if d<7. or gain*a<.001 or base>=1027.:return
 depth=1027.-base
 H=sun[5][int(base>945.)]
 probe=H@[sx,base+depth,1.]
 height=max(9,ceil(base-probe[1]/probe[2])+8)
 y=base-height
 k=2
 width=int(q1-q0)
 t0=max(-14,int(min(q0,q0+(q0-sx)*depth/(base-h))-18.))
 t1=min(1942,int(max(q1,q1+(q1-sx)*depth/(base-h))+18.))
 if t0>=t1:return
 src=sk.Surface(width*k,(height+4)*k)
 c=src.getCanvas();c.scale(k,k);c.translate(-q0,-y);c.drawPicture(pic)
 mask=src.makeImageSnapshot().toarray()[:,:,3].copy()
 image=cv2.warpPerspective(mask,projector(sun,base,q0,y,t0,k),((t1-t0)*k,int(depth*k)),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
 r,tone=tones(length,k)
 r=r[:image.shape[0]]
 tone=tone[:image.shape[0]]
 # Broad rays should converge to the same crisp contact edge.
 def beam(f):
  return cv2.GaussianBlur(image,(0,0),k*f,borderType=cv2.BORDER_REPLICATE)
 dark=beam(.42)
 soft=beam(blur)
 broad=beam(blur*2.48)
 m,n,softness,haze=SOFT
 fade=np.clip(r/(5.+.153*length)*softness,0.,1.)
 broom=np.clip((r/length-.073)*1.44*softness,0.,1.)*fade
 al=(1.-fade)*dark+(fade-broom)*soft+broom*broad
 al=al*(a*gain*tone)
 # Narrow, deeper occlusion directly under the arm, and reflected light
 # from the sky. A lifted paw gets neither a dark anchor nor a fixed mark.
 if base<968.:
  contact=beam(3.24)
  al+=m*gain*np.exp(-r/5.2)*contact
 rgba=np.empty((*al.shape,4),np.uint8)
 rgba[:,:,:3]=np.array(((ink>>16)&255,(ink>>8)&255,ink&255),np.uint8)
 rgba[:,:,3]=np.minimum(255.,al+.5).astype(np.uint8)
 plate=sk.Image.fromarray(rgba,colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
 v.c.drawImageRect(plate,sk.Rect.MakeXYWH(t0,base,t1-t0,depth),sk.SamplingOptions(sk.FilterMode.kLinear))


def pool(v,x,y,width,height,ink,a):
 a=min(a,1.)
 if a<.002:return
 with v.at(x,y,width,0.,height):
  colors=[sk.ColorSetARGB(round(255*a*z),(ink>>16)&255,(ink>>8)&255,ink&255) for z in (1.,.72,.23,.0)]
  shader=sk.GradientShader.MakeRadial((.0,.0),1.,colors,[.0,.32,.706,1.])
  v.c.drawRect(sk.Rect.MakeLTRB(-1.,-1.,1.,1.),sk.Paint(Shader=shader))

class SoftStone(Paper):
 # Preserve the acting, the cloth, the blossoms and all their drawing order.
 # Replace only the three ambient patches used on the old level walkway.
 def oval(self,x,y,w,h,c,a=1.,sw=0):
  m,n,softness,haze=SOFT
  if c==N and y==1008. and w>240.:
   return pool(self,x,1003.,156.,16.2,0xff6e82aa,haze)
  if c==N and y==1004.4 and 36.8<=w<=43.:
   return pool(self,x,1003.5,27.,8.36,0xff3d557f,a*n)
  if c==N and y==1002.8 and 26.<=w<=30.:
   return pool(self,x,1002.2,19.,4.61,N,a*n)
  return super().oval(x,y,w,h,c,a,sw)

def balcony(v,t,dy=.0):
 if t<=16.277:return
 if not MODE or t<17. or dy>180.:return original(v,t,dy)
 rise=dy+223.*(1.-S(t,16.124,17.582))
 with v.at(0.,rise):
  v.box(-3.,899.,2076.,192.,C)
  v.line(-4.,899.,2147.,899.,N,3.)
  left=sunwatch.seat(t)
  limb=None
  if left>-634.:
   v.oval(335.+left,871.,485.,14.4,N,.12)
   rec=sk.PictureRecorder()
   p=Paper(rec.beginRecording(sk.Rect.MakeLTRB(-1200.,-300.,1920.,1100.)),t,v.k)
   with p.at(.0,-37.):sunwatch.woman(p,t,left)
   limb=rec.finishRecordingAsPicture()
   v.c.drawPicture(limb)
  v.box(-3.,908.,2076.,185.,N)
  v.box(-3.,910.,2076.,117.,C)
  v.line(-5.,1036.,1931.,1036.,C,2.28)
  sun=light(t,rise)
  bounce(v,t,sun)
  if limb is not None and rise<170.:
   cast(v,t,sun,limb,910.,COTTON,-8,720,S(t,16.999,17.736))
  if t>18.092:
   if rise<82.:
    r=windowcat.cue(t)[0]
    x=1920.-r.origin[0]
    rec=sk.PictureRecorder()
    p=Paper(rec.beginRecording(sk.Rect.MakeLTRB(0.,800.,2350.,1050.)),t,v.k)
    with p.at(1920.,.0,-1.,.0,1.):
     with p.at(*r.origin,r.zoom,r.theta):
      for paw in r.paws:gait.paw(p,paw,N)
    cast(v,t,sun,rec.finishRecordingAsPicture(),1002.,BOOTS,int(x)-246,int(x)+246,1.)
   sunwatch.visitor(v if MODE==1 else SoftStone(v.c,v.t,v.k),t)
original=sunwatch.balcony
def install():
 sunwatch.balcony=balcony
