from cut import *
from curiosity import act
from props import *

@cue(23.655,desc='路口，红灯')
def crossing(v,u,d,p):
 from sunwatch import film
 film(v)
@cue(26.602,desc='红灯变成一轮会眨眼的太阳')
def blink(v,u,d,p):
 import lantern
 if v.t<lantern.END_GLASS:lantern.view(v,v.t)
 else:
  from weather import story
  story(v,v.t)
@cue(29.343,desc='乌云追上了太阳')
def darkcloud(v,u,d,p):
 from weather import story
 story(v,v.t)
@cue(32.938,desc='一朵顶在猫头上的云')
def rains(v,u,d,p):
 from weather import story
 story(v,v.t)
@cue(35.92,desc='抓住同一朵云')
def pinch(v,u,d,p):
 from weather import story,words
 if u<.246:
  story(v,v.t)
  return
 from spunsugar import sugar as spoon
 spoon(v,v.t)
@cue(37.745,'cut',.4,'棉花糖')
def sugar(v,u,d,p):
 if v.t<38.882:
  from spunsugar import sugar as spoon
  spoon(v,v.t)
 else:
  from skyport import sky
  sky(v,v.t)
@cue(39.162,desc='棉花糖变鲸鱼，解开心结')
def unknot(v,u,d,p):
 from skyport import sky
 sky(v,v.t)
@cue(41.773,desc='海风里的鲸鱼风筝')
def hints(v,u,d,p):
 from rail import express
 express(v,v.t-43.081,3.543)
@cue(43.081,'cut',.2,'把歌词沿着轨道拐个弯')
def track(v,u,d,p):
 from rail import express
 express(v,u,d)
@cue(46.624,'terminal',.852,'从电车里看海')
def tram(v,u,d,p):
 from coastline import scenery
 scenery(v,u,d,p)
from finderpose import framegirl,opening,rubbing,exposure,second
@cue(49.914,'reflection',.919,'疲惫的眼睛中有海')
def eye(v,u,d,p):
 v.all(C)
 from rested import shore
 shore(v,u,1.16+.15*p)
 rubbing(v,u)
@cue(52.314,'wink',1.826,'双手作取景框')
def fingers(v,u,d,p):
 v.all(L)
 v.dot(958,521,513+27*p,C)
 framegirl(v,p)
 opening(v)
 second(v)
 exposure(v,p)
@cue(55.034,'handlight',1.458,'一张海边合影')
def clear(v,u,d,p):
 from summer import at_the_pier
 at_the_pier(v,u,p)
