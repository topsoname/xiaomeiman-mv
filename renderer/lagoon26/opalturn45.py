"""The silvering and the body are two separate optical operations.
Draw through a diagonal sheen from the preceding side of the glass.
Retract the lower ends of the tape before the shoes leave the glass.
The pose, rim projection and original points of contact are unchanged."""
from stitch_silver import *
import stitch_silver as stage
import contextlib,numpy as np
Ref=stage.Reflected
def contact(v,p):
 amount=S(p.q,.597,.782)
 return v.at(5.*(1.-amount),7.*(1.-amount),.864+.136*S(p.q,.615,.902),4.1*p.edge)
def roll(v,q,st,end,rake,slope,kind,mode,peak=.0):
 # The line travels along n dot p = const. Its speed follows the glass,
 # not the positions of the horizontally expanding lyric lines.
 d=complex(slope,1.)
 length=abs(d)
 values=[]
 for h in np.linspace(-728.,1917.,42):
  mark=q-rake*(h-227.)/1000.
  gain=S(mark,st,end)
  if kind==0:co=op(WH,gain)
  else:co=op(C,min(1.,peak*4.*gain*(1.-gain)))
  values.append(((h-227.)/length,co))
 layer(v,960.+227.j,d/length,values,mode)
@contextlib.contextmanager
def blank(v,blend=sk.BlendMode.kSrcOver):
 v.c.saveLayer(None,sk.Paint(BlendMode=blend))
 try:yield
 finally:v.c.restore()
def band(v,t,u,age,q):
 # The old frame has a centre radius of 464, the new tape has 371.
 # Its pin and measurements come up after the glass stops reflecting.
 a=S(t,116.579,117.217)
 b=S(t,116.637,116.981)
 x,y=.0,.0
 for mid,side in [(180.,-1),(0.,1)]:
  ang=side*(1.8-.9*ease(age)+2.9*event(u-(.282 if side>0 else .13),.03,2.21))
  mid+=ang*a
  h=lerp(87.31,54.,a)
  first,last,fast,mute=.538,.654,.978,.51
  g=S(q,first,last)
  arrive=g**fast*(1.-S(q,.713,.948))*.873
  btm=h+(54.-h)*arrive
  top=h+(54.-h)*S(q,.533,.640)*(1.-S(q,.708,.948))*.766
  begin=mid-(btm if side<0. else top)
  span=btm+top
  w=lerp(12.,27.,b)
  r=lerp(464.,371.,a)
  outer=S(t,116.618,116.907)
  v.arc(x,y,r,begin,span,C,w*2.,S(t,116.498,116.701))
  for r0 in (r-w,r+w):
   v.arc(x,y,r0,begin,span,N,2.6,outer)
  for sign in [-1.,1.]:
   at=mid+(btm if sign==side else top)*sign
   pos=pt(x,y,r,at)
   v.arc(*pos,w,at-(180. if sign<.0 else .0),180,N,2.6,outer)
   k=S(t,116.719,116.973)
   if sign==side:k*=1.-mute*(1.-S(q,.583,.752))
   v.dot(*pos,10.*k,R)
   v.dot(*pos,4.*k,C)
  for j in range(-20,21):
   a0=mid+j*2.44
   f=t-.0083*(20-abs(j))
   g=S(f,116.762,117.012)
   if g>.001:
    size=[34,12,16,16,12][j%5]
    v.line(*pt(x,y,r+w-1.-g*size,a0),*pt(x,y,r+w-1.,a0),N,3.75 if j%5==0 else 2.15,g)
def silver(v,p,open0,open1,shoulder,soft):
 q=p.q
 baseline=S(q,open0,open1)
 if baseline>=1.:return
 with v.at():
  v.c.concat(p.mat(p.depthNow,True))
  loft,pivot=.149,.587
  lift=loft*S(q,.582,.678)
  v.c.translate(0.,-p.r*lift*pivot)
  v.c.scale(1.,1.+lift*(1.-pivot))
  g=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  values=np.linspace(0.,1.,13)
  stops=[float(x)for x in values]
  colors=[op(WH,baseline+(1.-baseline)*(1.-ease(a)))for a in stops]
  g.setShader(sk.GradientShader.MakeRadial((0.,0.),(shoulder+soft)*p.r,colors,
       [(shoulder+soft*a)/(shoulder+soft)for a in stops]))
  v.c.drawPaint(g)
def front(v,p):
 q=p.q
 if q<.536:return
 a,b,d,s=.56,.674,.138,.489
 detail=.201
 open0,open1,shoulder,soft=.675,.754,.661,.216
 if q>=.878:
  with contact(v,p):
   v.c.translate(-960.,-537.)
   spool.shade(v);spool.girl(v)
  return
 shadow=S(q,.663,.799)
 if shadow>0.:
  with contact(v,p):
   v.c.translate(-960.,-537.)
   with fade(v,shadow):spool.shade(v)
 with blank(v):
  with contact(v,p):
   v.c.translate(-960.,-537.)
   spool.girl(v)
   roll(v,q,a,b,d,s,0,sk.BlendMode.kDstIn)
   roll(v,q,a,b,d,s,2,sk.BlendMode.kSrcATop,detail)
  silver(v,p,open0,open1,shoulder,soft)
  if q<.583:
   g=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
   g.setAlphaf(S(q,.536,.583))
   v.c.drawPaint(g)
def fixture(v,p,t,u):
 outer=lerp(464.,371.,S(t,116.579,117.217))+lerp(12.,27.,S(t,116.637,116.981))
 with v.at(.0,.0,p.r/max(411.,outer+1.45)):
  band(v,t,u,res(t,spool.START,spool.ZERO),p.q)
class Reflection(Ref):
 def reverse(self,v):
  q=self.q
  if q<.533 or q>=.948:return super().reverse(v)
  t=self.t;u=t-spool.START
  original=v.c.getTotalMatrix()
  with v.at():
   v.c.concat(self.mat(self.depthNow,True))
   v.dot(.0,.0,self.r,L)
   with v.at():
    v.disc(.0,.0,self.r)
    v.c.setMatrix(original)
    glare(v,.0j,turn(19.),lerp(-274.,665.,S(q,.533,.913)),173.,.843*(1.-S(q,.664,.872)))
  show=S(q,.519,.569)
  if show>.0:
   with (fade(v,show) if show<1. else v.at()):
    with v.at():
     v.c.concat(self.mat(self.depthNow,True))
     fixture(v,self,t,u)
  front(v,self)
def install():stage.Reflected=Reflection
