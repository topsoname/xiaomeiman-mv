"""The amber mark, lifted from the moonlit sea on the whale's back.
The flower is the next exposure of that mark. Keep the hand landing fixed.
"""
from oa_breach import *
from voyage_whale import Whale
import offering,pollen
from indicate import turn
import breathingsea
GOLD=0xffffc16a
ICE=0xffbde4ff
PINK=0xffff8573
def span(m,q,th):
 a=np.interp(q,m.stations,m.top)
 b=np.interp(q,m.stations,m.bottom)
 return m.skin(q,a+(b-a)*th)
def skin(m,a,b,h0,h1,amp,ink,s,t):
 x=m.stations
 g=(x-a)/(b-a)
 f=np.sin(pi*np.clip(g,0.,1.))**1.38
 center=h0+h1*(np.clip(g,.0,1.)-.5)
 k=m.top+(m.bottom-m.top)*center
 thickness=f*amp*(1.+.15*np.sin(5.4*g+t))
 keep=(x>=a)&(x<=b)
 one=m.surface(k-thickness)[keep]
 two=m.surface(k+thickness)[keep]
 if one.shape[0]>1:m.v.path(pathxy(np.r_[one,two[::-1]],True),ink,0.,s)
def crown(m):
 v=m.v
 t=v.t
 u=t-166.14
 a=S(t,166.367,166.706)*(1.-S(t,168.335,169.532))
 if a<.005:return
 # Dorsal plane. Keep the leading white facet pale enough that the
 # stellar freckles and the little eye are still the strongest marks.
 skin(m,-483.,349.,.213,.049,.092,0xffffdc98,.274*a,u)
 skin(m,-471.,-78.,.197,.087,.039,WH,.839*a,u)
 skin(m,-427.,-316.,.212,.013,.009,C,.89*a,u)
 # Grazing blue from the water as it leaves the ribbed underside.
 skin(m,-435.,223.,.852,.09,.038,0xff78b7ea,.367*a,u)
 skin(m,-377.,-81.,.855,.062,.008,0xffdcf3ff,.556*a,u)
 skin(m,26.,303.,.729,.083,.016,0xfffdf3de,.426*a,u)
 # Catch the moon once across the damp back, not separately on each spot.
 k=pump(t,166.443,166.923,167.348)
 if k>.004:
  q=S(t,166.485,167.274)
  x=-432.+285.*q
  X,Y=span(m,x,.211*(1.-S(t,166.933,167.27)))
  z=m.scale
  pool(v,X,Y,95.*z,52.*z,GOLD,.382*k)
  skin(m,x-112.,x+72.,.162,.026,.023,0xffffb761,.476*k,u)
  v.star(X,Y,11.7*z,0xffffbd5e,.818*k,23.-31.*q,1.306)
  v.star(X,Y,7.1*z,WH,k,23.-31.*q,1.26)
def eye(m):
 v=m.v;u=m.clock
 a=S(v.t,166.464,166.664)*(1.-S(v.t,168.282,169.14))
 h=event(u,.67,.23)
 if h>.575 or a<.003:return
 k=a*(1.-S(h,.0,.555))
 x,y=m.skin(-251.,.19)
 z=m.skin(-222.,.19)
 d=hypot(*(z-[x,y]))/29.
 with v.at(x,y,d,degrees(atan2(z[1]-y,z[0]-x)),d*(1.-h)):
  # A small reflected bead of moonlight remains in the lower edge of the eye.
  v.oval(3.1+.33*sin(u*3.),4.72,7.5,4.77,0xff537cbd,.614*k)
  v.dot(4.46,3.89,1.73,0xffffe4ac,.961*k)
def breath(v,u):
 p=pump(u,1.022,1.181,1.575)
 if p>.002:
  x,y,_,_=voyage.jet_origin(u)
  pool(v,x,y-12.,107.,79.,P,.273*p)
  pool(v,x,y-13.,42.,39.,GOLD,.251*p)
def held(v,x,y,r,tip=None):
 t=v.t
 k=S(t,167.55,167.825)*(1.-S(t,170.992,171.548))
 if k<.001:return
 f=.79+.138*sin(t*4.7)+.34*pump(t,170.116,170.382,170.692)
 a=k*f
 pool(v,x,y,r*3.54,r*3.41,GOLD,.172*a)
 pool(v,x,y,r*1.84,r*1.84,BERRY,.274*a)
 if tip:
  g=pump(t,170.158,170.362,170.652)
  if g>.0:
   X,Y=tip
   pool(v,X,Y,72.,62.,GOLD,.22*g)
   pool(v,X,Y,29.,24.,WH,.343*g)
def cocoon(v,x,y,r):
 # The girl rises in a larger exposure of the moon, still edged in twilight.
 k=S(v.t,169.09,169.905)*(1.-S(v.t,171.129,171.59))
 if k<.001:return
 pool(v,x,y,r*1.91,r*1.987,ICE,.194*k)
 pool(v,x,y,r*1.477,r*1.469,0xffffdfa1,.281*k)
 pool(v,x,y,r*1.31,r*1.31,C,.177*k)
def install():
 if getattr(Whale,'_oa_crown',False):return
 Whale._oa_crown=True
 abd=Whale.abdomen;watch=Whale.eye
 def back(m):
  abd(m)
  if 166.36<m.v.t<169.54:crown(m)
 def blink(m):
  watch(m)
  if 166.44<m.v.t<169.21:eye(m)
 Whale.abdomen=back
 Whale.eye=blink
 air=breathingsea.breeze
 def blow(v,u,*a,**kw):
  if 167.162<v.t<167.72:breath(v,u)
  return air(v,u,*a,**kw)
 breathingsea.breeze=blow
 frozen=voyage.blossom
 def petal(v,x,y,r,spin,tip=None):
  if 167.55<v.t<169.39:
   r*=1.+.33*pump(v.t,167.562,167.94,169.194)
   held(v,x,y,r)
  return frozen(v,x,y,r,spin,tip)
 voyage.blossom=petal
 take=offering.petal
 def catch(v,u,tip,p):
  if 169.39<=v.t<171.55:held(v,*p[:3],tip)
  return take(v,u,tip,p)
 offering.petal=catch
 moon=voyage.moon
 def moonrise(v,x,y,r,*a,**kw):
  if 169.09<v.t<171.59:cocoon(v,x,y,r)
  return moon(v,x,y,r,*a,**kw)
 voyage.moon=moonrise
