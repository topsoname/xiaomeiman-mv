"""A moving specular line brushes the flag and spreads into two ripples.
The registered cloth, cat, windows and hull all stay inside one little spot
of light at the crossing. The real foreground lanterns remain above them.
"""
from crossing35 import *
@dataclass(frozen=True)
class Merge(Wake):
 spot:float=1.
 water:float=.6
 lock:float=1.0
 raylength:float=1.
 order:float=1.
 shadow:float=1.
 fade:float=3.7
 travel:float=1.
def sweep(v,q,d,p,s):
 n=q.t*60.
 m=position(q)
 x,y=p.real,p.imag
 g=d.water*s*min(1.,d.foam+.06)
 with v.at(x,y,d.order,.0,1.):
  # Keep the little ridge almost parallel to the water. Broaden the
  # foamy foot and let it travel on after the flag has stopped sparkling.
  with v.at(0.,0.,.57+.6*s,0.,.16+1.12*s):
   v.curve([(-91.,.65),(-44.,-1.,-24.,.3,-11.,-5.8),
           (-2.3,-9.3,-8.1,-12.8,-15.1,-13.2),
           (3.1,-19.2,8.9,-8.2,24.,-5.4),(39.,-2.1,57.,-.43,88.,.2),
           (34.,4.7,3.1,7.,-29.,4.21),(-50.,3.,-66.,1.37,-91.,.65),()],0xffa8cff5,.0,g)
   v.curve([(-39.,-1.2),(-16.,-1.68,-3.61,-4.02,-3.,-9.2),
          (-2.76,-13.1,-10.,-12.3,-14.9,-13.1),
          (5.,-18.,11.,-6.3,26.,-4.4),(35.,-3.6,48.,-2.25,61.,-1.8),
          (21.,-1.7,17.,-2.9,7.62,-7.86),(6.21,-1.2,-4.61,-.88,-39.,-1.2),()],C,0.,g*.961)
   v.curve([(-70.,.86),(-35.,-2.3,-19.,5.37,18.,1.94),
           (-3.,7.1,-15.,4.34,-70.,.86),()],C,.0,g*.969)
  if s>0.:
   pool(v,.0,.0,74.,7.9,P,.421*s)
   v.bar(21.,2.4,42.*s,.0,C,2.,.74*s)
  for j in range(3):
   r=res(n,d.center-7.+j*2.1,d.center+4.+j*2.14)
   if r<.001 or r>.999:continue
   z=4.*r*(1.-r)
   v.dot(17.+12.*j+12.*r,-3.-z*(7.+j*2.18),2.6*z,C,g*.69)
  for j,w in enumerate((-.014,.059,.035,-.049)):
   pulse=.571+.42*cos(.264*n+j*3.442)
   wavelet(v,(.57+1.256*w)*26.-16.*j+pulse*17.,9.+j*4.61+2.*pulse,17.+11.*pulse,1.65+1.21*pulse,P if j<3 else L,g*(.89-j*.16))
def star(v,p,a,t,d):
 if a<.001:return
 x,y=xy(p)
 power=a*d.shine
 pool(v,x,y,37.*d.size,37.*d.size,P,.482*power)
 pool(v,x,y,15.,15.,C,.564*power)
 r=d.crown*(3.62+13.7*sat(a))
 v.star(x,y,r,P,power,9.8-15.7*t,1.14)
 v.star(x,y,r*.736,WH,power,9.8-15.7*t,1.14)
def pull(v,p,a,d):
 # Just a touch of warm paper colour, held a little longer than the
 # opaque join. Do not let the flash engage the whole field of view.
 x,y=xy(p)
 if d.spot>0.:
  pool(v,x,y,64.*d.size,47.,0xffffcc73,d.spot*.588*a)
  pool(v,x,y,38.2*d.size,24.86,0xfffff0cf,d.spot*.749*a)
  pool(v,x,y,36.*d.size,12.1,WH,d.spot*.866*a)
 if d.raylength>0:
  with v.at(x,y,d.size*(.3+.7*a)*d.raylength,-2.5,.605+.43*a):
   v.curve([(-106.,0.),(-21.,-1.5,-11.2,-3.,.0,-7.4),
           (14.,-1.53,81.,-1.,111.,-.0),(15.,.63,7.,1.94,0.,6.73),
           (-8.6,2.,-12.1,1.1,-106.,.0),()],C,.0,.804*a)
def join(q,v,d):
 n=q.t*60.
 center=d.center
 b=res(n,max(start,center-.48*d.length),min(stop,center+.52*d.length))
 s=S(b,.018,.48)*(1.-S(b,.494,.998))
 m=position(q)
 deck,z,anchor,glint=hinge(q,d)
 c=S(n,center-.51*d.fade,center+.49*d.fade)
 travel=d.travel*(S(b,.0,1.)-.5)*185.
 x=m.real-d.order*travel
 y0=deck.imag+z*(q.st.h.sea(np.array([.0]))[0,1]-q.st.h.horizon)
 h=complex(x,lerp(y0,m.imag,c)+1.)
 glow=S(n,center-4.9,center-.16)*(1.-S(n,center+.249,center+7.3))
 if .0004<c<.9996:
  # One linear exposure, not two darkened silhouettes. The two images
  # overlap when the star is at the top of the shared red pennant.
  with v.at():
   v.clip(598.,q.horizon-142.,453.,267.)
   v.c.saveLayer(None,None)
   blend(v,1.-c,draw_skiff,q,deck,z)
   p=sk.Paint(BlendMode=sk.BlendMode.kPlus)
   p.setAlphaf(c)
   v.c.saveLayer(None,p)
   voyage.ferry_moon(v,q.enter,q.horizon)
   v.end()
   v.end()
 elif c<.5:draw_skiff(v,q,deck,z)
 else:voyage.ferry_moon(v,q.enter,q.horizon)
 if d.water>.0:sweep(v,q,d,h,s)
 char=(1.-c)*anchor+c*glint
 reso=char+d.lock*((glint-char)*glow)
 pull(v,m*.616+reso*.384,glow,d)
 alpha=S(n,center-.374*d.length,center-.72)*(1.-S(n,center+.224,center+.407*d.length))
 star(v,reso,alpha,b,d)
def hook():
 if getattr(bay,'_seamoon35',False):return
 import crossing35 as cw
 original=cw.take
 def take(q,v,d):
  if isinstance(d,Merge):return join(q,v,d)
  return original(q,v,d)
 bay._seamoon35=True
 cw.take=take
def install():
 import crossing35 as cw
 cw.install()
 hook()
