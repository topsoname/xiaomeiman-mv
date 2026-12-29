"""Bare hair under the drifting pin. Continue the occluded lock up to its tip.
The backing comb never touches the cheek or the outer silhouette."""
from paper import *
import pinfall as pin, endface as pf, stagebody as st, embrace
from indicate import xy
before=pin.figure
def bridge(v):
 # The base follows two bundles of hair: a short cowlick at the back
 # and the long strand sweeping up past the ear towards the crown.
 tile=shape((679.1,184.),(668.,166.,686.,139.,707.,142.),
       (712.,127.,735.,123.,750.,128.),
       (758.1,133.5,757.3,145.3,753.,153.2),
       (762.8,154.,768.8,158.4,770.5,165.7),
       (777.8,187.,758.1,188.6,754.,203.3),
       (753.,225.,739.,232.,710.,226.),
       (692.1,230.,679.,220.,683.,206.),
       (688.,191.,689.,192.,679.1,184.),())
 brush=sk.Paint(AntiAlias=True)
 brush.setShader(sk.GradientShader.MakeLinear([(705.,141.),(741.,225.)],[0xff192947,0xff172744,0xff172645,0xff162544],[.0,.33,.71,1.]))
 v.c.drawPath(tile,brush)
 def taper(p,c,r=0.):
  brush=sk.Paint(pm(c))
  if r:brush.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,r))
  v.c.drawPath(p,brush)
 taper(shape((680.,199.),(707.,172.,726.,152.,744.,137.),
   (722.,159.,701.,184.,680.,199.),()),0xff314060,.47)
 taper(shape((759.6,146.3),(750.,158.55,741.3,171.7,735.7,190.),
             (744.2,172.9,754.6,161.7,765.6,146.2),()),0xfffff2e0,.44)
 taper(shape((714.1,245.),(722.5,220.,738.,194.9,754.7,182.9),
       (738.7,198.5,725.3,220.1,714.1,245.),()),0xff233452,.49)
@lru_cache(3)
def bare():
 def ink(v,img):
  v.c.drawImage(pf.source(),.0,.0)
  bridge(v)
 return st.matte(pf.cel(),ink)
def install():
 pin.bare=bare
