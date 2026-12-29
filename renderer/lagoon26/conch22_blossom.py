"""Film strip study: hold a word in the floral centre, then share the space.
A blue petal grows out of the outgoing title ink and hands off to its own star.
The exit and flight to the following seascape retain the old geometry.
"""
from math import radians
import stitch_bloom as b
from stitch_bloom import S,C,N,R,U,lerp,sin,pi,tau,cos,xy,event,arrive,res
from indicate import keys
import cut

def sprouts(v,stamp,x,r):
 # Prevent the early stems outrunning their buds while the bloom unfolds.
 # When the last pair is seated, the old animation resumes at the same angle.
 if stamp>=108.368:return b.branches(v,stamp,x,r)
 u=stamp-b.FOCUS
 with v.at(x,518.,r/500.,7.*u):
  for i in range(18):
   offset=abs((20.*i+90.+180.)%360.-180.)/180.
   at=107.793+.161*offset
   appear=S(stamp,at,at+.274)
   if appear<.001:continue
   bud=S(stamp,at+.035,at+.393)
   wave=event(stamp,at+.203,.359)
   reach=bud+.064*wave
   angle=(1.-bud)*(-24. if i%2 else -8.)+3.3*wave
   with v.at(0.,0.,1.,i*20.):
    length=lerp(283.,395.,appear)
    if i%2:
     stop=lerp(284.,397.,reach)-9.*(1.-S(bud,.65,.94))
    else:stop=lerp(283.,421.,reach)
    stop=min(length,max(278.,stop))
    v.line(277.,.0,stop,.0,N,5.,appear*S(bud,.0,.211))
    star=min(stop-6.,lerp(277.,335.,appear))
    v.star(star,0.,(13.+10.*sin(u*4.+i))*bud*S(bud,.15,.57),N)
    if i%2==0:
     v.flower(lerp(283.,443.,reach),0.,(69.+7.*sin(u*3.+i))*reach,
              R if i%4 else U,C,i*15.+u*37.+angle)
    else:
     b.days.leaf(v,lerp(284.,397.,reach),6.*S(bud,.12,.72),159.*reach,21.*sin(u*2.+i)+angle,N,C,.81)
     v.dot(lerp(283.,475.,reach),-38.*reach,10.*bud,R)
    v.dot(lerp(282.,300.,appear),38.*appear,10.*bud,R if i%2 else U)


def phase(t):
 if t>=109.761:return t
 return keys(t,[(107.69,107.743,.64),(108.13,107.958,.35),(108.646,108.172,.493),
                (109.079,108.51,1.107),(109.506,109.329,2.145),(109.761,109.761,1.)])

def print_head(v,t,z,w):
 # During the title animation the outer ring was a blue disc.
 # Its positive colour folds into a five-petal shape, in reverse of
 # the blossom-to-sun transformation on the way out of this shot.
 start=107.803
 unroll=S(t,start,108.195)
 angle=S(t,start+.023,108.301)
 drift=S(t,108.611,109.043)
 puff=S(t,108.761,109.029)
 p=complex(-61.*drift+13.*sin(pi*drift),-132.*drift)
 grow=1.-.112*event(t,108.283,.55)
 size=lerp(w,60.*grow,unroll)*(1.-puff)
 c=U
 spot=17.*S(t,108.917,109.027)
 if t>start:
  v.dot(*xy(z),w,C)
  with v.at(*xy(z+p),size,61.*angle+21.*drift+6.):
   for i in range(5):
    v.oval(0.,-.48*angle,2.-1.305*angle,2.-.94*angle,c)
    v.c.rotate(72.)
   v.dot(0.,0.,.224*angle*(1.-puff),C)
  v.star(*xy(z+p),spot,U,1.,tau*(t-b.FOCUS))
 
def dial(v,t,x,r):
 u=t-b.FOCUS
 src,rot=b.disk(t,2)
 k=S(t,107.65,108.071)
 edge=S(t,107.718,107.981)
 z=lerp(src,x+518.j,k)
 w=lerp(216.,282.*r/500.,k)
 # Keep the outline aligned to the title turn, and keep branch rotation linear.
 stamp=phase(t)
 room=S(t,107.80,108.41)*(1.-S(t,109.46,110.039))
 pivot=11.*room
 with v.at(0.,z.imag-518.+pivot):
  with v.at(z.real,518.,1.,7.*(t-stamp)):
   with v.at(0.,-518.):sprouts(v,stamp,0.,w*500./282.)
 if t<=107.803:
  with v.at(*xy(z),w/216.,rot*(1.-edge)):
   v.dot(.0,.0,216.,U)
 elif t<109.033:print_head(v,t,z+pivot*1j,w)
 else:
  v.dot(z.real,z.imag+pivot,w,C)
  v.star(z.real-61.,z.imag+pivot-132.,17.+4.*S(t,109.033,109.114),U,1.,tau*u)
 if t<107.866:b.lettering(v,t,2,z,w,rot,1.-S(t,107.686,107.866),1.-S(t,107.644,107.848),.0)
 if edge>.0:
  with v.at(z.real,z.imag+pivot,w/282.,7.*u):
   v.dot(.0,.0,282.,N,edge,5.)
   v.dot(.0,.0,266.,R,S(t,107.799,108.104),2.)
   for i in range(10):v.arc(.0,.0,247.,36.*i-23.*u,24.*edge,U,5.,edge)
 return pivot

def words(v,t,x,lift):
 # Align the two left rows on the ink rather than the body of the glyphs.
 v.sing('pattern',341.,378.,117.,N,'m700',1.113,0,2,how='rise',amplitude=.45)
 v.sing('pattern',432.5,607.,209.,[R,R],'m900',1.075,2,4,how='bloom',amplitude=.72)
 v.sing('pattern',744.,641.,103.,N,'m700',1.,4,5,how='rise',amplitude=.48)
 text,cues=b.Q['pattern']
 a=t-cues[5]+.157
 c=t-cues[6]+.143
 move=S(t,cues[6]-.321,cues[6]-.027)
 ang=-7.2+2.1*move
 size=170.
 gap=.55*size
 with v.at(x,519.+lift,1.,ang):
  if a>.0:
   f=arrive(a,.0,.249)
   sz=(size+14.*(1.-move))*(.72+.28*f+.019*event(a,.074,.245))
   v.char(text[5],-gap*move,15.*(1.-f),sz,N,'m900',S(a,.0,.141),-7.*(1.-f))
  if c>.0:
   f=arrive(c,.0,.238)
   v.char(text[6],gap+18.*(1.-f),13.*(1.-f),size*(.6+.4*f+.017*event(c,.05,.23)),N,'m900',S(c,.0,.126),6.*(1.-f))
 v.star(x+65,652+lift,29*arrive(t,cues[6]-.061,.396),R,1,tau*(t-b.FOCUS))

def bloom(v):
 t=v.t;x,r=b.medallion(t)
 room=S(t,107.80,108.41)*(1.-S(t,109.46,110.039))
 r=r*lerp(1.,.954,room)
 p=res(t,b.FOCUS,b.END)
 v.all(C)
 b.shift(v,t);b.ribbon(v,t)
 # The branching mask expects its centre y at 518 in the translated canvas.
 # Correct both the explicit centre and its parent translation.
 lift=dial(v,t,x,r)
 words(v,t,x,lift)
 if t>=b.sunlace.LIFT:
  off=(r-(463.+17.*p))*.886*cos(radians(160.+7.*(t-b.FOCUS)))
  b.dawn(v,t,x+off)

def install():
 """Install after stitch_cut, with isle6_scene retained for the second reel."""
 prior=cut.draw
 if getattr(prior,'_blue_petal',False):return
 def draw(v):
  if 107.706<=v.t<110.593:return bloom(v)
  return prior(v)
 draw._blue_petal=True
 cut.draw=draw
