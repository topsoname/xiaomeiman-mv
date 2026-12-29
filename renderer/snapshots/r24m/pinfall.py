"""The flower in the water drifts up to the very same five petals in her hair."""
from kindwind import *
import endface as pf
import nautical as dress
import hyacinth as old
import wellwater as pond
import stagebody as st
from tearglass import G,LAND
from scipy.ndimage import gaussian_filter1d
CATCH=202.778
START=202.087
SP=old.SPRING
SET=CATCH+.168
PIN=pf.PIN
def place(g):
 return g.pos+g.scale*pf.locate(g,PIN)
def axes(g):
 def point(x):return pf.locate(g,PIN+x)
 p=point(36.)-point(-36.)
 q=point(36.j)-point(-36.j)
 return p*g.scale/72.,q*g.scale/72.
@lru_cache(1)
def rim():
 img=pf.cel()
 a=np.asarray(img)
 if img.colorType()==sk.ColorType.kBGRA_8888_ColorType:
  red=a[:,:,2];other=a[:,:,0]
 else:red=a[:,:,0];other=a[:,:,2]
 # Sample the outer rim of the real hair flower, not a generic icon.
 angle=np.arange(240)*tau/240.
 probe=PIN+np.arange(0.,53.,.226)[None,:]*np.exp(1.j*angle[:,None])
 x=np.rint(probe.real).astype(int)
 y=np.rint(probe.imag).astype(int)
 mask=(red[y,x]>144)&(other[y,x]<125)
 r=np.max(mask*np.abs(probe-PIN),axis=1)
 assert np.min(r)>15. and np.max(r)<53.
 radius=gaussian_filter1d(r,1.107,mode='wrap')
 return np.exp(1.j*angle)*radius
@lru_cache(1)
def bare():
 def plate(v,i):
  v.c.drawImage(pf.source(),.0,.0)
  z=PIN+(1.104*rim())
  v.poly([xy(k)for k in z],0xff162646,.0,1.,True)
  # A pale, tapering strand behind the pin during the catch.
  v.curve([(683.,196.),(701.,178.,722.,154.,743.,139.),
       (724.,154.,706.,183.,683.,196.)],0xff314060)
 return st.matte(pf.cel(),plate)
@lru_cache(12)
def catch(t=CATCH):return place(Heart(t))
def flight(g,fall=CATCH,gust=149.):
 t=g.t
 cam,c=pond.sky(t)
 if t<=SP:
  h=pond.CORE(t-LAND)+9.*S(t,202.078,202.152)
  return c+cam.point(0.,0.,h),pond.F/(pond.F-h*sin(radians(cam.pitch)))
 if t>=fall:return place(g),1.
 dt=fall-SP
 z=(t-SP)/dt
 h0=pond.CORE(SP-LAND)+9.
 h=(1.-z)*(h0+.5*G*dt*dt*z)
 # Retain the velocity at the instant it latches to the lock of hair.
 target=catch(fall)+z**6*(place(g)-catch(fall))
 offset=(target-pond.MX)*sc(z)-gust*event(z,.0,1.)
 q=pond.F/(pond.F-offset.imag*cos(radians(cam.pitch))-h*sin(radians(cam.pitch)))
 return c+cam.point(offset.real,offset.imag,h),q
def flower(v,g,fall=CATCH,gust=149.):
 t=g.t
 alpha=1.-S(t,fall,fall+.144)
 if t<=START or not alpha:return
 p,k=flight(g,fall,gust)
 x,y=axes(g)
 progress=S(t,SP,fall)
 size=lerp(.26*96.*S(t,202.087,202.19),46.,progress)*k
 rot=np.exp(1.j*radians(-151.*(1.-progress)))
 spin=event(t,202.183,.492)
 m=rim()
 r=np.abs(m)
 classic=(49.+26.*((1.+np.cos(np.angle(m)*5.+.20))*.5)**.43)/96.
 shape=rot*size*lerp(classic*m/r,m/46.,progress)
 # The lobes turn in front of the blue reflection and stop on the lock.
 pitch=radians(37.*spin-14.*event(t,202.415,.294))
 z=(r/41.)**2*(8.+6.2*np.cos(3.*np.angle(m)-16.*(t-SP)))*spin
 depth=shape.imag*sin(pitch)+z*cos(pitch)
 pp=(shape.real+1.j*(shape.imag*cos(pitch)-z*sin(pitch)))*707./(707.-depth)
 q=p+pp.real*lerp(1.,x,progress)+pp.imag*lerp(1.j,y,progress)
 with v.at():
  if alpha<1.:v.c.saveLayerAlpha(None,round(255.*alpha))
  v.poly([xy(z)for z in q],mix(R,0xfffe543b,progress),0.,1.,True)
  v.oval(*xy(p),size*.503*lerp(1.,abs(x),progress),size*.507*cos(pitch)*lerp(1.,abs(y),progress),mix(C,0xffffedde,progress))
  if alpha<1.:v.end()
def figure(v,g,fall=CATCH):
 t=g.t
 if t<202.36:return
 a=S(t,202.36,202.616)
 col=S(t,202.332,202.646)
 if col<1. or a<1.:
  p=sk.Paint(Color=C,AntiAlias=True)
  if col<1.:p.setColorFilter(plates(mix(J,0xff162649,col),mix(L,0xffFF573D,col),mix(0xffedf4fc,C,col)))
  p.setAlphaf(float(a));v.c.saveLayer(None,p)
 with v.at():
  if t<202.692:
   cam,c=pond.sky(t)
   limit=pond.expand(t-LAND)+94.*S(t,202.43,202.681)
   v.clipshape(polygon([xy(z+c)for z in cam.jet(0.,0.,limit)]))
  with v.at(*xy(g.pos),g.scale):
   dress.act(v,g,bare() if t<fall else None)
 if col<1. or a<1.:v.end()
