"""The underside of the windblown sheets sees a different patch of sea.
The incident energy was collected from both waves in the existing 3D shot.
Light goes underneath the folded edges and printed letters.
"""
from pathlib import Path
from functools import lru_cache
from dataclasses import dataclass
import numpy as np,hashlib
from paper import sk,WH,pm,S,op
import hn_linen as cotton
import noon9_linen as gauze

@dataclass(frozen=True)
class Key:
 blue:float=.235
 gold:float=.728
 rim:float=.802
 silver:float=.79
 tip:float=.47
 hue:int=0xffffb64d
 wet:int=0xff68b7f4
 start:float=8.26
 back:float=.893
style=Key()
@lru_cache(1)
def energy():
 p=Path(gauze.__file__).resolve().parent/'blender'/'Mistral02-bounce333.npz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='201cafb903d5a83e8d16072cbb92a2427b38576672a2b60fc7f00d27917ee573'
 with np.load(p,allow_pickle=False)as q:
  assert q['test']<.0002 and q['first']==4496 and q['last']==4628
  return q['flux'].astype('d')
@lru_cache(6)
def samples(t):
 z=t*60.-4496.
 i=int(z);a=z-i
 A,B,C,D=energy()[i-1:i+3]
 return np.maximum(.0,B+.5*a*(C-A+a*(2.*A-5.*B+4.*C-D+a*(3.*(B-C)+D-A))))
def gate(t):return S(t,75.,75.201)*(1.-S(t,76.602,76.98))
def roll(x,a,b):
 x=((x-a)/(b-a)).clip(.0,1.)
 return x*x*(3.-2.*x)
def col(k):return np.asarray([(k>>s)&255 for s in (16,8,0)])
def coat(c,d,q):
 return c+(d-c)*q[...,None]
def incident(n,t,s,r):
 i=round((n[0,2,0]-241.65)/406.)
 broad,f,sky,edge=np.moveaxis(samples(t)[i],-1,0)
 distance=np.hypot(n[...,0]-s.real,n[...,1]-s.imag)
 gap=distance-r
 overlap=roll(edge,.095,.325)*roll(gap,166.,52.)*roll(gap,-75.,13.)
 return broad,sky,distance/r,(overlap,f,edge)
def project(n,t,s,r,p):
 broad,sky,d,(overlap,f,edge)=incident(n,t,s,r)
 y=np.arange(len(n))[:,None]
 lit=roll(d,1.53,.879)
 # Two waterlines. The nearby wave casts a small bright band, the far
 # wave fills the shadow. Use a soft angular lobe for the reflected sun.
 fine=roll(f,.252,.779)
 ratio=roll(edge+.036*broad,.041,.36)
 amber=roll(edge,.073,.52)
 fall=roll(y,p.start,17.)
 warm=(.67*ratio+.33*amber)*(.29+.71*fine)
 pale=(.164+.836*roll(sky,.427,1.012))*(1.-roll(ratio,.17,.74))
 distance=roll(d,1.33,3.1)
 cool=fall*p.blue*pale*(.232+.768*distance)
 full=np.clip(.21*roll(y,6.,13.)+.79*fall,.0,1.)
 sunlight=p.gold*full*warm*(1.-.597*lit)
 # The edge of the growing sun reaches the fabric as the reflected
 # beam narrows. Join them without a cool flash in between.
 patch=roll(y,9.45,14.69)*overlap*.857
 sunlight+=patch*(1.-sunlight)*.746
 a=cool*(1.-sunlight)+sunlight
 base=coat(col(p.wet),col(0xffcdefff),.316*(1.-sky*.77)+.244*fine)
 top=coat(col(p.hue),col(0xffffea8f),.094+.247*fine)
 rgb=coat(base,top,sunlight/np.maximum(.00001,a))
 return a,rgb
def mesh(v,n,rgb,a):
 h,w=n.shape[:2]
 # Expand into the bleed at the side seams, without changing the actual hem.
 p=n.copy()
 p[:,0]+=(n[:,0]-n[:,1])*.088
 p[:,-1]+=(n[:,-1]-n[:,-2])*.088
 p[-1]+=(n[-1]-n[-2])*.132
 rgb=np.uint32(np.rint(np.clip(rgb,0.,255.)))
 colors=(np.uint32(np.rint(255.*a.clip(.0,1.)))<<24)+(rgb[...,0]<<16)+(rgb[...,1]<<8)+rgb[...,2]
 vv=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,[tuple(z)for z in p.reshape(-1,2)],None,colors.ravel().tolist(),cotton.topology(h,w))
 v.c.drawVertices(vv,pm(WH))
def wavebrush(v,n,edge,f,opacity,p):
 # Recover an isophote across the near wave. The lower half of the
 # threshold moves more than the upper half as the cloth turns.
 flux=edge*(.86*f+.14)
 b=np.arange(13,dtype='d')
 rough=roll(flux[11:],.049,.334)
 rise=(rough[:-1].sum(axis=0)+.52*rough[-1]) / 5.2
 power=roll(flux[15]*.31+flux[16]*.69,.061,.394)
 if np.max(power)<.021:return
 fold=14.60-2.17*rise-.17*roll(flux[-1],.132,.386)
 bi=n.transpose(1,0,2)
 def streak(h,w,ink,a):
  upper=gauze.plane(bi,h)
  lower=gauze.plane(bi,h+w)
  shape=cotton.cloth.contour([upper[0],upper,np.stack((upper[-1],lower[-1])),lower[::-1]],True)
  y=n[14]
  pat=sk.Paint(pm(WH))
  alphas=[op(ink,max(0.,min(1.,float(aa*opacity))))for aa in a]
  pat.setShader(sk.GradientShader.MakeLinear([tuple(y[0]),tuple(y[-1])],alphas))
  v.c.drawPath(shape,pat)
 width=power*(.163+.291*rise)
 # A broad transparent pool, edged by a fine crescent that peters out
 # on both sides of the moving fold. Keep both blue rows visible.
 toe=power*(.543+.457*roll(flux[-1],.213,.531))
 extent=roll(f[-1],.39,.879)
 line=(.51+.49*extent)*toe
 weight=roll(b,1.2,7.)*roll(b,12.626,10.3)
 streak(fold,14.75-fold,p.hue,weight*power*.38)
 streak(fold-.06,width*.965,0xffffffe9,weight*line*.968)
def lower(v,n,values,g,p):
 carbon,f,edge=values
 fine=f[-1]*.75+f[-2]*.25
 crossing=.77*edge[-1]+.23*edge[-2]
 heat=roll(crossing,.094,.576)*roll(fine,.494,.959) ** 1.11
 link=roll(edge[-1],.154,.317)*roll(f[-1],.21,.429)
 over=carbon[14]*.246+carbon[15]*.754
 bridge=link*over*g
 if heat.max()<.001 and bridge.max()<.001:return
 for y0,r,w,c in ((14.77,p.rim,7.37,0xffffd477),(15.136,p.silver,2.6,0xffffffed),(14.45,p.tip,3.37,WH)):
  y=cotton.row(n,y0)
  aa=heat*g
  dt=roll(fine,.48,.823)
  if y0==14.45:aa*=dt
  aa*=r
  if y0!=14.45:aa+=.78*bridge*(1.-aa)*(.68 if y0>15. else 1.)
  line=cotton.cloth.contour([y[0],y])
  if aa.max()<.002:continue
  pat=sk.Paint(pm(WH,1.,w))
  pat.setShader(sk.GradientShader.MakeLinear([tuple(y[0]),tuple(y[-1])],[op(c,np.clip(d,.0,1.))for d in aa]))
  v.c.drawPath(line,pat)
 if p.back>0.:wavebrush(v,n,edge,f,g*p.back,p)
def install():
 orig=gauze.veil
 initial=cotton.tuck
 if getattr(orig,'_swell333',False):return
 def inlight(v,n,xyz,s,r,t):
  p=style
  g=gate(t)
  if p and g>.0:
   a,rgb=project(n,t,s,r,p)
   mesh(v,n,rgb,a*g)
  orig(v,n,xyz,s,r,t)
 def outlight(v,n,xyz,s,r):
  initial(v,n,xyz,s,r)
  p=style
  g=gate(v.t)
  if p and g>.0:
   values=incident(n,v.t,s,r)[-1]
   lower(v,n,values,g,p)
 inlight._swell333=True
 gauze.veil=inlight
 cotton.tuck=outlight
