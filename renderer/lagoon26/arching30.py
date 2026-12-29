"""Metric model of a strip fed from the right. Each shoulder can turn
about an axis parallel to the width of the stock. Distance along the base
is the independent coordinate. The centre is held flat by the pressure plate.
Units: 762 per print pitch, +Z towards the witness lens.
"""
from dataclasses import dataclass,replace
import math
import numpy as np
def smooth(t):
 u=min(1.,max(0.,t));return u*u*(3.-2.*u)
def ramp(t,a,b):return smooth((t-a)/(b-a))
@dataclass(frozen=True)
class Stock:
 # Rate in radians per thousand paper units. Operator's left and right.
 send:float=-.38
 feed:float=-.38
 focal:float=2540.
 rail:float=389.
 cap:float=.543
 delay:float=.09
 give:float=.062
 window:float=0.
 gloss:float=0.
 lip:float=0.
 silver:float=0.
 light:float=0.
 clutch:int=0
tests={
 0:Stock(0.,0.),
 1:Stock(),
 2:Stock(-.55,-.55,2290.,392.,.557,.058,.09,.0,.44,.61,.43,.28),
 3:Stock(-.255,-.318,3310.,396.,.47,.115,.064,.0,.41,.27,.5,.41),
 4:Stock(-.272,.163,2830.,386.,.44,.064,.132,-78.,.36,.55,.44,.52),
 5:Stock(.183,-.303,2830.,391.,.454,.044,.109,42.,.38,.63,.33,.42),
 6:Stock(-.473,-.294,3160.,398.,.488,.055,.195,36.,.64,.33,.59,.42),
 7:Stock(.261,.261,2480.,390.,.447,.061,.176,58.,.31,.46,.49,.24),
 8:Stock(-.006,-.006,3100.,385.,.49,.063,.06,.0,.361,.62,.53,.621),
}
tests.update({
 9:Stock(-.375,-.356,2720.,396.,.497,.042,.065,19.,.88,.71,.86,.69,1),
 10:Stock(-.428,-.345,2820.,388.,.492,.071,.107,9.,.77,.6,.77,.53,1),
 11:Stock(-.318,-.292,2920.,403.,.458,.061,.088,34.,.68,.59,.83,.699,1),
 12:Stock(-.362,-.289,2480.,391.,.44,.059,.121,-87.,.68,.74,.53,.78,1),
 13:Stock(-.267,-.314,2430.,430.,.424,.051,.093,-68.,.67,.58,.81,.544,2),
 14:Stock(-.407,-.374,3040.,414.,.413,.054,.121,24.,.72,.52,.5,.42,2),
 15:Stock(-.445,-.416,3240.,386.,.465,.049,.057,44.,.75,.55,.72,.57,2),
 16:Stock(-.279,-.268,2100.,401.,.394,.036,.06,-31.,.72,.49,.62,.715,2),
})
tests.update({
 17:Stock(-.313,-.306,2860.,396.,1.,.058,.065,-21.,.65,.69,.886,.685,1),
 18:Stock(-.339,-.295,2730.,396.,1.,.045,.073,37.,.54,.53,.899,.876,1),
 19:Stock(-.317,-.291,2490.,391.,1.,.036,.088,23.,.673,.48,.631,.784,2),
 20:Stock(-.363,-.312,3020.,399.,1.,.044,.063,12.,.821,.87,.886,.94,1),
 21:Stock(-.289,-.301,2760.,418.,1.,.063,.053,72.,.41,.587,.689,.697,1),
 22:Stock(-.373,-.332,3095.,392.,1.,.061,.054,18.,.97,.68,1.,1.2,2),
 23:Stock(-.278,-.279,2530.,387.,1.,.081,.043,-123.,.91,.86,.882,.845,2),
 24:Stock(-.39,-.377,3030.,386.,1.,.047,.042,-2.,.59,.54,.73,.59,1),
})
tests.update({
 25:Stock(-.325,-.297,2820.,396.,1.,.052,.063,27.,.716,.50,.789,.669,3),
 26:Stock(-.298,-.302,2480.,412.,1.,.042,.057,62.,.811,.55,.714,.824,3),
 27:Stock(-.364,-.319,3070.,409.,1.,.053,.067,-16.,.657,.63,.756,.67,3),
 28:Stock(-.305,-.277,2910.,403.,1.,.062,.066,-97.,.698,.53,.867,.538,3),
})
def press(t):
 return ramp(t,88.114,88.673)*(1.-ramp(t,90.478,91.213))
def knobs(t,card,displacement,speed):
 # Keep the short move of the centre registration unchanged. The slack in
 # each loop is on opposite sides of that window. One supplies the next
 # frame while the other takes up motion from the preceding pull.
 l,r=card.send,card.feed
 p=press(t)
 k=card.give
 a=displacement(t-card.delay)-displacement(t-card.delay-.242)
 b=displacement(t)-displacement(t-.242)
 if card.clutch:
  # Develop the bend as the film advances. The support stays still
  # over an exposed frame and falls away in stages before the prints lift.
  v=displacement(t)
  a=smooth(a*1.45);b=smooth(b*1.47)
  p=ramp(v,.092,.977)
  if card.clutch==3:
   p=ramp(v,.161,.977)*(1.-ramp(v,2.95,4.456))
  elif card.clutch==1:
   p*=1.-ramp(v,3.055,4.566)
  else:
   p*=1.-.678*ramp(v,3.017,3.98)-.322*ramp(v,4.02,4.574)
 else:
  a=min(1.,a*1.84);b=min(1.,b*1.84)
 return .001*l*p*(1.-k*a),.001*r*p*(1.+k*b)
def stock(x,k0,k1,card):
 # Isometric sheet: use a short tangent extension beyond the last roller.
 # Both edges have the same material speed even when they recede at
 # different rates in the image plane.
 x=np.asarray(x,dtype=float)
 u=abs(x)
 side=np.where(x<.0,-1.,1.)
 k=np.where(x<.0,k0,k1)
 h=np.maximum(.0,u-card.rail)
 first=np.minimum(h,card.cap/np.maximum(abs(k),1.e-10))
 last=h-first
 beta=first*k
 cs=np.cos(beta);sn=np.sin(beta)
 scale=np.sinc(beta/np.pi)
 half=beta/2.
 tscale=half*np.sinc(half/np.pi)**2
 X=side*(u-h+first*scale+last*cs)
 Z=first*tscale+last*sn
 return X,Z,sn*side,cs
def project(X,Z,c):
 g=c.focal/(c.focal-Z)
 return X*g,(1.-g)*c.window,g
def flat(x,frame,card):return project(*stock(x,*frame,card)[:2],card)
def point(x,y,frame,card):
 X,Y,G=flat(x,frame,card)
 return X,Y+y*G
def bounds(frame,card,limit):
 x=np.arange(-2420.,2421.)
 X,Z,n,m=stock(x,*frame,card)
 px,py,s=project(X,Z,card)
 active=abs(px)<limit
 dx=np.gradient(px)
 return dict(span=px[[-1,0]],size=s[active].min(),large=s[active].max(),speed=dx[active].min(),peak=dx[active].max(),both=dx.min())
