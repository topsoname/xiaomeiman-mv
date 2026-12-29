"""The last two words and the last breath are one shot."""
from cut import *
from stir import CLEAR
SHUTTER=208.465
@cue(CLEAR,'cut',.2,'陪伴 · 双臂朝光里打开')
def embraced(v,u,d,p):
 from embrace import draw
 draw(v,v.t)
@cue(SHUTTER,'cut',.44,'风从海面吹来')
def after(v,u,d,p):
 from embrace import draw
 draw(v,v.t)
