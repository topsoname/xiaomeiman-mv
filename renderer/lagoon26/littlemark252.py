"""A soft trace on the dark paper, revealed by the same slanting light
that she follows with her eyes. The four toes come from her seventh photo.
"""
from functools import wraps,lru_cache
from paper import sk,shape,op,C,L,WH,mix,S,lerp
from rp_tint import gradient,edge
from prints import PAD,TOES
from math import exp
import rp_lustre
# Measured corners before the deformation rig. Continue the bottom edge under her thumb.
PLATE=((1217.,502.),(1337.,518.),(1276.,689.),(1156.,673.))
@lru_cache(None)
def artwork(size,X,Y,angle):
 from silver import posemat
 scale=size/168.
 p=shape(*PAD,())
 for x,y,deg in TOES:
  q=sk.Path()
  q.addOval(sk.Rect.MakeLTRB(-17.5,-25.,17.5,25.))
  r=sk.Matrix.RotateDeg(deg)
  r.postTranslate(x,y)
  q.transform(r)
  p.addPath(q)
 T=sk.Matrix.RotateDeg(angle)
 T.postScale(scale,scale*657./703.)
 T.postTranslate(X,Y)
 p.transform(T)
 p.transform(posemat(PLATE))
 return p
def paint(v,t):
 f=t*60.
 if not 5700.03<f<5779.41:return
 scale,u,y,theta,key,rough,soft,base,warm=.548,.472,.432,-17.,.344,.376,.32,.042,.62
 p=artwork(scale,u,y,theta)
 q=p.computeTightBounds()
 cx,cy=q.centerX(),q.centerY()
 # The shoulder of the window is broader on the satin patch. The center
 # of the reflected strip has exactly the original angle and crossing.
 loc=lerp(1090.,1428.,S(t,94.862,95.634))
 x=loc-82.+140.*.363
 y=532.+75.*.363
 d=.88148*(cx-x)+.47222*(cy-y)
 strike=exp(-.5*(d/59.)**2)
 fade=S(f,5702.68,5716.452)*(1.-S(f,5729.5,5758.4))
 a=S(f,5700.03,5709.3)*(1.-S(f,5754.,5779.41))
 gold=mix(0xffd6edff,0xffffd584,warm)
 v.path(p,gold,0.,a*base+fade*soft)
 with v.at():
  v.clipshape(p)
  gradient(v,(cx,cy-58.),(cx+10.,cy+48.),[op(C,.312*fade),op(WH,.05*fade),op(L,.023*fade)],[.0,.518,1.])
 edge(v,p,-.77,-1.23,0xff030b22,a*(.269+strike*.287))
 edge(v,p,.95,1.44,WH,a*(.137+strike*rough))
 with v.at():
  v.clipshape(p)
  gradient(v,(x-65.,y-34.82),(x+65.,y+34.82),
       [op(col,z*key*a)for col,z in [(L,0.),(gold,.37),(WH,.912),(gold,.77),(L,.155),(L,0.)]],
       [.0,.241,.444,.533,.722,1.])
def play():
 import acting_ink,readink
 small=acting_ink.SMILE['print'];part=acting_ink.MOUTH['print']
 glint=readink.GLINT['print'];squeeze=readink.SQUEEZE['print']
 # The actor reads the highlight, waits a few frames, then smiles. Keep
 # the line closed until the real blink, when the next thought takes over.
 def reaction(t):
  f=t*60.
  return S(f,5716.3,5733.6)*(1.-S(f,5750.4,5772.2))
 def know(t):return lerp(small(t),1.51,reaction(t))
 def parting(t):return lerp(part(t),.045,reaction(t))
 def recognize(t):
  return squeeze(t)+reaction(t-.039)*.079-.059*S(t*60.,5710.,5718.)*(1.-S(t*60.,5719.,5726.))
 def reflect(t):
  return glint(t)+.276*S(t*60.,5708.,5718.4)*(1.-S(t*60.,5721.4,5731.6))
 acting_ink.SMILE=dict(acting_ink.SMILE,print=know)
 acting_ink.MOUTH=dict(acting_ink.MOUTH,print=parting)
 readink.GLINT=dict(readink.GLINT,print=reflect)
 readink.SQUEEZE=dict(readink.SQUEEZE,print=recognize)
def install():
 prev=rp_lustre.back
 if getattr(prev,'_petal252',False):return
 play()
 @wraps(prev)
 def expose(v,t,a):
  z=prev(v,t,a);paint(v,t);return z
 expose._petal252=True
 rp_lustre.back=expose
