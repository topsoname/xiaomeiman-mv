"""The dog is still the album's exposure. The same inked point lifts clear
of its corner when the breath reaches the petiole, then banks over the type."""
from breeze6_stage import *
A=62.321
B=63.506
FIX=turner.OPEN
sway=K(FIX,0.,62.714,23.,62.857,38.,63.056,21.,63.387,0.)
rise=K(FIX,0.,62.789,-73.,62.978,-39.,63.166,-9.,63.443,0.)
roll=K(FIX,0.,62.755,-8.3,62.922,-1.7,63.067,4.1,63.367,0.)
stretch=K(FIX,0.,62.892,.092,63.149,.041,63.396,0.)
def age(t):
 return keys(t,((FIX,.0,.0),(62.835,.189,.834),(63.049,.354,.861),(63.385,.651,.977),(63.66,.944,1.)))
def pilot(t):
 u=age(t)
 shift=complex(sway(t),rise(t))
 return (complex(leaf.X(u),leaf.Y(u))+shift,leaf.W(u)*(1.+stretch(t)),
         leaf.ROLL(u)+roll(t),leaf.FOLD(u))
def initial(v,t):
 if t<=FIX:return turner.slip(v,t)
 u=age(t)
 drift=complex(sway(t),rise(t))
 z,w,twist,fold=pilot(t)
 leaf.close(v,u,drift,roll(t),1.+stretch(t))
 cuff=1.-S(abs(fold),.026,.321)
 if cuff<.001:return
 # A single silhouette grows a cambered top facet as the blade rolls.
 # Both ends stay attached to the tapered petiole of the same outline.
 with v.at(*xy(z),w/460.,twist):
  if fold>.0:
   h=47.*fold
   v.curve([(-341.,h+6.),(-298.,.51*h+4.,-263.,4.,-214.,1.),
       (-247.,-7.,-314.,.45*h-6.,-341.,h-6.),()],N,a=cuff)
  r=37.*cuff
  v.curve([(-224.,0.),(-121.,-r,65.,-.782*r,226.,-.0),
        (71.,2.8,-119.,1.6,-224.,0.),()],N,a=sat(2.*cuff))
  v.curve([(-186.,-2.),(-99.,-.5*r,-21.,-.48*r,83.,-.28*r),
        (-81.,-.27*r,-151.,-.07*r,-186.,-2.),()],C,a=.87*cuff)
def print_(v,t):
 u=t-printday.T0
 if t<62.414:return printday.paper(v,u,True)
 if t>=62.766:return
 with window(v,-33.,-28.,1112.,1174.,1.-S(t,62.482,62.741)):
  printday.paper(v,u,True)
  # The image nearest the puppy's eye is the last part left on the page.
  phase=S(t,62.414,62.756)
  d=.855-.519j
  p=525.+496.j+d*lerp(-746.,1592.,phase)
  gradient(v,p-d*1286.,p,[tint(C,.198),WH],[.0,1.],sk.BlendMode.kDstIn)
def gust(v,t):
 if not 62.558<t<62.936:return
 k=breath(t,62.558,62.779,62.936)
 p=shape((732.,384.),(763.,337.,722.,297.,766.,249.),(775.,239.,792.,233.,808.,218.))
 v.trace(p,S(t,62.558,62.864),C,5.5,.936*k,S(t,62.747,62.979))
def print_in_wind(v,draw):
 t=v.t;u=t-leaf.START
 # The ivory leaf stays distant behind the near arc. It clears the
 # silhouette before the front of the hero leaf unfolds.
 if t<63.161:
  a=S(t,62.049,62.818)
  v.all(mix(C,P,a))
  k=S(t,62.236,63.016)
  if k>.0:
   with bay.wash(v,k):
    leaf.cloud(v,-73.+u*21.,154.,496.)
    leaf.cloud(v,2008.-45.*u,683.,456.)
   w=S(t,62.266,62.985)
   with v.at(63.*(1.-w),-271.*(1.-w)):
    turner.blend(v,S(t,62.246,62.948),leaf.corner,u)
  if t>62.592:leaf.wake(v,u)
  if t>62.934:turner.blend(v,S(t,62.934,63.161),leaf.flying,u)
 else:turner.background(v,t)
 print_(v,t)
 if t<62.672:turner.blend(v,1.-S(t,62.407,62.672),printday.first,t-printday.T0)
 turner.right(v,t)
 gust(v,t)
 initial(v,t)
 if t>=62.655:turner.blend(v,S(t,62.676,62.767),leaf.lyrics,u)
def install():mount('draft',A,B,print_in_wind)
