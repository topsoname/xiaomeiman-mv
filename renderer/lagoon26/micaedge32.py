"""Clock and cat, second blocking pass. The lower edge of the viewing
port is at the inner bevel of the chapter ring. The cat lifts behind
the rail, the observing camera moves simultaneously, and the two velocities
settle into the already animated slight lift on the word "answer"."""
from earlyears32 import *
import earlyears32 as ear
from indicate import keys
from math import exp
from dialskin28 import arcwash
@dataclass(frozen=True)
class Door(Entry):
 ahead:float=.0
 rate:float=1.
 depth:float=331.
 gap:float=.0
 bob:float=.0
 band:float=.754
 inner:float=336.52
 gold:float=.536
 modeB:int=1
 curve:int=1
 shade:float=.589
timing=[
 ((84.012,699.,.0),(84.288,635.,-602.),(84.553,399.,-982.),(84.73,256.,-539.),(84.822,231.,-113.),(84.93,208.,-331.),(85.084,107.,-784.),(85.24,15.,-219.),(85.38,.0,.0)),
 ((84.063,681.,.0),(84.246,639.,-594.),(84.528,394.,-1075.),(84.674,273.,-662.),(84.823,232.,-93.),(84.916,212.,-398.),(85.076,102.,-829.),(85.222,15.,-249.),(85.33,.0,.0)),
 ((84.093,711.,.0),(84.255,650.,-603.),(84.54,425.,-943.),(84.783,234.,-439.),(84.902,199.,-251.),(85.065,116.,-623.),(85.232,25.,-363.),(85.379,.0,.0)),
 ((84.138,686.,.0),(84.27,651.,-548.),(84.531,448.,-891.),(84.873,195.,-613.),(85.101,63.,-468.),(85.338,.0,.0)),
 ((84.017,696.,.0),(84.311,623.,-647.),(84.57,381.,-892.),(84.725,251.,-616.),(84.822,212.,-209.),(84.928,177.,-445.),(85.09,75.,-645.),(85.24,11.,-179.),(85.35,.0,.0)),
 ((84.076,685.,.0),(84.233,651.,-488.),(84.557,409.,-907.),(84.749,242.,-627.),(84.874,199.,-129.),(84.943,182.,-432.),(85.125,61.,-572.),(85.237,14.,-184.),(85.372,.0,.0))]
looking=Door(**vars(gatecard.mod(tint=.56,bright=84.427,clear=85.127,left=18.,spread=.091,railup=84.589,railat=85.182,air=.605,base=.284,more=.276)))
tests=[None,ear.tests[4],looking,looking.mod(curve=0,depth=350.,band=.996,gold=.761,tint=.679,left=26.),
       looking.mod(curve=2,band=.567,gold=.812,inner=339.6,tint=.534,depth=298.,left=7.,ahead=.017),
       looking.mod(curve=3,depth=391.,band=.82,gold=.471,shade=.471,tint=.683,left=21.),
       looking.mod(curve=4,depth=304.,band=.899,gold=.557,shade=.776,tint=.703,left=9.,ahead=-.038),
       looking.mod(curve=5,depth=351.,band=.914,gold=.678,shade=.512,tint=.577,left=6.,ahead=.009)]
def pilot(t,P):
 t=84.9+(t-84.9)*P.rate+P.ahead
 d=keys(t,timing[P.curve])
 rail=P.depth*(1.-exp(-d/P.depth))
 offset=d-rail
 return offset,rail,P.left*(d/699.)**1.15,1.-offset/340.,1.-rail/307.
def radius(t,P):
 # No intersection between the inner lip and a surviving graduation.
 r=photo.exposure(t-dawn.SNAP)
 outer=431.+26.*S(r,.083,1.822)
 b=S(t,84.782,85.186)
 return lerp(P.inner,377.2,b)+(outer-377.2)*S(t,85.107,85.264)
def surround(v,t,P):
 if not isinstance(P,Door) or not 83.5<t<85.259:return
 a=S(t,83.594,84.481)*(1.-S(t,85.072,85.244))
 if a<.001:return
 r=radius(t,P)
 # A thin enameled ring. The moving image never ends suspended
 # above the numerals, even at a fraction of a frame.
 if r<405.1:
  with v.at():
   v.disc(.0,.0,405.3)
   v.disc(.0,.0,r,True)
   v.all(C,P.band*a)
 x=watch.lighting(min(t,85.159))['light']
 with v.at():
  v.disc(.0,.0,r)
  v.dot(.0,.0,r,0xff4a6d9d,.21*a,9.)
  arcwash(v,None,r-4.,6.8,x,415.,.0,0xff284e89,.29*a*P.shade)
 v.dot(.0,.0,r,0xff6b87a7,P.shade*a,2.32)
 arcwash(v,None,r+1.37,2.05,x+179.,479.,.0,0xffffc064,a*P.gold)
 arcwash(v,None,r+.48,1.63,x+27.,368.,.0,WH,a*.831)
# Release any lower layers before light from the glass is printed over them.
def paint(v,t,u,P):
 r=431.+26.*S(u,.083,1.822)
 if isinstance(P,Door):
  with v.at():
   v.disc(500.,500.,500.*radius(t,P)/r)
   ear.show(v,t,u,P)
 else:ear.show(v,t,u,P)
def begin(preset):
 oldaction=ear.action
 ear.action=lambda t,p:(pilot(t,p)if isinstance(p,Door)else oldaction(t,p))
 cyan.begin(preset)
 original=watch.field
 def field(v,t,L,k,level):
  P=selected[0]
  if not isinstance(P,Door):return original(v,t,L,k,level)
  source.catch(v,t,P)
  surround(v,t,P)
  initial(v,t,L,k,level)
 watch.field=field
 hand=watch.hand
 def ahead(v,t,L,k,level):
  hand(v,t,L,k,level)
  P=selected[0]
  if isinstance(P,Entry)and 83.84<t<=84.925:
   with v.at():
    if not isinstance(P,Door):v.disc(.0,.0,lerp(337.,390.,S(t,84.693,84.925)))
    with v.at(-431.,-431.,431./500.):
     paint(v,t,photo.exposure(t-dawn.SNAP),P)
 watch.hand=ahead
 expose=printlab.printcat
 def cat(v,t,u,tint,alpha):
  P=selected[0]
  if isinstance(P,Entry)and t<85.477:paint(v,t,u,P)
  else:expose(v,t,u,tint,alpha)
 printlab.printcat=cat
initial=watch.field
def install():begin(tests[3])
