"""Reach the bottom-right of the three-line composition as the hand
starts to let go. Settle on the vocal, free the cut for the eclipse."""
from paper import *
import voyage,feathertip30
from dataclasses import dataclass
base=voyage.affirm
@dataclass(frozen=True)
class Line:
 em:float
 ink:str
 lead:tuple
 step:float
 rise:float
 right:float=700.
 y:float=752.
profiles={
 1:Line(116.,'m650',(.153,.248),137.924,.611,698.964),
 2:Line(121.,'m650',(.161,.278),139.,.541,692.),
 3:Line(123.,'m680',(.166,.284),144.,.491,689.),
 4:Line(119.,'m720',(.171,.239),141.5,.534,691.),
 5:Line(124.,'m650',(.159,.347),148.,.547,694.),
 6:Line(121.,'m694',(.174,.318),144.,.576,695.),
 7:Line(128.,'m683',(.151,.302),147.,.512,693.,755.),
 8:Line(122.,'m705',(.165,.262),145.5,.477,696.),
 9:Line(124.,'m678',(.161,.316),143.,.532,692.),
 10:Line(126.,'m650',(.169,.314),143.,.554,690.,754.),
 11:Line(123.,'m688',(.164,.328),142.,.563,692.,753.),
 12:Line(123.,'m650',(.158,.328),143.,.595,694.,755.),
 13:Line(126.,'m675',(.164,.308),149.,.573,692.,756.),
 14:Line(122.,'m655',(.161,.334),144.,.604,693.,752.),
 15:Line(121.,'m650',(.163,.312),138.,.557,691.,753.),
 16:Line(122.,'m673',(.156,.324),142.,.53,691.,750.),
}
def affirm(v,u,hold):
 if not pick:return base(v,u,hold)
 p=profiles[pick]
 color=(mix(C,P,event(u,.746,.516)),mix(C,P,event(u,1.138,.428)))
 gap=1.054+.053*S(u,.983,1.382)
 v.sing('believe',316.,325.,109.,C,'m650',1.177,stop=2,how='rise',a=hold,amplitude=.683)
 v.sing('believe',444.,533.,237.,color,'m900',gap,start=2,stop=4,
       how='rise',a=hold,amplitude=.416,lead=(.155,.169))
 x=p.right-(p.step+p.em)*.5
 v.sing('believe',x,p.y,p.em,C,p.ink,p.step/p.em,start=4,how='rise',a=hold,amplitude=p.rise,lead=p.lead)
def test(k):
 global pick
 pick=k
 voyage.affirm=affirm
def install():
 feathertip30.install()
 test(12)
