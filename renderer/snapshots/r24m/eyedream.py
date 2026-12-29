"""The little star slips off the paw. A moon turns into the lash of a closed eye."""
import cradlemotion as k
import moonwake as dream
import moonpaw as cat
import dawneye as dawn
import eyelid as eye
from afterglow import Bay
from night import *
from math import acos
from moonpaw import xy
from acting_curves import Curve
BEGIN=153.665
DROP=153.676
READY=154.289
SETTLE=154.172
SEGMENTS=132
STOPS=np.linspace(-.5,.5,SEGMENTS+1)
MARK=1301+530j
def field(v,t):
 v.all(MN)
 with v.at():
  v.disc(*xy(MARK),742.)
  v.all(L)
  d=dawn.cues(t)
  dawn.actor(v,t,d,Bay(t,d).face)
def letters(v):
 v.sing('dawake',224,307,117,C,'m650',1.116,0,2,how='rise')
 v.sing('dawake',251,497,141,C,'m800',1.117,2,4,how='bloom')
 v.sing('dawake',280,709,172,P,'m900',1.08,4,6,how='rise')
def arcs(hub,m):
 edge,ri=dream.shape_at(2.,m,hub,371.)
 delta=edge-hub
 d=abs(delta)
 down=-delta/d
 x=-1j*down
 a=(371.**2-ri**2+d*d)/(2.*d)
 z=STOPS*2.
 th=z*acos(-a/371.)
 f=z*acos((d-a)/ri)
 p=hub+371.*(x*np.sin(th)+down*np.cos(th))
 q=edge+ri*(x*np.sin(f)+down*np.cos(f))
 return np.stack([p.real,p.imag],-1),np.stack([q.real,q.imag],-1)
def final_lid(t,p):
 d=dawn.cues(t)
 up,lo=dawn.guides(d)
 s=np.linspace(0.,1.,SEGMENTS+1)[::-1]
 base,_,norm=up.points(s)
 w=eye.width(s,d.c)[:,None]
 tip=base+norm*(w*(1.-.465*d.c))
 left=base-norm*(.55+.465*w*d.c)
 x,y,z=dawn.camera(t)
 P=np.array([x,y])+np.array([-z,z])*left
 Q=np.array([x,y])+np.array([-z,z])*tip
 return P,Q
def travel(u,ramp):
 # Ease in and out with a half-sine of acceleration. Keep the
 # middle of the track at one speed while the aperture opens.
 t=sat(u)
 a=min(t,1.-t)
 v=min(a,ramp)
 x=(a-.5*(v+ramp/pi*sin(pi*v/ramp)))/(1.-ramp)
 return x if t<.5 else 1.-x
def center(t,m):
 return lerp(m.hub,MARK,travel(res(t,BEGIN,154.268),.307))
def radius(t):
 return lerp(391.,742.,travel(res(t,153.746,154.278),.275))
def released(t):
 u=t-k.START
 m=k.pose(u)
 bead,alpha=k.star_at(u)
 return center(t,m)+bead-m.hub
@lru_cache(1)
def start_pos():
 dt=.0001
 p=released(DROP)
 vel=(released(DROP+dt)-released(DROP-dt))/(2.*dt)
 return p,vel
def bez(t,t0,t1,p,q,m,n):
 x=res(t,t0,t1)
 return lerp(p,q,sc(x))+(t1-t0)*x*(1.-x)*((1.-x)*m-x*n)
def trailkey(t):
 if t<=DROP:return released(t)
 z,m=start_pos()
 mid=466.+797j
 v=-647.-1631.j
 turn=154.003
 if t<turn:return bez(t,DROP,turn,z,mid,m,v)
 if t<154.38:return bez(t,turn,154.38,mid,427.+293j,v,0j)
 return 427.+293j+4.*sin((t-154.38)*3.1)**2+31j*S(t,154.38,154.788)
def bead(t):
 # Clear the lower quadrant of the growing disc, preserving both the
 # tangent on release and the tangent arriving at the first word.
 return trailkey(t)+(-37.+22j)*event(t,DROP,.453)
def tuck(t):return S(t,153.761,153.907)
def rosette(t,m):
 q=tuck(t)
 return m.hub+217j*q,1.-.79*q
def trail(t,m):
 origin,scale=rosette(t,m)
 root=origin+scale*(m.anchor-m.hub)
 span=1.-S(t,DROP,153.817)
 length=259.*span
 bend=32.*sin((1.-span)*pi)
 # Parametrize the vertical coordinate linearly so we know exactly
 # where the little pearl rides as the slack comes back to the paw.
 d0=-8.*scale
 u=(235.*span-d0)/(length-d0)
 y=lerp(d0,length,u)
 x=3.*bend*u*(1.-u)*(1.-2.*u)
 return root,d0,bend,length,x,y,span
def combine(v,f,a,b):
 # Weight the coverages, not the resulting foreground over itself.
 # This keeps the outline from fattening as a circle becomes a path.
 j=round(255*f)
 if not j:a();return
 if j==255:b();return
 v.c.saveLayer(None,None)
 v.c.saveLayerAlpha(None,255-j)
 a()
 v.end()
 p=sk.Paint()
 p.setAlphaf(j/255.)
 p.setBlendMode(sk.BlendMode.kPlus)
 v.c.saveLayer(None,p)
 b()
 v.end()
 v.end()
def ribbon(v,t,hub,m):
 b,alpha=k.star_at(t-k.START)
 if t<=DROP:
  cat.wire(v,m,b,alpha,1)
 elif t<153.817:
  root,d0,bend,end,x,y,span=trail(t,m)
  def straight():
   q=k.ribbon(alpha)
   v.line(*xy(root+d0*q),*xy(root+end*q),R,3.65)
  def curved():
   with v.at(*xy(root),1.,-degrees(alpha)):
    v.curve([(0.,d0),(bend,lerp(d0,end,1./3.),-bend,lerp(d0,end,2./3.),0.,end)],R,3.65)
  combine(v,S(t,DROP,DROP+.014),straight,curved)
  bead=root+k.ribbon(alpha)*(y-1j*x)
  v.dot(*xy(bead),5.4*span**.38,R)
  v.dot(*xy(bead),2.55*span**.38,C)
def golden(v,t):
 z=bead(t)
 if t<=DROP:angle=-degrees(k.star_at(t-k.START)[1])
 else:
  spin=res(t,DROP,154.38)
  angle=-degrees(k.star_at(DROP-k.START)[1])+211.*ease(spin)+19.*S(t,154.388,155.21)
 size=45.-18.*S(t,153.942,154.26)+9.*event(t,154.248,.339)
 a=event(t,153.79,.62)
 if a>0.:
  # A taper follows close to the moving point, never outliving it.
  trail=[bead(t-.0153-j*.0064) for j in range(19)]
  for j,(x,y) in enumerate(zip(trail,trail[1:])):
   k0=1.-j/18.
   v.line(*xy(x),*xy(y),P,(3.58*k0+.39)*a,.9*a*k0**.39)
 cat.lantern(v,z,-radians(angle),size)
def actor_late(v,t,hub,outer,inner,d):
 # The curve has the correct shape before the last lash finishes growing.
 f=S(t,153.984,SETTLE)
 offset=hub-MARK
 x,y,sc0=dawn.camera(t)
 with v.at(*xy(offset)):
  if f>=1.:
   with v.at(x,y,-sc0,0,sc0):dawn.seam(v,dawn.guides(d)[0],1.,N)
  elif f>.0001:
   up,_=dawn.guides(d)
   with v.at(x,y,-sc0,0,sc0):
    for j,z in enumerate((.922,.865,.809,.754)):
     s=(1.-z)*SEGMENTS
     i=int(s)
     a=lerp(inner[i],inner[i+1],s-i)
     b=lerp(outer[i],outer[i+1],s-i)
     org=lerp(a,b,.535)
     with v.at():
      target,_,n=up.points(z)
      target=target-.29425*n
      fixed=np.array([(x+offset.real-org[0])/sc0,(org[1]-y-offset.imag)/sc0])
      v.c.translate(*lerp(fixed,target,S(t,154.139,SETTLE)))
      v.c.scale(f,f)
      v.c.translate(*(-target))
      v.curve(dawn.curve_fan(up,1.,j),N)
  with v.at(x,y,-sc0,0,sc0):
   show=S(t,153.989,154.217)
   if show>0:dream.blend(v,show,dawn.brow,d)
   for j in range(5):
    stroke=S(t-.012*j,153.936,154.124)
    v.line(141+54*j,280.,141+54*j-43.*stroke,280.+70.*stroke,R,11.,stroke)
def amber(v,m,u,t):
 f=S(t,153.713,153.831)
 if f<=.0001:
  dream.printkit(v,m,m.hub,371.,u)
  return
 pos,scale=rosette(t,m)
 color=(int(f*255+.5)<<24)+(P&0xffffff)
 mask=sk.ColorFilters.Blend(color,sk.BlendMode.kSrcATop)
 v.c.saveLayer(None,sk.Paint(AntiAlias=True,ColorFilter=mask))
 with v.at(*xy(pos),scale):
  v.c.translate(*xy(-m.hub))
  dream.printkit(v,m,m.hub,371.,u)
 v.end()
def sweep(t,start,stop,lag):
 f=np.clip((t-start-lag*STOPS)/(stop-start),0.,1.)
 return (.5-.5*np.cos(pi*f))[:,None]
def contours(t,m,hub):
 bottom,top=arcs(hub,m)
 A,G=final_lid(t,0.)
 offset=np.array(xy(hub-MARK))
 bend=sweep(t,153.766,154.135,.072)
 taper=sweep(t,153.777,154.122,.072)
 mid=lerp(.5*(bottom+top),.5*(A+G)+offset,bend)
 thick=lerp(.5*(bottom-top),.5*(A-G),taper)
 return mid+thick,mid-thick
def inking(v,x,y,c,a=1.):
 v.poly(list(x[::-1])+list(y),c,a=a)
def crescent(v,t,m,hub,x,y):
 if t<153.73:
  def orb():
   shadow,s=dream.shape_at(2.,m,hub,371.)
   with v.at():
    v.disc(*xy(shadow),s,True)
    v.dot(*xy(hub),371.,P)
  combine(v,S(t,153.668,153.73),orb,lambda:inking(v,x,y,P))
  return
 # One unbroken curve. A band of navy replaces the yellow from
 # its underside, a little earlier at the edge by the falling star.
 shade=sweep(t,153.867,154.103,.092)
 if shade[-1,0]<1.:
  inking(v,x,y,P,1.-S(t,154.075,154.149))
  if shade[0,0]>0.:inking(v,x,lerp(x,y,shade),N)
 else:inking(v,x,y,N)
def daylight(t):
 return mix(mix(D,U,S(t,153.741,154.047)),L,S(t,153.839,154.224))
def close(v,t):
 u=t-k.START
 m=k.pose(u)
 d=dawn.cues(t)
 hub=center(t,m)
 r=radius(t)
 a=1.-S(t,153.727,154.033)
 v.all(mix(D,MN,S(t,153.682,154.001)))
 if a>.001:dream.blend(v,a,dream.sky,u,m.hub,371.)
 with v.at():
  v.disc(*xy(hub),r)
  v.all(daylight(t))
 v.dot(*xy(hub),r,SB,.54*(1.-S(t,153.874,154.073)),3.)
 outer,inner=contours(t,m,hub)
 if t<SETTLE:crescent(v,t,m,hub,outer,inner)
 if t<153.907:
  with v.at(*xy(hub-m.hub)):
   ribbon(v,t,hub,m)
   amber(v,m,u,t)
   dream.blend(v,1.-S(t,153.718,153.857),dream.wink,m,m.hub,371.,u)
 if t>153.936:actor_late(v,t,hub,outer,inner,d)
 if t<153.823:
  dream.blend(v,1.-S(t,153.681,153.823),dream.letters,u,1.)
def wake(v):
 t=v.t
 if t<=BEGIN:dream.sleep(v)
 else:
  if t<READY:close(v,t)
  else:field(v,t)
  golden(v,t)
  if t>153.836:letters(v)
