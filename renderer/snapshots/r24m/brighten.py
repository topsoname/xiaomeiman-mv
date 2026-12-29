"""One continuous lift from nose-to-nose through the laugh."""
from paper import *
from indicate import xy
import liftcoat as act
import dualprint as pair
START=196.842

def sweep(t):
 d,q=pair.camera(t)
 # Give the head room before the first lift. Start the push after
 # most of the rotation, on the open vowel. Her eye lands at the
 # same position in the next portrait.
 j=S(t,196.941,197.859)
 h=S(t,197.659,199.111)
 a=S(t,197.559,198.999)
 rise=17.*event(t,197.107,.583)-2.64*act.CHEST(t)
 d=lerp(d,428.+146.j,j)+(-114.-36.j)*h+1.j*rise
 return d,lerp(q,1.026,j)+.288*a
def paint(v,t):
 v.all(C)
 x=lerp(pair.MID,1288.+511.j,S(t,197.099,197.812))
 r=lerp(453.+31.*pair.progress(t),578.,S(t,197.138,198.191))
 v.dot(*xy(x),r,mix(F,R,S(t,197.283,197.764)))
 d,q=sweep(t)
 k=S(t,START,197.097)
 if k<1.:pair.together(v,d,q)
 if k<=0.:return
 if k<1.:
  v.c.saveLayerAlpha(None,round(k*255))
  v.all(C)
  v.dot(*xy(x),r,F)
 with v.at(*xy(d),q):
  act.live(v,t)
 if k<1.:v.end()
def lyric(v,t):
 a=1.-S(t,196.944,197.208)
 if a:
  v.c.saveLayerAlpha(None,round(255*a))
  for j in (0,1):pair.lyric(v,t,j)
  v.end()
 for j in range(3):
  v.sing('again',193.+185.*j,(455.,465.,448.)[j],(177.,157.,164.)[j],[R,N,N][j],'m900',1.13,j,j+1,how='rise',r=[4.,-2.,-6.][j],lead=.176,amplitude=.57)
 u=S(t,198.061,198.677)
 if u:v.trace(shape((217.,588.),(246.,629.,375.,651.,471.,602.)),u,R,5.96)
 v.flower(495.,592.,26.*fly(t,198.605,.293),R,C,32.*(t-197.))
def draw(v,t):
 paint(v,t)
 lyric(v,t)
