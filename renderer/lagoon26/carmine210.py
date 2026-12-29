"""The last sideways beam. Colour on a cloud holds longer than the light on the water."""
import numpy as np
import rosewater210 as r
from rosewater210 import sky,sk,pool,S,lerp,tint
from functools import lru_cache
def palette(*keys):
 stops=np.array([a for a,*_ in keys],float)
 colors=np.stack([[list(bytes.fromhex(v))for v in b]for _,*b in keys]).astype(float)
 # Fixed C1 monotone colour splines. A turning hue has a horizontal tangent.
 du=np.diff(stops)
 sec=np.diff(colors,axis=0)/du[:,None,None]
 tangent=np.zeros_like(colors)
 x,y=sec[:-1],sec[1:]
 first=(du[:-1]+2.*du[1:])[:,None,None]
 second=(du[1:]+2.*du[:-1])[:,None,None]
 w=(x*y>0.)
 tangent[1:-1]=np.divide(x*y*(first+second),first*y+second*x,out=np.zeros_like(x),where=w)
 def tone(t):
  i=min(len(stops)-2,max(int(np.searchsorted(stops,t))-1,0))
  a=min(1.,max(0.,(t-stops[i])/du[i]))
  b=1.-a
  return colors[i]+(colors[i+1]-colors[i])*a*a*(3.-2.*a)+du[i]*a*b*(b*tangent[i]-a*tangent[i+1])
 return tone
# Each entry runs from the zenith to the highest lit edge of the sea.
coral=palette(
 (127.207,'f2a9a3','ffaca1','ffbd93','ffce91','ffad92'),
 (127.415,'a87aae','d883a0','ff967b','ffce88','fbb087'),
 (127.614,'594999','9664a1','ea829b','ffc582','f3a487'),
 (127.757,'323d85','60539b','ba759f','ffba87','cf879a'),
 (127.912,'1b2e66','35447a','695e98','df8e97','8b68a0'),
 (128.033,'11224e','1a325e','364d82','8c6da3','394e80'),
 (128.178,'101d42','12274d','20365f','404e7c','1d2c53'),
 (128.332,'101c3e','111f40','112345','17294a','152546'))
glow=palette(*sky.rows)
def _raw(t,d):
 amp=d.gain*S(t,d.open,d.peak)*S(t,d.late,127.908)
 h=sky.horizon(t)
 h=lerp(920.,h,d.anchor+(1.-d.anchor)*S(t,127.728,128.015))
 strain=d.parallax
 rgba=(1.-strain)*coral(t-d.delay)+strain*glow(t-d.delay)
 if sky.pick in amber:
  hold,falloff,bias=amber[sky.pick]
  for j,(lag,tap) in enumerate(((.0,.0),(.0,.0),(.15,.3),(1.,.85),(.43,.67))):
   if not lag:continue
   # Light lingers just above the sea while the indigo sky scrolls uphill.
   aged=t-d.delay-hold*lag
   rgba[j]=coral(aged)[j]*(1.-falloff)+glow(aged)[j]*falloff
   rgba[j,1:]+=np.array([1.,.29])*bias*tap*S(t,127.505,127.75)*S(t,128.16,127.982)
 return h,amp,np.clip(rgba,.0,255.)
# The camera moves during sunset. Smooth the low-frequency illumination
# separately from ink and the thin gilded edges on the cloud bases.
def beam(v,t,d):
 h,k,rgba=_raw(t,d)
 if k<.0009:return
 w=d.width
 z,_=sky.a.disc(t)
 upper,mid,low,mist,reflection=rgba
 rows=np.stack([upper,mid,(1.-.107)*low+.107*mid,low*.689+.311*mist,
     mist,.515*mist+.485*reflection,reflection])
 linear=[0.,.383*h/(h+490.),(1.-1.701*w)*h/(h+490.),(1.-.756*w)*h/(h+490.),
      (h+63.)/(h+490.),(h+235.)/(h+490.),1.]
 colors=[]
 for i,(red,green,blue) in enumerate(np.rint(rows).astype(int).tolist()):
  colors.append(tint((red<<16)+(green<<8)+blue,k*(d.ceiling if i==0 else 1.)))
 paint=sk.Paint(Dither=True)
 paint.setShader(sk.GradientShader.MakeLinear([(0.,-63.),(0.,h+427.)],colors,linear))
 v.c.drawPaint(paint)
 if d.gold:
  pool(v,z.real-35.,h-9.,852.,113.+198.*w,0xffffd294,d.gold*k*(.397 if sky.pick in amber else .362))
  pool(v,z.real+17.,h+55.,292.,321.,0xfff7a47a,d.gold*k*.241)
T=r.A.trim(gain=.884,ceiling=.888,vapour=.487,air=1,floor=.512,parallax=.0,
           width=.155,delay=.0,anchor=.944,gold=.414,peak=127.714)
test={
 'M':T,
 'N':T.trim(gain=.911,width=.189,delay=-.035,gold=.693,air=2),
 'Q':T.trim(gain=.84,width=.131,delay=-.053,gold=.53,vapour=.533,air=3,floor=.708),
 'R':T.trim(gain=.863,width=.177,delay=-.067,gold=.527,vapour=.505,air=3,floor=.55,parallax=.366),
 'S':T.trim(gain=.833,width=.169,delay=-.013,gold=.592,vapour=.467,air=1,floor=.571,parallax=.384),
 'T':T.trim(gain=.946,width=.203,delay=-.027,gold=.744,vapour=.464,air=2,floor=.688,parallax=.221)}
amber={'U':(.025,.606,3.),'V':(.039,.635,1.),'W':(.03,.66,-2.),'X':(.031,.503,4.)}
test.update({
 'U':T.trim(gain=.891,width=.151,delay=-.023,gold=.678,vapour=.44,air=1,floor=.68,parallax=.263),
 'V':T.trim(gain=.901,width=.166,delay=-.027,gold=.731,vapour=.495,air=1,floor=.73,parallax=.276),
 'W':T.trim(gain=.819,width=.169,delay=-.011,gold=.612,vapour=.439,air=3,floor=.684,parallax=.349),
 'X':T.trim(gain=.839,width=.145,delay=-.015,gold=.883,vapour=.433,air=3,floor=.711,parallax=.379)})
sky.studies.update(test)
def install():
 r.install()
 original=sky.airspace
 if getattr(original,'_carmine210',False):return
 def skyband(v,t,d):
  if sky.pick in test:return beam(v,t,d)
  return original(v,t,d)
 skyband._carmine210=True
 sky.airspace=skyband
