from cut import *
from firstroll import opening as first_light

@cue(0,desc='花芯 • 对焦')
def focus(v,u,d,p):
 first_light(v)
@cue(2.049,desc='快门下的小猫')
def device(v,u,d,p):
 first_light(v)
@cue(4.388,'daylens',1.05,'沿海慢行')
def port(v,u,d,p):
 from windward import morning
 morning(v)
@cue(7.502,desc='小美满')
def title(v,u,d,p):
 from windward import morning,END_PORT
 from portrait_title import title as opening
 if v.t<END_PORT:morning(v)
 else:opening(v)
def titlemark(v,x,y,s,u,col=N,accent=R):
 with v.at(x,y,s,-6):
  for i,(ch,dx,dy,size,a) in enumerate([('小',-301,-16,255,-11),('美',-10,3,320,5),('满',305,8,289,-2)]):
   k=fly(u,.21+i*.39,.56,1.35)
   v.char(ch,dx,dy+95*(1-k)+4*sin(2*u+i),size*k,col,'m900',1,a+10*(1-k))
  f=arrive(u,1.09,.85)
  trail(v,[(-373,121),(-88,212,115,166,355,181)],accent,8,f)
  v.flower(-158,-143,50*fly(u,.94,.55),accent,C,12*u)
  v.star(427,-180,44*fly(u,1.42,.47),accent,1,11*sin(2*u),1.4)
  v.star(381,-213,17*fly(u,1.70,.47),accent)
  v.dot(-406,95,12*f,accent)
@cue(13.736,'film',1.803,'拍下今天')
def snap(v,u,d,p):
 from sunfinder import opening
 opening(v)
@cue(16.084,'shutter',1.011,'从镜头走进日出')
def windowsill(v,u,d,p):
 from sunwatch import film
 film(v)
@cue(17.302,desc='没什么大愿望')
def wish(v,u,d,p):
 from sunwatch import film
 film(v)
@cue(20.536,desc='没有什么事要赶')
def hurry(v,u,d,p):
 from sunwatch import film
 film(v)
