"""A continuous line of running stitches. The thread builds a second hoop."""
from haberdashery import *
START=116.917
BEGIN=119.706
END=120.73
def plate(v,u,p):
 x=960
 # The centre stays open at the hair and the ankles.
 cy=537
 v.dot(x,cy,411,L)
 for mid,side in [(180,-1),(0,1)]:
  # Mirrored tapes respond in sequence to the hands.
  measure=u-(.282 if side>0 else .13)
  mid+=side*(1.8-.9*ease(p)+2.9*event(measure,.03,2.21))
  v.arc(x,cy,371,mid-54,108,C,54)
  for r in (344,398):
   v.arc(x,cy,r,mid-54,108,N,2.6)
  for end in [-54,54]:
   pos=pt(x,cy,371,mid+end)
   v.arc(*pos,27,mid+end-(180 if end<0 else 0),180,N,2.6)
   v.dot(*pos,10,R)
   v.dot(*pos,4,C)
  for j in range(-20,21):
   ang=mid+j*2.44
   size=[34,12,16,16,12][j%5]
   v.line(*pt(x,cy,397-size,ang),*pt(x,cy,397,ang),N,3.75 if j%5==0 else 2.15)
 shade(v)
def shade(v):
 # Left sole and slightly receding right sole have separate contacts.
 v.oval(968,1015,320,29,N,.063)
 v.oval(903,1021,76,12,N,.185)
 with v.at(1044,1005,1,11):
  v.oval(0,0,126,14,N,.123)
 v.oval(1009,997,33,8,N,.125)
 v.oval(1072,1013,54,8,N,.167)

def words(v):
 v.sing('dress',321,322,157,N,'m900',1.11,0,2,r=-8,how='pop')
 v.sing('dress',320,580,145,N,'m900',1.10,2,4,r=2,how='bloom')
 v.sing('dress',1610,351,98,N,'m700',1.15,4,8,r=-4,how='track')
 v.sing('dress',1598,618,196,R,'m900',1.02,8,how='pop',r=4)

def girl(v):
 x=960
 v.art('fitting',x,1026,951,.5,1)

POINTS=((-36,864),(169,737,394,937,632,817),(742,784,793,722,961,746),
           (1197,776,1280,858,1444,843),(1590,827,1655,768,1781,816))
def original(v,u,d,p):
 v.all(C)
 first(v,u)
 plate(v,u,p)
 words(v)
 girl(v)
def first(v,u):
 # A flower pulls the last running stitch below the final word.
 pts=shape(*POINTS)
 stitch=sk.PathMeasure(pts,False)
 # The line is sewn in two phrases, as she lifts both hems.
 q=.465*ease(res(u,.086,.94))+.535*ease(res(u,1.134,2.688))
 v.trace(pts,q,R,5.6)
 for i in range(77):
  if (i+.85)/77>q:break
  h,g=stitch.getPosTan(stitch.getLength()*(i+.5)/77)
  v.bar(h.x()-g.y()*19,h.y()+g.x()*19,10.8,degrees(atan2(g.y(),g.x())),N,2.72)
 h,g=stitch.getPosTan(stitch.getLength()*q)
 v.flower(h.x(),h.y(),23+16*fly(u,2.488,.34),R,C,238*q)


def centre(t):
 origin=1781.+816.j
 r=abs(origin-HOOP);angle=degrees(phase(origin-HOOP))
 a=S(t,119.853,120.711)
 p=S(t,119.732,120.497)
 return HOOP+(lerp(r,449.,S(t,120.028,120.415))+21.*sin(pi*p)**2)*turn(lerp(angle,-53.,a))
def path(t):
 a=S(t,119.77,120.502)
 z=centre(t)
 h=mitten.PUSH(t-ZERO)
 final=((-36.,834.),(128.,766.,275.,815.,398.,842.),(511.,866.,599.,823.,713.,795.),
      (838.,764.,904.,772.,1045.,805.+14.*h),
      (1334.,930.,1938.,929.,*xy(z)))
 points=[tuple(lerp(k,l,a)for k,l in zip(p,q)) for p,q in zip(POINTS,final)]
 # The last tangent follows the little pin around the rim.
 points[-1]=(*points[-1][:4],*xy(z))
 return shape(*points)
def strand(v,t):
 g=path(t)
 a=S(t,119.826,120.684)
 v.path(g,R,5.6-1.1*a)
 # The right portion of the thread disappears under the hoop.
 n=sk.PathMeasure(g,False)
 w=sk.PathMeasure(shape(*POINTS),False).getLength()/77.
 for i in range(77):
  h,b=n.getPosTan(min(n.getLength(),(i+.5)*w))
  v.bar(h.x()-b.y()*19,h.y()+b.x()*19,10.8,degrees(atan2(b.y(),b.x())),N,2.72)
def flower(v,t):
 u=t-START
 a=S(t,119.816,120.663)
 r=lerp(23.+16.*fly(u,2.488,.34),51.,a)
 v.flower(*xy(centre(t)),r,R,C,238.-149.*a)
def current(v):
 t=v.t
 v.all(C)
 strand(v,t)
 hoop(v,t-ZERO)
 display(v,t-ZERO)
 flower(v,t)
 labels(v,t-ZERO)
def pass_by(v):
 t=v.t;u=t-ZERO
 v.all(C)
 strand(v,t)
 a=1.-S(t,119.889,120.193)
 b=1.-S(t,119.954,120.266)
 h=1.-S(t,120.011,120.248)
 v.dot(960.,537.,411.,C,1.-S(t,120.072,120.324))
 if a>.001:
  with fade(v,a):plate(v,t-START,res(t,START,ZERO))
 if h>.001:
  with fade(v,h):words(v)
 if b>.001:
  with fade(v,b):girl(v)
 k=S(t,120.071,120.396)
 if k>.001:
  with fade(v,k):hoop(v,u)
 j=S(t,120.21,120.546)
 if j>.001:
  with fade(v,j):display(v,u)
 flower(v,t)
 labels(v,u)
