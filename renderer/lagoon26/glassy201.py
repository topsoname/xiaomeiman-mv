"""A spring beneath the pin. Registration is in the original hand space.
The silhouette, light on the rim and occlusion all use the same surface.
"""
from functools import lru_cache,wraps
from pathlib import Path
import numpy as np,hashlib
from math import atan2,pi,sin,cos
from paper import sk,S,WH,mix
from relay import pool
from indicate import turn,xy
import isle6_pin as two,kitlook as kit
from burnet196 import loop,strip
folder=Path(__file__).resolve().parent
checks={'A':'a024f2766bd9cfc1506a1ab9fa05883417e8585d070e9264878763f7b6fa3177',
 'B':'327c99242e3d834a3ba61e21713952ba04761bfa2f15735809d7973467396688',
 'C':'b55b6dd0682af2a62ebe6a7f4a235e4ffae51d9cac2da921b16ae477e31cf8b8'}
@lru_cache(3)
def enamel(tag):
 if tag!='A':raise ValueError('Only the published flower is included.')
 path=folder/'blender'/'Barrette201.npz'
 assert hashlib.sha256(path.read_bytes()).hexdigest()==checks[tag]
 with np.load(path)as f:return tuple(f[k]for k in ('skin','tone','core','summary'))
def at(f,tag):
 t=(f-6810.)*4.
 i=int(t)
 return tuple(a[i].astype(float)*(1.-t+i)+a[i+1].astype(float)*(t-i)for a in enamel(tag))
# lobe response, local colour, rim, upper glint, width, contact
stock=[None,('A',.88,.862,1.13,.796,.93),('B',.70,.728,.77,.88,.79),
 ('C',.94,.845,1.342,.98,1.21),('A',1.19,1.24,1.733,1.23,1.37),
 ('A',1.045,.86,1.53,1.06,.977),('C',.97,.81,1.43,.97,1.11),
 ('B',1.11,.999,1.197,1.13,.98),('A',.8,.61,.94,.997,.863)]
pick=1
def catch(v,co,g,h,brightness,span):
 tip=co[0,:2]
 tx,ty=tip
 bearing=atan2(ty,tx)*180./pi
 facing=-(tx*.408+ty*.913)/np.linalg.norm(tip)
 lobe=S(facing,.1,.91)
 driver=np.maximum(.0,g[:,1])**36.
 force=min(.88,brightness*(.085+.86*lobe)*(.31+.54*h)*(.43+.58*driver.max()))
 if force<.031:return
 pt=tip*.851+co[-3,:2]*.149
 with v.at(*pt,span,bearing):
  pool(v,-10.,-.2,34.,46.,0xffffca70,.322*force)
  v.curve([(-7.6,-18.2),(-3.47,-12.14,-2.89,1.12,-7.06,11.16),
   (-9.62,15.7,-12.41,13.48,-10.27,7.97),
   (-7.64,1.,-7.39,-11.3,-9.21,-17.77),
   (-9.04,-20.56,-8.41,-19.25,-7.6,-18.2),()],0xffffeed5,a=force)
def weight(f):
 return S(f,6812.,6834.)*S(f,6980.4,6955.5)
def bloom(v,p,r,axes,style,base):
 tag,colour,edge,lamp,line,occlusion=style
 f=v.t*60.
 e,g,hub,d=at(f,tag)
 assert abs(p-complex(*d[1:3]))<.14 and abs(d[5]-axes[0])<.12
 e=e*100.
 order=np.argsort(e[:,2,:,2].mean(axis=1))
 patches=[loop(x[0])for x in e]
 outline=sk.Path()
 for m in patches:outline.addPath(m)
 tension=d[8]
 h=base*(.48+.52*S(f,6848.,6873.)*S(f,6951.,6912.))
 with v.at(*xy(p),r*.01):
  # Two short shadows with different softness. Deliberately narrow
  # to leave the outermost tip of the thumb readable against navy hair.
  with v.at(2.71,5.82+.76*(1.-tension)):
   v.path(outline,0xff621631,a=.184*occlusion)
  with v.at(.81,2.67):
   v.path(outline,0xff812326,a=.231*occlusion)
  for j in order:
   outer=patches[j];lower=loop(e[j,1])
   sunlight=np.clip(g[j,:,0],0.,1.)
   press=float(d[j+23])
   depth=.01*float(e[j,2,:,2].mean())
   cool=(.167*(1.-sunlight.mean())+.314*max(.0,.839-sunlight.mean())+
         .079*max(.0,-depth)+.069*press)*colour
   v.path(lower,0xffc22826,a=min(.87,.48*edge))
   v.path(outer,mix(kit.ACC,0xffb8212c,min(1.,cool)))
   with v.at():
    v.clipshape(outer)
    spot=np.average(e[j,2,:,:2],axis=0,weights=sunlight**7)
    pool(v,*spot,61.,62.,0xffff934d,min(1.,.361*sunlight.max()**2*colour))
    # Rolled metal edge. Its visible width follows the viewing angle.
    fall=1.+.246*depth
    strip(v,outer,1.52*fall,2.76*fall,0xffffc878,.591*edge)
    strip(v,outer,-1.88*fall,-3.81*fall,0xffb82927,.448*edge)
    catch(v,e[j,0],g[j],h,lamp,line)
  core=loop(hub*100.)
  with v.at(1.38,4.51):
   v.path(core,0xff9c2229,a=min(.74,.445*occlusion))
  v.path(core,kit.GLOW)
  with v.at():
   v.clipshape(core)
   x,y=np.mean(hub[:,:2],0)*100.
   strip(v,core,-2.67,-5.61,0xffffc159,.692*edge)
   v.dot(x-5.1,y-6.7,6.3,WH,.985)
def cross(v,ratio,z,left,right):
 if ratio<=0:return left()
 if ratio>=1:return right()
 with v.at():
  v.clip(z.real-99.,z.imag-99.,198.,198.)
  v.c.saveLayerAlpha(None,255)
  for value,draw in [(1.-ratio,left),(ratio,right)]:
   pen=sk.Paint(BlendMode=sk.BlendMode.kPlus)
   pen.setAlphaf(value);v.c.saveLayer(None,pen)
   draw()
   v.end()
  v.end()
def install():
 draw,shadow=two.dress,two.shade
 if getattr(draw,'_glassy201',False):return
 @wraps(draw)
 def place(v,p,r,axes,k):
  m=weight(v.t*60.)
  if m<=0. or not pick:return draw(v,p,r,axes,k)
  cross(v,m,p,lambda:draw(v,p,r,axes,k),
    lambda:bloom(v,p,r,axes,stock[pick],k))
 @wraps(shadow)
 def fingertip(v,hand,p,axes,grip,k):
  f=60.*v.t
  if not pick or weight(f)<.999 or not 6851.<f<6942.:return shadow(v,hand,p,axes,grip,k)
  if grip<.001:return
  style=stock[pick]
  e,g,hub,d=at(f,style[0])
  mask=sk.Path()
  for patch in e:mask.addPath(loop(patch[0]*74.6))
  mask.offset(*xy(p))
  finger=hand.curve(two.pin.INDEX,'index')
  with v.at():
   v.clipshape(mask)
   with v.at(3.62,6.27):
    v.path(finger,0xffac202f,.0,.292*k*grip*style[-1])
   with v.at(1.29,2.71):
    v.path(finger,0xff8c122b,.0,.369*k*grip*style[-1])
 place._glassy201=True
 two.dress=place;two.shade=fingertip
