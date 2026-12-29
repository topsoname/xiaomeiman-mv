"""One penumbra from the cornea to the bay. The two lamplit paths stay
in the original boat camera, with the wavelets compressed at the horizon.
"""
from paper import *
from relay import pool,ray,tint,wavelet
from nightquay import wall
from oa_breach import pump
import daytide,brine,h_sail,skiff,homewater,foreshore as harbor
from typing import NamedTuple
BLUE=0xff689fe5
CREAM=0xffffedca
HONEY=0xffffbf67
MIST=0xffa3caee
TIDE=0xff3c60a3
BEGIN=155.561
LAND=163.344
class Position(NamedTuple):
 h:float
 x:float
 y:float
 r:float
 light:float
 beam:float
@lru_cache(6)
def pose(t):
 if t<156.817:
  d=daytide.Daybreak(t)
  h=d.waterline;x,y,r=d.suntrack();b=d.silver()
  q=S(t,156.117,156.817)
  a=1.-S(t,156.026,156.526)
  return Position(h,lerp(x,b,q),lerp(y,398.,q),r,a,b)
 if t<159.616:
  g=skiff.Skiff(t-skiff.SHEET)
  return Position(g.horizon,1394.,398.,272.*g.glow,g.glow,1394.)
 if t<homewater.BEGIN:
  e=harbor.Strand(t)
  x=lerp(1394.,e.right.center.real,S(t,160.04,161.372))
  y=lerp(398.,390.,e.loft)
  return Position(e.waterline,x,y,lerp(272.,211.,e.loft),1.-S(t,161.367,161.609),x)
 s=homewater.Passage(t)
 return Position(s.horizon,s.far+s.target,s.horizon+s.ym-s.old,s.r,.0,s.far+s.target)
def level(t):
 return S(t,155.625,155.942)*(1.-S(t,162.962,LAND))
def dusk(t):
 # Let warm reflected light survive behind the white cloth for a moment.
 return (1.-S(t,159.98,161.623))*(.81+.19*pump(t,157.352,158.451,159.867))
def atmosphere(v,t):
 a=level(t)
 if a<.002:return
 p=pose(t);h=p.h
 w=dusk(t);k=a*p.light
 # Do not put dawn above the type or create a second sky circle under the iris.
 h0=h-739.
 wall(v,-170.,h0,2120.,h+47.,[tint(0xff2d478d,.0),tint(0xff335993,.234*a),
   tint(0xff4d7cc6,.53*a),tint(0xff87b1ef,.854*a),tint(0xff456eaa,.839*a)],[0.,.392,.729,.939,1.])
 # Cool the warm characters' side before their first stroke arrives.
 dark=S(t,157.554,157.947)*(1.-S(t,159.758,160.314))
 pool(v,465.,535.,884.,453.,0xff112044,.626*dark)
 pool(v,p.beam,h-57.,833.,369.,0xffffc778,.249*w*a)
 pool(v,p.beam,h-4.,670.,131.,0xffffca91,.224*w*a)
 if k>.001:
  pool(v,p.x,p.y,p.r*2.89,p.r*2.47,0xff95c5f7,.173*k)
  pool(v,p.x,p.y,p.r*1.838,p.r*1.884,HONEY,.284*k)
  pool(v,p.x,p.y,p.r*1.391,p.r*1.391,CREAM,.303*k)
def disc(v,x,y,r):
 t=v.t
 if r<.4:return
 a=S(t,157.705,158.401)*(1.-S(t,161.191,161.372))
 if a<.001:return
 with v.at():
  v.disc(x,y,r-.3)
  wall(v,x-r,y-r,x+r,y+r,[tint(0xfffff6d6,.81*a),tint(0xffffd07e,.54*a),tint(0xffffaf66,.947*a)],
       [0.,.627,1.])
@lru_cache(4)
def seaglass(t,h):
 # Before the iris has filled the lens, the horizon is an arc, not a
 # straight cut. Reconstruct the same tangent and clipping edge used
 # by Daybreak.sky, including its short extrapolation past the pupil.
 eye=daytide.Daybreak(t)
 edge=np.asarray(eye.contour(0.))[::-1]*[-eye.z,eye.z]+np.array(daytide.pair(eye.eye))
 edge[:,1]=h+(1.-eye.fade)*(edge[:,1]-h)
 def wing(i,d):
  dx,dy=edge[i]-edge[i+d]
  x=(1000./28.)*np.arange(1.,29)
  return edge[i]-d*np.c_[x,dy/dx*166.*(1.-np.exp(-x/166.))]
 line=np.r_[wing(0,1)[::-1],edge,wing(-1,-1)]
 line[:,1]+=.87
 return polygon([*line,(2213.,1536.),(-314.,1536.)])
def sea(v,t,h):
 k=level(t)
 if k<.001:return
 p=pose(t)
 warm=dusk(t);x=p.beam
 z=158.59-t
 with v.at():
  if t<156.013:v.clipshape(seaglass(t,h))
  else:v.clip(-170.,h+.87,2254.,554.)
  wall(v,-180.,h-204.,2170.,h+488.,[tint(0xff77afe7,.71*k),tint(0xff77afe7,.71*k),tint(0xff4671c9,.37*k),
     tint(0xff16376c,.46*k),tint(0xff152b51,.616*k)],[0.,.294798,.413272,.729908,1.])
  pool(v,x,h+12.,307.,489.,MIST,.267*k*warm)
  pool(v,x,h+39.,236.,438.,HONEY,.227*k*warm)
  pool(v,x,h+4.,291.,83.,CREAM,.325*k*warm)
  # The highlight corridor gets narrower and finer at a distance.
  for j in range(43):
   u=(j+.44)/43.
   d=u**1.286
   phase=4.481*j-z*(4.21-.871*d)
   a=(.486+.466*cos(phase))**1.18
   y=h+4.4+((1102.-h)*d)+2.27*d*sin(phase*.614)
   center=x+(44.+104.*u)*sin(j*4.77+.615)+17.*sin(phase*.733)
   r=(17.+25.*a)*(.66+.651*d)
   wavelet(v,center,y,r,3.04+5.34*a+1.41*d,P if j%4 else C,a*k*warm*.882)
  for i in range(19):
   u=(i+.3)/19.;d=u**1.53
   phase=1.791*i+z*2.716
   a=(.47+.461*cos(phase))**.9
   x0=1920.*(.52+.422*sin(i*2.114+.218))+69.*sin(phase*.72)
   yy=h+13.+d*(1124.-h)+2.74*sin(phase)
   wavelet(v,x0,yy,(42.+32.*a)*(.57+d),2.2+3.4*a,BLUE,.491*a*k)
  if warm>.001:
   for i in range(6):
    wavelet(v,x+23.*sin(4.7*i-t*1.981),h+4.55*i+4.,31.+3.*i,3.24,C,.756*k*warm)
def install():
 if getattr(h_sail,'_oa_light',False):return
 h_sail._oa_light=True
 star=brine.stars
 def sky(v,*args,**kw):
  star(v,*args,**kw)
  if BEGIN<v.t<LAND:atmosphere(v,v.t)
 for m in (brine,daytide,harbor,homewater):m.stars=sky
 iris=daytide.Daybreak.pupil
 def pupil(self,v):
  iris(self,v)
  if BEGIN<v.t<156.04:
   with v.at():
    v.c.scale(-1./self.z,1./self.z)
    v.c.translate(-self.eye.real,-self.eye.imag)
    atmosphere(v,v.t)
 daytide.Daybreak.pupil=pupil
 original=h_sail.sea_line
 def tide(v,u,y,*args,**kw):
  original(v,u,y,*args,**kw)
  if BEGIN<v.t<LAND:sea(v,v.t,y)
 for m in (h_sail,brine,harbor):m.sea_line=tide
 halo=brine.nimbus
 def sun(v,x,y,r,bright=C):
  halo(v,x,y,r,bright)
  if 157.705<v.t<161.372:disc(v,x,y,r)
 brine.nimbus=harbor.nimbus=sun
