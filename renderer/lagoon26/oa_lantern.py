"""The stitch on the sail becomes a tether. On the opposite side, the
setting sun and its reflection expand into a second warm paper light.
All rays share their bob's position even after the camera passes under it.
"""
from paper import *
from relay import pool,wavelet
from oa_breach import pump
from foreshore import coord
import brine,chochin,lamplit,foreshore
AMBER=0xfffaa55d
MILK=0xffffede2
FROST=0xffa3d6f9
EARLY=158.88
AFTER=163.246
def flight(t):
 return S(t,158.93,159.147)*(1.-S(t,163.017,163.244))
def spark(v,z,r,phi,j=0):
 t=v.t
 a=flight(t)
 if a<.002 or r<.01:return
 if j:
  energy=pump(t,161.532,161.759,162.149)
  a*=S(t,161.53,161.699)
 else:
  energy=pump(t,159.174,159.367,159.682)+pump(t,159.79,160.038,160.393)
 # A pale-hot core, kept inside the existing four points of the charm.
 x,y=coord(z)
 pool(v,x,y,4.89*r,4.29*r,P,(.221+.147*energy)*a)
 pool(v,x,y,2.51*r,2.51*r,P,.354*a)
 v.star(x,y,(.596+.212*energy)*r,WH,a,phi)
 v.dot(x,y,.13*r,WH,a)
 if not j and 159.749<t<160.219:
  # One caustic below the descending star. It stretches as it meets
  # the plane of the sea, then the first full shade takes over.
  u=pump(t,159.749,159.955,160.219)
  if u<.002:return
  h=697.+129.*S(t-159.801,-.082,.756)
  with v.at():
   v.clip(142.,h+1.,846.,391.)
   pool(v,x,h+22.,167.,56.,P,.418*u)
   for k in range(7):
    s=k*.128
    a0=.51+.474*cos(5.87*k+t*15.)
    wavelet(v,x+(k-3.)*13.+19.*sin(t*6.7+4.2*k),h+6.+s**1.7*139.,
            19.+15.*a0,3.+4.7*a0,C if k%2 else P,u*a0*.919)
def surround(v,lt):
 t=v.t
 dry=pump(t,159.865,160.071,160.479) if lt.j==0 else pump(t,161.33,161.665,162.084)
 rise=(1.-lt.sun) if lt.j else S(lt.width,.04,.94)
 a=rise*flight(t)
 if a<.001:return
 q=lt.q
 with v.at(*coord(lt.center),lt.width,lt.angle,lt.height):
  # One cool footprint in air and a smaller warm spill at the paper.
  pool(v,0.,14.*q,742.,281.+306.*q,FROST if not lt.j else AMBER,a*(.183+.087*dry))
  pool(v,.0,.0,613.,139.+294.*q,MILK if not lt.j else P,a*(.219+.131*dry))
  pool(v,.0,.0,488.,89.+263.*q,P if not lt.j else AMBER,a*(.238+.184*dry))
def translucent(v,lamp,ink,sun):
 t=v.t
 strength=flight(t)*ink*(1.-sun)
 if strength<.001:return
 j=lamp.j
 q=lamp.q
 # Warm edges and a pale diffuse centre are tied to the same projected
 # meridians as the bamboo hoops. Leave the ink and seals above them.
 with v.at():
  v.clipshape(lamp.contours())
  for side in (-1.,1.):
   pool(v,side*349.,9.*q,202.,279.*q,0xffed8545 if j else 0xffffba74,.472*strength)
   pool(v,.0,side*233.*q,239.,126.*q,0xffe46534 if j else 0xffff9462,.264*strength)
  x=sin(1.41*lamp.u+.276)*23.
  pool(v,x,-3.*q,318.,238.*q,0xffffecaf if j else WH,strength*(.714 if j else .461))
def mirror(v,t,y,lamp,j,f):
 k=flight(v.t)*f
 if k<.002:return
 x=lamp.center.real
 s=lamp.star.real
 col=0xffffbd57 if j else 0xffffd699
 with v.at():
  v.clip(-30.,y+.87,1974.,342.)
  pool(v,x,y+27.,267.,347.,col if j else FROST,.264*k)
  pool(v,x,y+6.,151.,232.,col,.232*k)
  pool(v,s,y+9.,101.,186.,P,.188*k*(lamp.gain if j else 1.))
  for i in range(24):
   p=(.56+i)/24.
   th=i*2.457-t*(2.27+1.442*(1.-p))
   a=(.505+.491*cos(th))**1.41
   w=(21.+18.*p)*(.49+.64*a)
   y1=y+6.3+((1118.-y)*p**1.546)+3.56*p*sin(.756*th)
   x1=x+(59.+97.*p)*sin(4.219*i)+13.*sin(th*.798)
   wavelet(v,x1,y1,w,2.55+2.6*a+.96*p,col if i%3 else C,k*a*.612)
def install():
 if getattr(foreshore,'_oa_torch',False):return
 foreshore._oa_torch=True
 lamp=foreshore.Lamp.draw
 oldskin=chochin.PaperLight.skin
 oldpull=foreshore.pull
 oldcarry=brine.carry
 reflect=lamplit.reflection
 def carry(v,a,version=1):
  oldcarry(v,a,version)
  if EARLY<v.t<159.616:
   z,r,phi,u=brine.handoff(a,version)
   spark(v,z,r+6.7*event(u,.01,.406),phi)
 def pull(v,lt):
  oldpull(v,lt)
  t=lt.t
  if 159.616<=v.t<AFTER:
   phi=lerp(105.+43.*(t-159.45),180.+32.*lt.u+68.*lt.b,S(t,159.627,160.046))
   r=32.+11.*event(t-157.801,1.516,.259)-3.*S(t,159.691,159.926)+8.*event(t,159.961,.172)
   spark(v,foreshore.comet(t,lt),r,phi)
 def skin(l,v,glow=1.,ink=1.,sun=0.):
  oldskin(l,v,glow,ink,sun)
  if 159.616<=v.t<AFTER:translucent(v,l,ink,sun)
 def lantern(lt,v,reading=1.):
  active=159.616<=v.t<AFTER
  # The sun starts behind the horizon and leaves it when the dolly
  # carries us beneath the paper. Keep its spill on that side of the
  # waterline over the change from Strand.sky to Passage.lamps.
  if active:
   with v.at():
    if lt.j:v.clip(-160.,-266.,2314.,1092.+300.*S(v.t,162.789,162.94))
    surround(v,lt)
  lamp(lt,v,reading)
  if active and lt.j:
   with v.at():
    v.clip(-160.,-266.,2314.,1092.+300.*S(v.t,162.789,162.94))
    spark(v,lt.star,28.*lt.gain,32.*lt.u+68.*lt.b,1)
 def reflection(v,t,y,lamp,j,f=1.):
  if 159.616<=v.t<AFTER:mirror(v,t,y,lamp,j,f)
  return reflect(v,t,y,lamp,j,f)
 brine.carry=carry
 foreshore.pull=pull
 foreshore.Lamp.draw=lantern
 chochin.PaperLight.skin=skin
 lamplit.reflection=reflection
