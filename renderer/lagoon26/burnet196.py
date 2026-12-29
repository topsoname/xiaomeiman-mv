"""Morning enamel. Original matte, photographed flower at rest,
and a five-petal press before it finds the kitten's ear.
"""
from pathlib import Path
from functools import lru_cache,wraps
import numpy as np,hashlib
import pinwheel as pin,kitlook
from paper import sk,S,op,mix,R,C,WH,pi,sin,cos,atan2,degrees
from indicate import xy,turn
from relay import pool
folder=Path(__file__).resolve().parent
proofs={'A':'3178de42dd2b2da934478a0f361885cb07634fcbfbfc42344f7d6c28e41c31cc',
        'B':'25e84d594c7bfac2054a0f2d7309f9af75957306d7e8facadfd2d0308979f0cf',
        'C':'925eb33282c043cb54de225a152682281437bf808a5ffae0b70fd99de1f38c6e'}
@lru_cache(3)
def field(id):
 if id!='A':raise ValueError('Only the published flower is included.')
 f=folder/'blender'/'Anemone196.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==proofs[id]
 with np.load(f)as z:
  return tuple(z[k].astype('d') for k in ('skin','tone','core','toe','summary'))
def sample(f,id):
 i=4.*(f-10624.)
 j=int(i)
 return [a[j]+(a[j+1]-a[j])*(i-j)for a in field(id)]
def loop(p):
 # Closed cardinal edge, 16 samples are sufficient for the lobe and tip.
 x=p[::4,:2]
 d=(np.roll(x,-1,axis=0)-np.roll(x,1,axis=0))*(1./6.)
 controls=np.c_[x+d,np.roll(x-d,-1,axis=0),np.roll(x,-1,axis=0)]
 path=sk.Path()
 path.moveTo(*x[0])
 for row in controls:path.cubicTo(*row)
 path.close()
 return path
def halo(v,e,r,shadow,base):
 path=sk.Path()
 for s in e:
  path.addPath(loop(s))
 if shadow>0.:
  with v.at(1.14,4.61):
   v.path(path,0xff983136,a=.29*shadow)
 if base>0.:
  with v.at(0.,0.,1.+.106*base):
   v.path(path,C)
def strip(v,p,x,y,tag,a):
 if a<.001:return
 with v.at():
  v.clipshape(p)
  r=sk.Path(p);r.offset(x,y)
  v.clipshape(r,True)
  v.all(tag,a)
def streak(v,m,t,u,d):
 strength,w=u
 soft=np.maximum(t[:,1],0.)**38.
 if soft.max()<.028 or strength<=0:return
 p=m[:,:2]*.85
 ref=np.sum(p*soft[:,None],0)/(1.e-11+soft.sum())
 rad=degrees(atan2(ref[1],ref[0]))
 k=min(1.,float(soft.max())**1.14*strength)
 if k<.037:return
 with v.at(float(ref[0]),float(ref[1]),w,rad):
  pool(v,-1.,0.,19.,23.,0xffffb460,.416*k)
  v.curve([(-1.7,-7.3),(2.6,-5.3,3.8,4.8,.4,7.7),(-1.1,8.,-1.43,5.13,-.88,3.74),
           (.32,.53,-2.6,-3.81,-1.7,-7.3),()],0xfffff1ca,a=min(.934,.72*k))
def outline(v,q):
 return loop(q*100.)
# lobe, local contrast, ledge, moving enamel highlight, scale, pressure
examples=[None,('C',.49,.47,.62,.91,.41),('A',.92,.79,1.25,1.,.87),
 ('B',1.11,1.13,1.51,1.29,1.05),('B',.81,.692,.76,.84,.81),('A',.58,.832,.86,.86,.64)]
pick=2
def sweep(v,t,p,f,opts):
 id,contrast,edge,shine,nib,squeeze=opts
 z,r,spin=pin.floating(t,p)
 e,light,hub,pad,origin=sample(f,id)
 assert max(abs(z.real-origin[1]),abs(z.imag-origin[2]),abs(r-origin[3]))<.091
 # Keep postmark light travelling across the high side of the turn.
 wear=origin[7]
 load=origin[8]
 active=S(f,10631.,10651.)*(1.-S(f,10693.,10712.))
 border=1.-S(t,pin.FREE+.029,pin.PIN-.013)
 lit=contrast*(.733+.267*active)
 pE=e*100.
 # Recorded z at an interior point sets front-to-back order.
 order=np.argsort(e[:,2,:,2].mean(1))
 with v.at(*xy(z),r*.01):
  halo(v,pE[:,0],r,wear,border)
  for n in order:
   f1=outline(v,e[n,0]);other=outline(v,e[n,1])
   normal=light[n,:,0]
   axis=np.argmin(normal)
   c=mix(R,0xffbb2333,min(1.,(.237*(1.-normal.mean())+max(0.,.79-normal.mean())*.29)*lit))
   v.path(other,0xffd33828,a=.49*edge)
   v.path(f1,c)
   with v.at():
    v.clipshape(f1)
    # Light and shadow stay with the actual raised wall as the tips
    # arrive. No separate moving glints on the surrounding sky.
    a=normal**3
    x,y=np.average(pE[n,3,:,:2],axis=0,weights=a)
    h=min(.83,float(normal.max())**2*lit*.372)
    pool(v,x,y,64.,52.,0xffff9749,h)
    x,y=pE[n,2,axis,:2]
    pool(v,x,y,49.,43.,0xff9a1a2a,.452*lit*(1.-float(normal.min())))
    if n==1 and load>.0001:
     px,py=pad[:2]*100.
     with v.at(px,py,1.,spin-18.):
      pool(v,-5.,0.,27.,36.,0xff9b1c22,.71*squeeze*load)
      pool(v,-1.,0.,16.,20.,0xff770f1c,.53*squeeze*load)
    streak(v,pE[n,2],light[n],(shine*(.46+.54*active),nib),active)
   strip(v,f1,-2.15,2.93,0xffffc27b,.47*edge)
   strip(v,f1,1.98,-2.7,0xffae1f28,.44*edge)
  center=outline(v,hub)
  with v.at(-1.04,3.61):
   v.path(center,0xffb92122,a=.64)
  v.path(center,kitlook.GLOW)
  with v.at():
   v.clipshape(center)
   x,y=hub[:,:2].mean(0)*100.
   v.dot(x+5.9,y-7.21,6.26,WH,.92)
   strip(v,center,2.3,-4.33,0xffffcd79,.34)
def anchor(f,opt):
 return 0j
def install():
 draw=pin.petal
 if getattr(draw,'_burnet196',False):return
 @wraps(draw)
 def flower(v,t,p):
  f=60.*v.t
  if not pick or not 10624.1<f<10719.83 or abs(v.t-t-176.42)>.00001 or not getattr(p,'_vane_active',False):
   return draw(v,t,p)
  a=int(round(255.*S(f,10624.1,10637.89)*(1.-S(f,10699.41,10719.83))))
  if a<1:return draw(v,t,p)
  if a==255:return sweep(v,t,p,f,examples[pick])
  z=pin.floating(t,p)[0]
  mark=anchor(f,examples[pick])
  with v.at():
   v.clip(z.real-82.,z.imag-83.,164.,166.)
   v.c.saveLayerAlpha(None,255)
   for weight,surface in ((255-a,False),(a,True)):
    q=sk.Paint(BlendMode=sk.BlendMode.kPlus);q.setAlpha(weight)
    v.c.saveLayer(None,q)
    if surface:sweep(v,t,p,f,examples[pick])
    else:
     with v.at(*xy(mark)):draw(v,t,p)
    v.end()
   v.end()
 flower._burnet196=True
 pin.petal=flower
