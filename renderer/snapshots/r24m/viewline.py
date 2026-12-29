"""Follow the reflected light into the girl's wink, then open the other eye.
The eye and portrait share one corner-to-corner span and one pivot. The
fingers, smile and fringe keep moving on the ordinary frame-pose clock.
"""
from graphics import *
from reflection import density
from rangefinder import camera
from acting_curves import Curve as K
import rested as live
import eyelid as eye
import dawneye as waking
import finderpose as stage
import coastline

EYE=49.914
WINK=52.314
DURATION=2.72

def eased(t,a,b,p=.382,q=.432):
 return coastline.drift((t-a)/(b-a),p,q)

def case(t):
 h,a=camera(t)
 z=h/1254.
 a=radians(a)
 return 966+z*(70*cos(a)+810*sin(a)),1132+z*(70*sin(a)-810*cos(a)),z*94./872.,degrees(a)

def scale(t):
 return 1.16+.15*res(t,EYE,WINK)

class Timing:
 # Stay still on the word "stop". Let the elbow follow the gaze.
 fade=(52.089,52.231)
 move=(52.135,52.275)
 turn,edge_time=51.927,52.493
 # The eye leads. The portrait picks up the last part of the camera move.
 zoomend=52.061
 headstart,headend=51.604,52.079
 glide,yaw=.019,3.
 # Scale more slowly while the window is broad. Start the sideways
 # move only after the glint has begun to contract.
 magnify=K(51.435,.0,51.527,.034,51.609,.111,51.683,.21,
           51.746,.305,51.81,.446,51.863,.638,51.915,.823,
           51.954,.926,51.983,.972,52.014,.998,52.039,1.)
 origin=(725.,242.)
 startink,inked=51.708,52.546
 rate,hue,sx,feather=.389,.323,.699,285.
 dist=K(51.705,552.,51.876,782.,52.029,1111.,52.179,1306.,
        52.316,1553.,52.476,1782.,52.54,1808.)
 delay=(51.96,52.072)
 guard=1.177
 # The light goes first, the brow and cheek marks follow.
 fade_sun=(51.839,51.978)
 decline,station=51.873,51.982
 curve,seat=51.934,52.149

cue=Timing()

def flow(d,t):
 x,y,z,a=case(t);h=scale(t)
 k=d.magnify(t)
 b=eased(t,d.zoomend-.17,52.482,.46,.412)
 h1=z*(1.+d.glide*(1-b)*2.67)
 w=lerp(h,h1,k)
 kx=eased(t,d.headstart,d.headend,.49,.422)
 dx=lerp(638.,x,kx)
 dy=lerp(540.,y,kx)+d.yaw*event(t,d.headstart,d.headend-d.headstart)
 return dx,dy,w,k,kx

def brush(v,x,y,r,w,inward=False):
 if r<=-.99*w and inward:return
 p=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kDstIn)
 a,b=max(.02,r),max(.48,r+w)
 c=[0xffffff,0x1dffffff,0x7fffffff,0xe2ffffff,0xffffffff]
 if not inward:c=c[::-1]
 p.setShader(sk.GradientShader.MakeRadial((x,y),b,c,[0.,*[(a+k*(b-a))/b for k in (.198,.5,.802)],1.]))
 v.c.drawPaint(p)

# The swept highlight is the last of the light on the water.
class LowTide(live.Daylight):
 def shines(self,v):pass
def reflections(v,t,g,y,c,d):
 f=S(t,*d.fade_sun)
 if f==0.:
  live.Daylight(t-EYE,g,y,c).face(v)
  return
 sea=LowTide(t-EYE,g,y,c)
 if f<1.:
  # After the pupil goes dark, ease away its last subpixel rim.
  with density(v,1.-S(f,.86,1.)):sea.face(v)
 with v.at(g,y):
  v.dot(0,0,212.9,N,f)
  a,b,s,i=sea.glints()
  x=lerp(a[0],-94.,f)
  h=lerp(a[1],-76.,f)
  v.dot(x,h,lerp(a[2],51.2,f),C)
  if f<.99:
   v.dot(b[0],b[1],b[2]*(1.-f),C)
   v.dot(i[0],i[1],i[2]*(1.-f),C)
   v.star(lerp(s[0],91.,f),lerp(s[1],-18.,f),s[2]*(1.-.63*f),C,1.-f*f,(t-EYE)*8.-10.)
  v.dot(lerp(s[0],91.,f),lerp(s[1],-18.,f),8.1+17.5*f,C,f)
  a0,b0=sea.point(62.,14.)
  v.oval(lerp(a0,-22.,f),lerp(b0,117.,f),149.8*sqrt(f),95.*f,C,f*f*(3.-2.*f))

def chord(v,f,arc,c):
 def aim(x,y):
  return ((x-697)*872./94.,(y-444)*872./94.)
 tt=np.linspace(0.,1.,131)
 p,tan,n=arc.points(tt)
 w=eye.width(tt,c)[:,None]
 edge0=p+n*(w*(1.-.465*c))
 edge1=p-n*(.55+.465*w*c+.61*(1.-c))
 x=650.+93.8*tt
 # Follow the lower edge of the drawn wink, all the way to the last tuft.
 er=[650,654,658,662,666,672,678,684,690,696,702,708,714,720,726,732,738,740,741,742,743,743.8]
 y0=[456.,451.,447.,441.,438.35,434.3,431.3,428.3,426.3,425.,423.7,423.3,423.6,424.36,426.3,428.5,432.1,435.2,446.,449.,451.,453.35]
 y1=[456.,454.,451.7,449.7,447.7,445.,443.,441.3,440.3,439.3,439.,439.,440.,441.3,443.3,446.7,450.3,451.4,451.97,452.45,452.93,453.35]
 up=np.stack(aim(x,np.interp(x,er,y0)),axis=1)
 lo=np.stack(aim(x,np.interp(x,er,y1)),axis=1)
 g=S(f,.609,1.)
 d=S(f,.071,.919)
 ww=lo-up
 m=(lo+up)*.5
 middle=(edge0+edge1)*.5
 ribbon=middle*(1-g)+m*g
 delta=(edge1-edge0)*(1-d)*.5+ww*.5*d
 delta*=1.-.112*np.clip((tt-.932)/.068,0.,1.)[:,None]**3*(4.*d*(1.-d))
 edge=ribbon-delta
 btm=ribbon+delta
 eye.tapered(v,edge,btm,N)
 # Viewed a little from below the outer corner, the tips fan upward.
 corners=((.901,(743.5,433.8),(746.,440.),(759.8,437.4),(749.,443.8),(739.,447.)),
          (.844,(736.,428.3),(739.,428.6),(746.5,422.35),(742.9,431.),(738.,433.8)),
          (.663,(713.,423.),(719.,420.),(724.,415.),(721.,421.),(719.,424.)),
          (.618,(699.,422.),(708.,422.),(712.,419.),(704.,424.),(702.,426.)))
 for j,(t0,K)in enumerate(zip((.922,.865,.809,.754),corners)):
  q=waking.curve_fan(arc,min(c,.279),j)
  # The root slides along the inside of the curved upper band.
  h=S(f-.019*j,.036,.91)
  place=round(lerp(t0,K[0],h)*130.)
  pivot=lerp(edge[place],btm[place],.357)
  target=np.array(aim(650+93.8*K[0],436. if j==0 else 430.))
  endpt=[(-14.,-3.),(*aim(*K[1]),*aim(*K[2]),*aim(*K[3])),
          (*aim(*K[4]),*aim(*K[5]),11.,7.),(-10.,4.,-11.,-3.,-14.,-3.),()]
  path=[]
  pin=np.array(q[3][:2])
  # Orient each fork with the eyelid instead of relying on a crossfade.
  drift=lerp(pin,pivot,S(f,.012,.284))
  lift=.0 if j==3 else 1.
  for idx,(A,B)in enumerate(zip(q,endpt)):
   r=np.array(A).reshape(-1,2)-pin
   D=np.array(B).reshape(-1,2)
   if idx==1:D-=target
   if idx==2:D[:2]-=target
   H=drift+lerp(r,D*lift,h)
   path.append(tuple(H.ravel()))
  v.curve(path,N)
 a=np.linspace(0.,1.,85)
 cc=min(c,.541)
 show=1.-S(cc,.206,.592)
 b=.421+(.146+.16*show)*(a-.5)*2
 e,_,normal=arc.points(b)
 z=eye.width(b,c)*(1.-.465*c)
 mid=e+normal*(z-3+29.6*show)[:,None]
 delta=normal*(show*(.21+3.12*np.sin(a*pi)**.62))[:,None]
 # The fine lid crease lands above the smile.
 X=650+55*a
 Y=441.-49.5*a+24.5*a*a
 to=np.stack(aim(X,Y),axis=1)
 ink=np.stack([14.*np.sin(a*pi)**.6*.43,-16.*np.sin(a*pi)**.61],1)
 k=S(f,.23,.896)
 eye.tapered(v,lerp(mid-delta,to-ink,k),lerp(mid+delta,to+ink,k),N)

def makesmile(v,t,d):
 u=t-EYE+.0145*S(t,51.85,51.991)*(1.-S(t,52.02,52.159))
 c,p,a,f,w,g=live.glance(u)
 hi,lo=live.edge(u,c,p,a,w)
 m=S(t,d.curve,d.seat)
 k=S(m,.044,.9)

 folded=(np.array([(650.,456.),(672.,433.),(714.,418.),(743.,445.)])-[697.,444.])*(872/94.)
 for q in (hi,lo):
  q.k=lerp(q.k,folded,k)
 if c<.99999:
  with v.at():
   v.clipshape(shape(tuple(hi.k[0]),hi.letter(),lo.letter(False),()))
   v.all(0xfffffcf4)
   y=live.height(u)-23.-4.*event(u,1.3,.74)
   reflections(v,t,g,y,c,d)
 live.under(v,lo,c,1.)
 chord(v,m,hi,c)
 if t<d.station:
  with density(v,1.-S(t,d.decline,d.station)):
   live.expression(v,u,c,p,w,f)

def reveal(v,t,d):
 p=res(t,WINK,WINK+DURATION)
 slide=S(t,d.turn,d.edge_time)
 v.all(L)
 v.dot(958.,521.,lerp(1153.,513.+27.*p,slide),C)

def planes(v,t,d,bx,by,w):
 p=eased(t,d.startink,d.inked,d.rate,.412)
 if p<.003:return
 x,y,z,a=case(t)
 h=1.-eased(t,d.zoomend-.17,52.482,.46,.412)
 gain=1.+d.glide*2.67*h
 Lx=x+(bx-x)*S(t,d.startink-.127,d.headend)
 Ly=y+(by-y)*S(t,d.startink-.127,d.headend)
 with v.at():
  if p<1.:v.c.saveLayer(None,None)
  gx,gy,ratio,_=case(t)
  with v.at(Lx,Ly,gain*z/ratio):
   v.c.translate(-gx,-gy)
   stage.framegirl(v,res(t,WINK,WINK+DURATION))
  if p<1.:
   dx,dy=d.origin
   with v.at(dx,dy,d.sx,0.,1.):
    brush(v,0.,0.,(d.dist(t)-dx-.5*d.feather)/d.sx,d.feather/d.sx)
   v.c.drawPaint(sk.Paint(Color=round(255*S(p,0.,d.hue))<<24,BlendMode=sk.BlendMode.kDstIn))
  n=S(t,*d.delay)
  if n<1.:
   with v.at(bx,by,w,0.,w*.717):
    brush(v,0.,19.,d.guard*552.*(1.-n)-n*176.,180.,True)
  if p<1.:v.c.restore()

def transfer(v):
 t=v.t
 d=cue
 x,y,z,a=case(t)
 bx,by,w,_,kx=flow(d,t)
 reveal(v,t,d)
 if t<d.inked:planes(v,t,d,bx,by,w)
 else:stage.framegirl(v,res(t,WINK,WINK+DURATION))
 cov=1.-S(t,52.231,52.294)
 if cov>.0008:
  with v.at(bx,by,w,a*kx):
   with density(v,cov):makesmile(v,t,d)
 if t<d.fade[1]:stage.rubbing(v,t-EYE,1.-S(t,*d.fade))
 stage.opening(v,S(t,*d.move))
