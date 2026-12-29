"""The seventh print belongs to the photographer."""
from cut import *
from night import *
from a_morning import titlemark
from props import *
from music import hit
from curiosity import act,paw,click_motion,reach

@cue(181.666,'cut',.1,'回到岸上 · 看见一颗红色按钮')
def landing(v,u,d,p):
 from shorefocus import towards
 from catchlight import draw,FLAT
 if v.t-184.353>FLAT:return draw(v,v.t-184.353)
 towards(v,u)
@cue(184.353,'cut',.16,'爪尖 · 咔嚓')
def trigger(v,u,d,p):
 from catchlight import draw
 from cabinet import SHRINK
 if v.t>=SHRINK:
  from aureole import night
  return night(v,v.t)
 draw(v,u)

@cue(185.840,'cut',.15,'光环 · 镜头朝向镜头后的人')
def aperture(v,u,d,p):
 from heliograph import START,through
 from aureole import night
 if v.t>=START:return through(v,v.t)
 night(v,v.t)
def borderframe(v,n,c=N,k=1):
 corners(v,960,539,1836,888,c,34,5,k)
 v.dot(115,119,10,R,k)
 v.latin(f'{n:02d}',162,119,29,c,'monob',.14,k)
 v.latin('35 mm',1725,130,23,c,'mono',.11,k)
 for j in range(17):
  v.bar(1317+j*19,955,15 if j%4 else 31,90,c,2.1,k)
 v.dot(1469,922,7,R,k)
@cue(188.063,'cut',.24,'相机里的她 · 笑')
def joy(v,u,d,p):
 from heliograph import through
 through(v,v.t)
@cue(189.587,'cut',.14,'相机里的她 · 眼眶慢慢湿了')
def wet(v,u,d,p):
 from onecrossing import draw,START
 if v.t>=START:return draw(v,v.t)
 from afterglint import pose
 pose(v,v.t,1)

@cue(191.076,'cut',.49,'一艘渡轮从今天开进明天')
def days(v,u,d,p):
 import dualprint as pair
 if v.t>=pair.IN:return pair.draw(v,v.t)
 from onecrossing import draw
 draw(v,v.t)
@cue(194.416,'cut',.5,'两道视线落在了一起')
def companion(v,u,d,p):
 if v.t>=197.219:
  from yearbook import develop
  return develop(v,v.t)
 from brighten import START
 if v.t<START:
  from dualprint import draw
 else:
  from brighten import draw
 draw(v,v.t)
@cue(197.412,'cut',.2,'笑 · 影集在身边闪回')
def laughter(v,u,d,p):
 from yearbook import develop
 develop(v,v.t)
@cue(199.083,'cut',.1,'哭 · 一滴悬着的泪')
def falltear(v,u,d,p):
 if v.t<201.542:
  from yearbook import develop
  return develop(v,v.t)
 from lowtide import draw
 draw(v,v.t)
@cue(201.681,'cut',.2,'泪落回水面')
def ripple(v,u,d,p):
 if v.t<202.087:
  from lowtide import draw
 else:
  from embrace import draw
 draw(v,v.t)

@cue(202.213,'cut',.2,'把手放在胸口，听自己的心跳')
def breath(v,u,d,p):
 from embrace import draw
 draw(v,v.t)
def ending(v,u):
 from handfold import PALM
 t=v.t
 fade=1.-S(t,205.063,205.561)
 if fade<=0:return
 for j in (-1,1):
  # The two identical words breathe inwards together. The second pair
  # of stems repeats under the two last characters in the next shot.
  i=0 if j<0 else 4
  tap=PALM(t-.033)
  x=960.+j*(721.-3.2*tap)
  y=336.-4.*tap
  k=arrive(t,202.978 if j<0 else 204.146,.699)
  w=1.-S(t,205.038,205.467)
  v.sing('self',x,y,143,N,'m800',1.112-.047*tap,i,i+2,
         how='rise',lead=.172,amplitude=.47,a=fade)
  v.sing('self',x+3.,539.-1.6*tap,98,N,'m650',1.124-.008*tap,
         i+2,4 if j<0 else 9,how='rise',lead=.17,amplitude=.491,a=fade)
  lyricbud(v,x,707.,k,w,j)
def lyricbud(v,x,y,k=1.,a=1.,j=1):
 if k*a<=.0001:return
 for sign in (-1.,1.):
  v.line(x+sign*37.,y,x+sign*(37.+82.*k*a),y,R,2.73,k*a)
 v.flower(x,y,26.*k*(.45+.55*a),R,C,-j*(9.+53.*k-11.*(1.-a)),k*a)
