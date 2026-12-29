"""Colour script for the brief blue hour between two views of the same two faces.
Use the moving horizon of the harbour, even while its opacity is still at zero.
"""
from dataclasses import dataclass,replace
from functools import wraps,lru_cache
import harbor6_album as a
import pinwhorl as day
from paper import S,res,sk,C,mix,lerp,ease,rseed,sin,cos,pi
from relay import tint,pool
# Ceiling, upper sky, low light, tangent, reflection foot. One row is one
# instant in the descent. All instants are evaluated before shutter sampling.
rows=[
 (127.24,'eba6a7','feaca4','ffba9b','ffc793','ffc294'),
 (127.49,'9e79ad','de879d','ffa287','ffcc91','ffad85'),
 (127.683,'554c9d','9764a9','ed8998','ffd490','ffa486'),
 (127.856,'283775','4c519d','aa77ab','ffc093','bd8196'),
 (127.983,'18295c','293c77','595996','e78b95','76659c'),
 (128.12,'101f47','1a2e5a','314882','6d6ca1','25477e'),
 (128.27,'101c3e','112143','18294c','253659','182446')]
def dye(t):
 stops=[r[0]for r in rows]
 i=next((i for i in range(1,len(rows)) if t<stops[i]),len(rows)-1)
 pair=rows[i-1:i+1]
 d=res(t,*stops[i-1:i+1])
 # Linear slope through a key where neighbouring colours are close.
 def one(x):return int('ff'+x,16)
 return [mix(one(a),one(b),.31*S(d)+.69*d) for a,b in zip(pair[0][1:],pair[1][1:])]
@dataclass(frozen=True)
class Hours:
 gain:float=.742
 ceiling:float=.81
 width:float=.172
 anchor:float=.891
 open:float=127.199
 late:float=128.31
 peak:float=127.736
 delay:float=.0
 gold:float=.0
 parallax:float=.0
 vapour:float=.0
 air:float=.0
 floor:float=.0
 def trim(self,**kw):return replace(self,**kw)
c=Hours()
studies={'O':None,'P':c.trim(gain=0.),'A':c,
 'B':c.trim(gain=.565,width=.25,ceiling=.69,delay=.032,anchor=.83),
 'C':c.trim(gain=.97,width=.113,ceiling=1.,anchor=.987,delay=.019),
 'D':c.trim(gain=.849,width=.103,ceiling=.68,anchor=.927,delay=-.025,gold=.81),
 'E':c.trim(gain=.863,width=.231,ceiling=.93,anchor=.927,delay=.034,gold=.59),
 'F':c.trim(gain=.82,width=.189,ceiling=.87,anchor=.903,gold=.71,delay=.0,parallax=.067)}
pick='A'
def horizon(t):
 u=t-a.s.START
 return 611.-6.5*ease(u/3.213)+238.*(1.-S(t,127.718,128.168))
def airspace(v,t,d):
 k=d.gain*S(t,d.open,d.peak)*S(t,d.late,127.928)
 if k<.001:return
 h=horizon(t)
 # Before the horizon clears the picture frame the warm band is a little lower.
 h=lerp(920.,h,d.anchor+(1.-d.anchor)*S(t,127.744,128.008))
 z,r=a.disc(t)
 shade=dye(t-d.delay)
 q=d.parallax
 w=d.width
 upper,mid,low,mist,reflection=shade
 fog=mix(low,mist,.21)
 # Add colour only. Preserve the legibility of the first line during its fade.
 ink=[tint(upper,d.ceiling*k),tint(mid,k),tint(low,k),tint(fog,k),tint(mist,k),
      tint(mix(mist,reflection,.551),k),tint(reflection,k)]
 p=sk.Paint(Dither=True)
 p.setShader(sk.GradientShader.MakeLinear(
   [(0.,-63.+q*960.),(q*(h+490.),h+427.+q*960.)],ink,
   [0.,.405*h/(h+490.),(1.-1.76*w)*h/(h+490.),(1.-w*.81)*h/(h+490.),
    (h+63.)/(h+490.),(h+214.)/(h+490.),1.]))
 v.c.drawPaint(p)
 if d.gold:
  pool(v,z.real-43.,h-13.,647.,119.+153.*w,0xffffdaa7,d.gold*k*.37)
  pool(v,z.real+51.,h+90.,218.,331.,0xffffaa78,d.gold*k*.26)
def install():
 sky=a.sky
 if getattr(sky,'_lilac210',False):return
 @wraps(sky)
 def painted(v,t):
  sky(v,t)
  d=studies[pick]
  if d and 7614.16<t*60.<7703.77:airspace(v,t,d)
 # Twelve drift marks remain. The ivory fleck had been inside the moon for
 # all of its life, but left through its lower left edge as it shrank.
 old=day.drift
 @wraps(old)
 def drift(v,t,*args,**kwargs):
  if not studies[pick] or not (7615.<v.t*60.<7668.):return old(v,t,*args,**kwargs)
  # Fade the exiting petal while it is still contained entirely inside the disc.
  class Abroad:
   def __init__(self):self.index=0
   def at(self,*values):
    self.index+=1
    return v.at(*values)
   def oval(self,x,y,w,h,color,*extra,**options):
    if self.index==4:
     alpha=S(60.*v.t,7641.,7622.)
     return v.oval(x,y,w,h,color,alpha)
    return v.oval(x,y,w,h,color,*extra,**options)
  old(Abroad(),t,*args,**kwargs)
 painted._lilac210=True
 day.drift=drift
 a.sky=painted
