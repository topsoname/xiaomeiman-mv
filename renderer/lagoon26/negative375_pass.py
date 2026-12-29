"""Release stage of the seventh print.
The other prints slide into a shallow fan under the picture the girl is holding.
The same light that wipes the portrait writes her reserved number on the lip.
This is an optical staging change, leaving all eye, ear, toe and shutter beats intact.
"""
from functools import wraps,lru_cache
import rp_album as a
from paper import sk,N,L,S,lerp,sat,event
import sys
LEFT=(-300.07,33.21,.832,-13.738,15.63,1.706)
RIGHT=(442.65,32.1764,.80924,15.51,-28.407,.842)
class Gauge:
 begin=5711.078
 arrive=5778.094
 opposite=-1.17
 onset=5736.47
 central=.058
 end=5825.38
 letin=.30894
 drag=.28205
 focus=1.46
 cold=.062
 blue=.049
 lead=3.69
 drift=2.58
 target=7.19
lens=Gauge()
def sleeves(f,d):
 return 1.+d.central*S(f,d.onset,d.arrive)*S(f,5888.25,d.end)
def address(t,i):
 k=S(t,95.298+.079*i,96.629+.059*i)
 pre=S(t,94.68,95.851)
 x=i*lerp((1168.-90.*pre) if i<0 else (938.-72.*pre),689.,k)
 y=lerp((345.-102.*pre) if i<0 else (-251.+67.*pre),42.,k)
 size=lerp(.348+.129*pre,.91,k)
 roll=lerp(i*(17.-8.*pre),i*11.,k)
 yaw=lerp(i*(22.-38.*pre),i*(-15.),k)
 tilt=-11.*(1.-k)
 return k,(x,y,size,roll,yaw,tilt)
@lru_cache(64)
def point(at,i):
 return address(at/60.,i)[1]
def integral(x,duration):
 if x<.0:return .0
 if x>=duration:return x-duration*.5
 q=x/duration
 return duration*q**3*(1.-q*.5)
def track(f,i,p,d):
 dst=LEFT if i<0 else RIGHT
 first=d.begin; last=d.arrive+(d.opposite if i>0 else .0)
 if f>=last:return dst
 if f<=first:return p
 n=last-first
 c=(f-first)/n
 intro,close=d.letin,d.drag
 start=point(first,i)
 prev=point(first-.05,i);front=point(first+.05,i)
 a=integral(c,intro)
 b=integral(c+close-1.,close)
 # Integrate the incoming velocity. Lateral speed is held in the
 # middle, not pushed to a second peak when the portrait is most legible.
 constant=(a-b)/(1.-.5*(intro+close))
 drift=n*(c-a-.5*intro*constant)
 q=S(f,first,first+4.)
 return tuple(lerp(z,lerp(x,y,constant)+drift*(dx1-dx0)*10.,q)
               for z,x,y,dx0,dx1 in zip(p,start,dst,prev,front))
def projection(f,i,p,d):
 x,y=p[:2]
 xx,yy,*frame=track(f,i,p,d)
 # The two prints keep their ink and the original cool falloff.
 # Use the displacement as the outer transform so the highlight
 # travels with its own paper as the exposure narrows.
 return xx-x,yy-y,(x,y,*frame)
def paint(v,t,i,pose,base,d):
 F=t*60.
 q=S(F,d.begin,d.arrive)
 dx,dy,p=projection(F,i,pose,d)
 stamp=a.slot.sheet3d if t<96.706 else a.sheet3d
 line=a.slot.perspective if t<96.706 else a.perspective
 with v.at(dx,dy):
  pts=line(*p,t)[0]
  k=d.focus*q
  if k>.015:
   pp=sk.Paint()
   pp.setImageFilter(sk.ImageFilters.Blur(k,k,sk.TileMode.kDecal))
   xs,ys=zip(*pts)
   v.c.saveLayer(sk.Rect.MakeLTRB(min(xs)-52.,min(ys)-53.,max(xs)+56.,max(ys)+71.),pp)
  try:
   stamp(v,1 if i<0 else 3,*p)
   v.poly(pts,N,.0,base,True)
   if d.cold*q>.001:
    v.poly(pts,0xff102c57,.0,d.cold*q,True)
   if d.blue*q>.001:
    v.poly(pts,0xff6685af,.0,d.blue*q,True)
  finally:
   if k>.015:v.c.restore()
def clock(f,d):
 return f+d.lead*S(f,5763.47,5772.72)+d.drift*S(f,5774.11,5786.98)
def ink(v,t,u,d):
 f=t*60.
 if d.lead and 5762.<f<5797. and getattr(a.stock,'_dryplate263',False):
  import dryplate263_pass as typeface
  return a.stock.__wrapped__(typeface._Imprint(v,clock(f,d)),t,u)
 return a.stock(v,t,u)
def opening(v,t,u,d):
 q=sleeves(t*60.,d)
 a.table(v,t)
 pitch=a.angle(u)*S(t,95.391,96.674)
 with v.at(959.,536.,.94*q,pitch):
  for i in (-1,1):
   k,p=address(t,i)
   paint(v,t,i,p,.128*k,d)
  ink(v,t,u,d)
  a.image(v,t)
def laid(v,u,slip,show,d):
 t=v.t
 q=sleeves(t*60.,d)
 a.table(v,t)
 with v.at(959.,536.,.94*q,a.angle(u)):
  with v.at(slip[0]*.682,slip[1]*.317,1.,slip[3]*.563):
   for i in (-1,1):
    p=(i*689.,42.,.91,i*11.,i*(-15.),0.)
    paint(v,t,i,p,.128+.036*event(u,.543,.71),d)
  with v.at(*slip):
   weight=sat((1.-slip[2])/.006)
   a.stock(v,t,u,weight)
   v.sq(0.,-43.,746.,746.,L,1.)
   a.blank(v,t,1.)
   if show:a.mark.stamp(v,u)
   a.mark.echo(v,u)
   a.mark.Foot(u).draw(v)
def install():
 old=a.slot.moment;table=a.mark.layout
 if getattr(old,'_darkslide375',False):return
 @wraps(old)
 def rotate(v):
  t=v.t;d=lens
  if not d.begin<t*60.<5914.9:return old(v)
  u=t-a.mark.ROOT
  if t>=96.706:return laid(v,u,(0.,0.,1.,0.),True,d)
  return opening(v,t,u,d)
 @wraps(table)
 def view(v,u,slip,show=True):
  t=v.t;d=lens
  if not d.begin<t*60.<5914.9:return table(v,u,slip,show)
  return laid(v,u,slip,show,d)
 foil=sys.modules.get('littlefoil49')
 if foil is not None and a.image==foil.image:
  wipe=foil.wipe
  guide=a.corners
  @wraps(wipe)
  def expose(v,t,k):
   f=t*60.;d=lens
   if 5768.03<f<5798.48:
    # Only the traveling light runs ahead. Ease the wash back onto the
    # emulsion pass without reversing its motion or double-painting its edge.
    now=lerp(clock(f,d),f,S(f,5788.4,5798.48))
    return wipe(v,now/60.,k)
   return wipe(v,t,k)
  @wraps(guide)
  def focus(v,x,y,w,h,c,z,th,level,amp):
   f=v.t*60.;d=lens
   if 5780.32<f<5798.42:
    level=amp=S(f,5780.34,5798.22-d.target)
   return guide(v,x,y,w,h,c,z,th,level,amp)
  a.corners=focus
  foil.wipe=expose
 rotate._darkslide375=True
 a.slot.moment=rotate
 a.mark.layout=view
