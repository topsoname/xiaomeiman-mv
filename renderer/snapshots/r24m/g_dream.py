"""The chorus returns in a different world."""
from cut import *
from night import *

@cue(141.266,'cut',.1,'星座里的小狗也在叫')
def small_dog(v,u,d,p):
 from prismdog import stage
 stage(v)

@cue(143.752,'cut',.17,'树叶接住星光')
def midnightleaf(v,u,d,p):
 from goldfocus import enter
 enter(v)
@cue(145.329,'cut',.12,'抱着猫，向一颗星游去')
def currents(v,u,d,p):
 if v.t<145.856:
  from goldfocus import enter
  enter(v)
 else:
  from secondhand import hold
  hold(v)
@cue(148.156,'cut',.34,'流星在这一秒停住')
def stilled(v,u,d,p):
 # Both sides use the same glass, star, actor, and camera in song time.
 from secondhand import hold
 hold(v)
@cue(151.625,'cut',.2,'在月牙上睡着')
def cradle(v,u,d,p):
 from eyedream import wake
 wake(v)
@cue(153.896,'cut',.21,'月牙收进眼睑，船驶向日出')
def awaken(v,u,d,p):
 from daytide import cross
 cross(v)
