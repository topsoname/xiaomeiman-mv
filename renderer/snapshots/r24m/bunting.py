"""Silk in the wind. Build each end from short constant-length sections.
The attachment, fabric and the changing projection are independent."""
from paper import *
from stagebody import local,project,vec,smooth
from acting_curves import Curve as K
from stormcollar import INK,RED,SNOW
def ribbon(pivot,length,heading,depth,roll,width):
 count=len(heading)
 alpha=np.deg2rad(heading);beta=np.deg2rad(depth)
 cyc=np.cos(beta)
 a,b=np.cos(alpha),np.sin(alpha)
 unit=np.stack([a*cyc,b*cyc,np.sin(beta)],-1)
 d=unit[:-1]+unit[1:]
 delta=d*(length/(count-1)/np.maximum(np.linalg.norm(d,axis=1),1e-6))[:,None]
 centre=np.vstack((np.zeros(3),np.cumsum(delta,axis=0)))+pivot
 across=np.stack((-b,a,0.*a),-1)
 depth=np.cross(unit,across)
 width=width[:,None]
 edge=(across*np.cos(roll[:,None])+depth*np.sin(roll[:,None]))*width
 return centre,centre-edge,centre+edge
def cord(w):
 return float(np.linalg.norm(np.diff(w,axis=0),axis=1).sum())
def outline(v,curve,color=RED,thick=2.66):
 center,high,low=map(project,curve)
 rim=np.r_[high,low[::-1]].astype(np.float32)
 line=sk.Path()
 line.addPoly([sk.Point(x,y) for x,y in rim.tolist()],True)
 if thick:v.path(line,INK,thick)
 v.path(line,color)
 return center,high,low

def coat(v):
 # The whole chest moves with the figure. Only the loose ends pass
 # over the shirt. Trace the diagonal sleeve fold behind the new silk.
 v.curve([(357.,467.),(365.,471.,377.,466.,391.,469.),
       (396.,480.,418.,483.,432.,485.),
       (473.,511.),(485.,543.),(490.43,566.4),(469.,593.),
       (447.,595.),(445.,618.),(404.,604.),(369.,580.),
       (337.,532.),(344.,493.),()],SNOW)
 v.curve([(445.,550.),(478.,549.),(486.,564.),(473.,594.),
          (455.,590.),()],SNOW)
 v.curve([(459.,482.),(468.,514.,477.,529.,488.4,545.),
       (489.,552.,491.,559.,494.,567.),
       (491.,571.,482.,586.,477.,601.),
       (477.,604.),(469.,604.),(445.,574.),
       (453.,581.,465.,588.,473.9,592.),
       (478.,584.,483.,575.,486.6,565.),
       (469.,537.,466.,526.,459.,482.),()],INK)
 v.curve([(331.4,521.),(344.,551.,361.,573.,366.8,578.),
           (347.,562.,335.,545.,331.4,521.),()],INK)
def tuck(v):
 v.curve([(360.,478.5),(360.3,467.,364.,455.,377.,456.),
   (389.,456.,395.55,463.,392.,473.),(389.,479.,386.,482.,382.,485.4),
   (377.,482.,364.,481.,361.,484.),()],INK)
 v.curve([(363.,479.),(362.,470.,366.,458.,376.,458.7),
   (386.,458.7,394.,464.,389.8,472.),
   (387.,478.,385.,480.,383.,483.),
   (377.,479.,369.,478.3,363.,480.),()],RED)
def leaf(v,rim,ink):
 p=sk.Path()
 p.addPoly([sk.Point(x,y) for x,y in rim.tolist()],True)
 v.path(p,ink)
def show(v,h):
 mid,l,r=map(project,h)
 t=np.linspace(0.,1.,len(mid))
 across=r-l
 width=np.linalg.norm(across,axis=-1)
 normal=across/np.maximum(.001,width[:,None])
 # Taper the ink as the tip turns edge on, leaving a dark point.
 pen=(2.4+.69*np.sin(t*3.21))*(1.-smooth(t,.849,1.))
 pen*=.89+.21*np.cos(t*1.42)
 off=pen[:,None]*normal
 leaf(v,np.r_[l-off,r[::-1]+off[::-1]],INK)
 red=np.maximum(.005,1.-smooth(t,.859,.987)*.995)
 inner=across*(.5*red[:,None])
 leaf(v,np.r_[(mid-inner)[:-3],(mid+inner)[:-3][::-1]],RED)
 body=mid*.87+l*.13
 t=np.linspace(0.,1.,len(body))
 side=(l-r)
 weight=.151*np.sin(t*10.)*np.exp(-t*2.39)
 weight*=1-smooth(t,.19,.312)
 cut=body[0:32]+side[0:32]*weight[:32,None]
 edge=body[0:32]-side[0:32]*weight[:32,None]*.46
 rim=np.r_[cut,edge[::-1]]
 leaf(v,rim,INK)
LIFT=K(-.51,.51,.094,.29,.816,1.,1.153,.63,1.484,.69,1.938,.18,2.28,.48,2.67,.62)
def panelstrip(t,side,k):
 u=np.linspace(0.,1.,101)
 # Slightly different initial directions. Lower end nearest to camera.
 a=side
 length=(141.8+(k-1)*6.) if a else (162.+21.*(k-1.))
 c=t-u*(.253+.068*a)-a*.041
 gust=np.array([LIFT(x) for x in c])
 wave=5.15*t-u*6.38-1.21*a-.95
 angle=(27. if not a else 69.)+np.exp(-u*4.5)*(8.+6.*a)
 angle+=(a-.5)*11.8*(1.-smooth(u,.33,.71))
 angle+=np.sin(wave)*11.3*u**.63+4.*np.sin(8.8*c-5.6*u)*u
 angle-=(gust*(16.-3.*a)+7.*(k-1)+3.)*smooth(u,0.,.61)
 depth=(19.-7.*a)+11.*np.sin(3.9*c-3.14*u-.62*a)
 width=(22.1+3.2*a)*(.31+.69*smooth(u,.0,.434))*(1.-u**3.48)*(1.-smooth(u,.43,1.)*.64)
 roll=.421*np.cos(wave*.87)+.132*a
 return ribbon(local(382.-10.7*a,471.7+1.98*a,20.*a),length,angle,depth,roll,width)
def front(v,t,style=1.21):
 if style:
  for i in (0,1):show(v,panelstrip(t,i,style))
  tuck(v)
@lru_cache(1)
def plain():
 from stormcollar import unloop
 from stagebody import matte
 def ground(v,im):
  v.c.drawImage(im,0,0);coat(v)
 return matte(unloop('sail'),ground)
