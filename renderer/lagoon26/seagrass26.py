"""The cat answers with the last inch of its tail.
The resting palm, curled tip and reflecting bench each receive their own light.
Screen units in the 1024 wide drawing. The motion remains an unbroken chain.
"""
from paper import *
import purring as cat,wharf,waterside
from relay import pool
from softstop26 import e
from dayframe26 import shade
from acting_curves import Curve as K
wrap0=cat.wrap
tail0=cat.tail
pose0=waterside.pose
shadows0=wharf.Seat.shadows
# Half beat of invitation, the last segment lags and then rolls into
# the palm. Both limits are exactly the drawing shared with the night.
roll=K(57.05,.0,57.226,-.047,57.404,-.221,57.567,-.09,57.686,.382,
       57.831,.967,57.976,.47,58.151,.0,58.41,.12,58.786,0.)
def wrap(u,scene='day'):
 angle=wrap0(u,scene)
 t=u+55.034
 if scene!='day' or not 57.01<t<58.957:return angle
 shift=cat.FRACTION
 k=S(t,57.05,57.53)*(1.-S(t,58.699,58.944))
 # No stretch at attachment. The dark end comes round last.
 pulse=np.array([roll(t-.117*j)for j in shift])
 w=e(t,57.42,57.95,58.337)
 return angle+5.3*k*pulse*np.sin(shift*pi*1.12)-6.9*w*shift**3
def region(a,b):
 return shape(*map(tuple,np.vstack((a,b[::-1]))),())
def cast(v,p,n,w,t):
 # The contact shadow is drawn into existing ink. Its outer third
 # softens on the back of the hand. No cast in empty air.
 level=S(t,57.669,57.921)
 if level<.003:return
 dx=4.16+3.28*(1.-level)
 dy=6.42+6.69*(1.-level)
 for r,g in ((5.,.184),(.72,.461)):
  path=sk.Path()
  k=p[47:]
  for s,(x,y)in enumerate(k):
   if not s:path.moveTo(x+dx,y+dy)
   else:path.lineTo(x+dx,y+dy)
  ink=sk.Paint(pm(mix(WH,0xffe49768,g*level),1.,(w[-1]+r)*2.))
  ink.setBlendMode(sk.BlendMode.kModulate)
  v.c.drawPath(path,ink)
def tail(v,ph):
 t=v.t
 if not 55.0<t<59.31:return tail0(v,ph)
 p,n,w=cat.spine(ph)
 cast(v,p,n,w,t)
 tail0(v,ph)
 press=S(t,57.706,57.994)
 rocking=e(t,57.641,57.909,58.467)
 low=e(t,55.456,56.849,57.887)
 # A slim strip of blue reflected from the bay, then cream where
 # the tip lies on her warm hand. Taper in both length and breadth.
 start=11;end=59
 for sign,colour,strength in [(-1,0xfffca45b,.293+.134*rocking),(1,0xff8aa8d2,.283+.114*low)]:
  k=slice(start,end)
  ff=np.linspace(0.,1.,end-start)
  width=np.sin(pi*ff)**.59*(2.5+2.1*ff)
  a=p[k]+sign*n[k]*(w[k]-4.071)[:,None]
  b=a-sign*n[k]*width[:,None]
  v.path(region(a,b),colour,.0,strength)
 x,y=p[-1];radius=w[-1]-3.6
 with v.at(x,y,1.,22.-35.*press):
  v.curve([(-radius*.94,2.),(-radius,-6.,-5.11,-12.91,4.,-11.74),
       (-3.33,-10.,-9.12,-5.,-radius*.94,2.),()],0xff6686ac,0.,.499+.191*press)
  v.arc(.0,.0,radius-1.,209.,44.,0xfffcd8a4,2.26,.819*rocking)
def pose(v,u,*args,**kwargs):
 pose0(v,u,*args,**kwargs)
 if not 55.<v.t<59.316:return
 # Opaque interior only. Tuck in the wrist and give it a narrow,
 # reflected plane before the tail covers the first knuckle.
 shade(v,[(603.,840.),(626.,918.),(640.,939.,648.,946.,683.,946.),
    (666.,953.,639.,951.,634.,945.),(620.,922.,603.,844.,603.,840.),()],.281)
 shade(v,[(692.,920.),(711.,927.,718.,935.,739.,942.),
     (721.,940.,709.,929.,692.,920.),()],.477)
 shade(v,[(746.,951.),(767.,952.,787.,950.,800.,943.),
     (783.,953.,767.,955.,746.,951.),()],.31)
 # A hint of cool fill from below the scarf. Avoid the white shoulder.
 shade(v,[(729.,733.),(748.,727.,780.,726.,806.,735.),
    (808.,737.,810.,742.,810.,743.),(794.,734.,758.,732.,729.,733.),()],.473)
def on_bench(self,v):
 shadows0(self,v)
 if self.night or not 55.<v.t<59.316:return
 ph=cat.wrap(v.t-55.034,'day')
 p,n,w=cat.spine(ph)
 # Only the lip and the three slats can take this shadow.
 with v.at():
  v.clipshape(polygon([self.uv(x,955.,z)for x,z in ((518.,-234.),(997.,-234.),(997.,136.),(518.,136.))]))
  for x,y,width,h in ((664.,956.,167.,14.82),(730.,958.,98.,9.5),(815.,955.,103.,20.5)):
   v.oval(x+6.,y+1.8,width,h,0xff2e5480,.418)
  # The foreshortened projection swings up just before the tip.
  for offset,width,opacity in ((8.,21.,.119),(4.,15.3,.276)):
   mask=sk.Path()
   for j,(x,y)in enumerate(p[5::2]):
    xx=x+offset+.108*max(0.,y-939.)
    yy=954.+.261*(y-921.)+offset*.485
    if j:mask.lineTo(xx,yy)
    else:mask.moveTo(xx,yy)
   v.c.drawPath(mask,pm(0xff223b68,opacity,width))
def install():
 cat.wrap=wrap
 cat.tail=tail
 waterside.pose=pose
 wharf.Seat.shadows=on_bench
