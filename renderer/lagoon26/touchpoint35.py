"""The harbour approaches. Match the red flag and the mast light."""
import crossing35 as voyage
from seamoon35 import Merge,install as load
bow=Merge(9787.68,35.72,pull=17.22,flag=1.,water=.752,spot=.867,shine=.909,
          crown=.943,raylength=.424,fade=5.293,order=-1.,travel=.883)
def install():
 voyage.choice=bow
 load()
