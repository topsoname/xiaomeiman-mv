"""Trace the projected body of the animated tail behind her supporting hand."""
from paper import *
from carmine26 import read
import motion as motion, motion_eyes as eyes,twinpin26 as light
from indicate import xy
data=('bb8c9becfcde5bd0ce24f06a4221dd0f19f013bff2d25a4d2e13525b324c5b13',
      'c0e672c019835451e6bb772c12a16e2713d6869f9e893527c63e3fb04a208cad',
      '3e53805423e0b5d2f2296844447251d5e820eee3e787f5494c7ec35dcf8e0716')
def model(m):
 obj=read('PearlTip0%d-joints.json'%m,data[m-1])
 assert obj['clearance']>.04 and obj['maxerr']<.00001
 poses=np.array([obj['frames'][str(i)]for i in range(11700,11981)])
 return poses[:,:,0]+1.j*poses[:,:,1],np.array(obj['thickness'])
surface=None
base=0xff172746;fur=0xfffef2e1
def sweep(t):
 poses,r=surface
 f=min(max(t*60.-11700,.0),len(poses)-1.001)
 k=int(f)
 a,b=poses[k:k+2]
 return a+(b-a)*(f-k),r
def fine(p,per=4):
 # Uniform curve parameter for all three channels. C1 at the joints.
 x=np.arange(len(p)-1)
 m=.5*np.diff(np.pad(p,(1,1),'edge')) 
 tang=m[1:]+m[:-1]
 tang[0]*=2.;tang[-1]*=2.
 t=np.arange(per)/per
 b=np.array([(1.-t*t*(3.-2.*t)),t*(1.-t)**2,t*t*(3.-2.*t),-t*t*(1.-t)])
 a=np.stack([p[x],tang[x],p[x+1],tang[x+1]],axis=1)
 return np.append((a@b).ravel(),p[-1])
def tube(v,z,r,c,cap):
 # Single silhouette. The lateral tangent of a moving circle is not
 # exactly normal to travel when its radius changes continuously.
 u=np.gradient(z);l=np.maximum(1.e-4,abs(u));u=u/l
 k=np.clip(np.gradient(r)/l,-.53,.53)
 k[-1]=k[0]=0.
 d=np.sqrt(1.-k*k)*1.j
 outer=z+r*u*(d-k)
 inner=z-r*u*(d+k)
 q=polygon(list(zip(outer.real,outer.imag)))
 w=z[-1]
 along=u[-1]*r[-1];n=along*1.j
 if cap:
  a=.551915
  q.cubicTo(*xy(w+n+along*a),*xy(w+along+n*a),*xy(w+along))
  q.cubicTo(*xy(w+along-n*a),*xy(w-n+along*a),*xy(w-n))
 else:
  q.cubicTo(*xy(w+n*.49+along*.543),*xy(w-n*.63+along*.368),*xy(w-n))
 for x in inner[-2::-1]:q.lineTo(*xy(x))
 q.close()
 v.path(q,c)
def draw(v,t):
 z,r=sweep(t)
 z=fine(z,9);r=fine(r,9)
 # The dark tip is a single rounded mass. Its cream join curves around the tuft.
 tube(v,z,r+3.18,base,True)
 cut=74
 tube(v,z[:cut+1],r[:cut+1]-3.11,fur,False)
def trace(rgb,t):
 ba=eyes._surface(rgb);cv=ba.getCanvas();v=Paper(cv,t)
 # These points lie inside the original ink of the knuckles. One contour
 # serves both lighting situations (cream paper and dark tail against it).
 edge=shape((314.,757.3),(304.,752.,298.,768.,278.6,782.),
   (275.7,784.3,275.8,789.6,274.7,795.8),
   (269.5,805.6,255.6,807.,258.7,826.5),
   (250.7,834.5,246.,838.7,251.9,853.),
   (255.99,864.7),(246.6,874.,242.3,878.2,250.7,901.4))
 region=sk.Path(edge)
 region.lineTo(199.,930.);region.lineTo(46.,929.);region.lineTo(44.,598.)
 region.lineTo(248.,598.);region.lineTo(246.,730.)
 region.lineTo(306.,746.);region.close()
 cv.drawPath(region,sk.Paint(BlendMode=sk.BlendMode.kClear,AntiAlias=True))
 # The short hook that tucks underneath the index finger.
 v.curve([(275.,795.),(273.,803.,272.1,821.,275.,830.),
    (270.,821.,271.1,811.1,270.9,799.),()],base)
 v.path(edge,base,5.37)
 cv.saveLayer(sk.Rect.MakeLTRB(19.,500.,574.,958.),sk.Paint(BlendMode=sk.BlendMode.kDstOver))
 draw(v,t)
 cv.restore()
def install():
 global surface
 if getattr(motion,'_pearl26',False):return
 motion._pearl26=True
 # A reveal travelling in front of an attached tail would nick the fingers.
 # The curved tuft now enters from behind the hand on its own.
 import dualprint
 dualprint.TAIL=((-52.,-61.),(-41.,-61.),(-41.,-53.))
 surface=model(2)
 original=motion.animate_face
 def touch(n,t,x,outside,mirrored=False):
  original(n,t,x,outside,mirrored)
  if n=='touch' and 194.927<light.clock<199.688 and not outside(28.,523.,561.,986.):
   trace(x,t)
 motion.animate_face=touch
 motion._rig.cache_clear()
