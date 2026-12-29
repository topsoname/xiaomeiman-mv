"""An answering wink. The previously shut eye opens with her first smile."""
from motion_eyes import settle,_surface,_clear_ink,_path,_ribbon,_point,Eye
from acting_ink import INK,fill
from acting_eyes import EyeArt,aperture,SQUEEZE
from paper import lerp,S
from indicate import xy
import acting_body as ab

shut=(734.,402.1,693.,385.6,653.,401.,623.,439.)
cover=((614.5,415.),(617.,398.,667.,349.,695.,364.),(711.,361.),(719.,370.),(733.,368.),(743.5,389.),(742.,401.),(721.,421.),(643.,448.),(617.,444.))

MODEL=EyeArt((723.,397.,701.,423.,671.,412.,633.,435.),
    (672.4,394.6,35.1,40.9,-21.1),((653.9,380.7,8.5,11.1,36.4),
    (690.,394.8,6.4,6.2,1.2),(682.9,416.2,14.5,7.86,-19.)),2)
LID=Eye(cover,(),(722.9,399.,730.,359.,645.,339.,621.,403.),shut,16.6,
        (672.4,394.6,35.1,40.9),(672.4,394.6,8.),35.,3)
def wink(t):
 return max(S(t,188.109,188.222)*(1.-S(t,188.671,188.862)),settle(t-.01))
def lashes(c,q,b,w):
 _ribbon(c,q,w,0,1.,b)
 def at(u,h=0.):
  x,y,n,m=_point(q,u)
  z=w*(1-u)**.71*(.06+2.89*u)
  return complex(x+n*z*h,y+m*z*h)
 # Tips follow the moving outer edge. The outermost sweep shortens
 # as the winking eye approaches the arc in the original drawing.
 for i,(u,tip,shutter) in enumerate(((.105,736+389j,740+389j),(.224,734+371j,729+373j),(.357,726+360j,709+367j))):
  v=at(u,.52)
  a=at(u-.065,.61)
  d=at(u+.062,.6)
  t=lerp(tip,shutter,b)
  fill(c,INK,xy(a),(*xy(lerp(a,t,.78)+4j),*xy(t)),(*xy(lerp(d,t,.69)+5j),*xy(d)))
 a=at(.314,1.28)
 d=at(.93,1.31)
 z=at(.684,1.48)
 mid=2.*z-.5*(a+d)
 fill(c,INK,xy(a),(*xy(mid),*xy(d)),(*xy(mid-4.4j),*xy(a)))

def reply(out,t):
 face=_surface(out)
 c=face.getCanvas()
 _clear_ink(c,_path(cover),out[351:452,611:747],611,351)
 k=SQUEEZE['peace'](t)
 blink=wink(t)
 w=k*.59+(1-k*.59)*blink
 a=k*.89+(1-k*.89)*blink**1.23
 q=tuple(lerp(x,y,w)for x,y in zip(LID.opened,shut))
 b=tuple(lerp(x,y,a)for x,y in zip(MODEL.lower,shut))
 aperture(c,'peace',t,1,LID,MODEL,q,b,blink)
 lashes(c,q,blink,LID.width*(1.+.055*blink))
def cheeks(r):
 f=r.patch((592,231,794,508),5)
 left=ab.bell(f.x,f.y,694,305,85,48)
 z=ab.ramp(611,711,f.x)
 squint=ab.bell(f.x,f.y,708,451,66,44)
 lid=ab.bell(f.x,f.y,676,395,78,56)
 f.pose(lambda t:wink(t-.019),left*1.52,-4.64*squint+left*(4.01+4.49*z))
 f.pose(lambda t:wink(t-.011),-1.73*lid,-2.12*lid)
