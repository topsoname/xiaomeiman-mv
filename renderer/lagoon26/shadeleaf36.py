"""Sun passing through the illustrated canopy in the morning.
Project on the raised pillow and folded arm separately. None of the
light stencils cut across either face, the collar, or the red knot."""
import hashlib,json
from functools import lru_cache
from pathlib import Path
import numpy as np
from dataclasses import dataclass,replace
import hn_nap as nap
from hn_tint import pool,op,shape,stroke
from paper import *
@dataclass(frozen=True)
class Break:
 shadow:float=.164
 arm:float=.54
 clear:float=.081
 dusk:float=7.64
 branches:float=1.
 dye:int=1
 fill:int=0xff6e95c9
 seep:int=0xffffd992
 direct:float=.371
 accent:float=.09
 spring:float=.0
 local:float=.0
 low:int=0
 halation:float=.0
 bright:float=.0
 polar:float=.0
 size:float=1.
 def mod(self,**args):return replace(self,**args)
BASE=Break()
choice=BASE
home=Path(__file__).resolve().parent
sha=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
@lru_cache(1)
def load():
 files=home/'blender'
 feed=files/'Dayroom01-feed.json'
 ray=files/'Dayroom01-lights.npz'
 rec=json.loads((files/'Dayroom01-proof.json').read_text())
 data=json.loads(feed.read_text())
 assert rec['source']==sha(feed) and rec['rays']==sha(ray)
 assert rec['registration']<.001 and rec['ray']<.001
 with np.load(ray)as j:
  assert np.allclose(j['f'],np.arange(4352.,4514.1,.5))
  a=j['hit']
 assert a.shape==(325,2,8,40,4)
 return a
@lru_cache(1)
def thin():
 work=home/'blender'
 ray=work/'Dayroom02-branches.npz'
 z=json.loads((work/'Dayroom02-proof.json').read_text())
 assert z['rays'] == sha(ray)
 assert z['source']==json.loads((work/'Dayroom01-proof.json').read_text())['mesh']
 assert z['residual']<.001 and z['peak']<.076
 with np.load(ray)as m:return m['hit']
@lru_cache(1)
def before_storm():
 files=home/'blender'
 feed=files/'Dayroom01-feed.json'
 ray=files/'Dayroom03-lights.npz'
 rec=json.loads((files/'Dayroom03-proof.json').read_text())
 data=json.loads(feed.read_text())
 assert rec['source']==sha(feed) and rec['rays']==sha(ray)
 assert rec['registration']<.001 and rec['ray']<.001
 with np.load(ray)as j:
  assert np.allclose(j['f'],np.arange(4352.,4514.1,.5))
  a=j['hit']
 assert a.shape==(325,2,8,40,4)
 return a
@lru_cache(1)
def early():
 work=home/'blender'
 ray=work/'Dayroom04-branches.npz'
 z=json.loads((work/'Dayroom04-proof.json').read_text())
 assert z['rays'] == sha(ray)
 assert z['source']==json.loads((work/'Dayroom03-proof.json').read_text())['mesh']
 assert z['residual']<.001 and z['peak']<.076
 with np.load(ray)as m:return m['hit']
@lru_cache(1)
def upstage():
 files=home/'blender'
 feed=files/'Dayroom01-feed.json'
 ray=files/'Dayroom05-lights.npz'
 rec=json.loads((files/'Dayroom05-proof.json').read_text())
 data=json.loads(feed.read_text())
 assert rec['source']==sha(feed) and rec['rays']==sha(ray)
 assert rec['registration']<.001 and rec['ray']<.001
 with np.load(ray)as j:
  assert np.allclose(j['f'],np.arange(4352.,4514.1,.5))
  a=j['hit']
 assert a.shape==(325,2,8,40,4)
 return a
@lru_cache(1)
def trunk():
 work=home/'blender'
 ray=work/'Dayroom06-branches.npz'
 z=json.loads((work/'Dayroom06-proof.json').read_text())
 assert z['rays'] == sha(ray)
 assert z['source']==json.loads((work/'Dayroom05-proof.json').read_text())['mesh']
 assert z['residual']<.001 and z['peak']<.076
 with np.load(ray)as m:return m['hit']
def body(t,d):
 a=(load,before_storm,upstage)[d.low]()
 ix=2.*(60.*t-4352.)
 i=min(323,max(0,int(ix)))
 u=sat(ix-i)
 b=(thin,early,trunk)[d.low]()
 return ((1.-u)*a[i]+u*a[i+1],(1.-u)*b[i]+u*b[i+1])
@lru_cache(1)
def covers():
 bed=shape((152.,909.),(222.,855.,328.,863.,413.,817.),
       (479.,812.,527.,769.,654.,761.),(744.,761.,862.,817.,904.,895.),
       (932.,908.,976.,948.,998.,1004.),(1005.,1022.),
       (123.,1022.),())
 arm=shape((553.,739.),(558.,673.,637.,668.,703.,697.),
       (797.,722.,882.,725.,922.,755.),(937.,776.),(904.,864.),
       (812.,797.,709.,761.,647.,751.),
       (606.,767.,568.,771.,561.,769.),())
 return bed,arm
def projection(z,p=None):
 q=sk.Path()
 for blade in list(z)+([]if p is None else list(p)):
  x,y=blade[:,:2].T
  if np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1))<0.:blade=blade[::-1]
  q.moveTo(*blade[0,:2])
  for x,y in blade[1:,:2]:q.lineTo(x,y)
  q.close()
 return q
def density(v,p,t,g):
 d=choice
 if d.shadow==.0:return
 u=t-72.731
 state,twigs=body(t,d)
 rise=event(u,.056,2.093)
 gain=g*d.shadow*(1.-d.spring*(1.-rise))
 # Direct light is interrupted by the sash, with just a little sky
 # falling into the darker half of the bed.
 shift=32.*sin(2.36*u)+39.*S(u,1.68,2.261)
 for j,(blade,matte)in enumerate(zip(state,covers())):
  a=gain*(d.arm if j else 1.)
  if a<.0001:continue
  fly=projection(blade,twigs[j]if d.branches else None)
  dist=float(np.mean(blade[:,:,3]))
  radius=d.dusk*dist/1264.
  with v.at():
   v.clipshape(matte)
   if d.clear>0.:
    wax=d.clear*g*(.76+.24*rise)*(d.arm if j else 1.)
    pool(v,589.+57.*rise,873.,684.,394.,d.seep,wax)
    pool(v,767.-41.*rise,821.,343.,242.,WH,wax*1.46)
   # Clip the same projected shape at the bed/arm boundary.
   rim=.535+.465*rise
   l=573.+d.local*shift
   k=d.direct
   sh=stroke((l-277.,763.),(l+311.,1051.),
       [op(d.fill,a*(1.-k)),op(d.fill,a),op(d.fill,a*(1.-k*.16)),op(d.fill,a*(1.-k))],[.0,.33,.76,1.],(sk.BlendMode.kMultiply,sk.BlendMode.kSrcOver,sk.BlendMode.kDarken)[d.dye])
   if radius>.05:sh.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,radius,True))
   v.c.drawPath(fly,sh)
   if d.halation>0.:
    v.c.save()
    glow=sk.Paint(sh)
    glow.setShader(stroke((735.,690.),(757.,1001.),[op(0xff82acf9,a*d.halation*.46),op(0xff7dbeff,a*d.halation*1.07)]).getShader())
    glow.setBlendMode(sk.BlendMode.kScreen)
    glow.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,radius*2.4,True))
    v.c.drawPath(fly,glow)
    v.c.restore()
   if d.bright>0. and not j:
    # Light falling across the spaces between the moving tips.
    with v.at():
     v.clipshape(fly,True)
     for ia,ib,r,phase in [(7,6,1.,.0),(6,4,.66,.126),(4,3,.59,.217)]:
      m=np.mean(blade[ia,14:27,:2],axis=0)
      n=np.mean(blade[ib,14:27,:2],axis=0)
      c=.47*m+.53*n
      power=d.bright*event(u,.024+phase,1.874)*g
      if power<.001:continue
      with v.at(float(c[0]),float(c[1]),r*d.size,-17.):
       pool(v,.0,-18.,66.,136.,0xffffd581,.369*power)
       pool(v,.0,-16.,35.,72.,0xfffffff4,.95*power)
   if d.accent>0.:
    q=stroke((504.,772.),(678.,1074.),[op(WH,a*d.accent*.0),op(WH,a*d.accent*rim),op(WH,a*d.accent*.3)])
    q.setStyle(sk.Paint.kStroke_Style);q.setStrokeWidth(radius*1.71)
    q.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,max(.5,radius*.7),True))
    with v.at(3.1,-5.6):v.c.drawPath(fly,q)
def settle(v,p):
 old(v,p)
 t=v.t
 mix=S(t,72.675,73.243)*(1.-S(t,74.469,74.975))
 if mix<=0:return
 with v.at(1305.-85.*p,1098.,(794.+52.*p)/1024.,-4.+3.*p):
  v.c.translate(-.495*1536.,-1024.)
  density(v,p,t,mix)
def install():
 global old
 if not globals().get('old'):
  old=nap.settle;nap.settle=settle
