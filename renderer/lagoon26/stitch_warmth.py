"""The circular patch becomes the warm light behind both of them.
The pin is never covered by either of the two drawings."""
from paper import *
from indicate import xy,turn
from sunlace import fade
import haberdashery as h
import pinwhorl as p,spool
from stitch_stage import mount
BEGIN=123.296
END=124.312
def halo(v,z,b,w):
 if b<=.0:return
 m=max(.0,b-w)
 q=m/b
 paint=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 paint.setShader(sk.GradientShader.MakeRadial(xy(z),b,
    [0xffffffff,0xf5ffffff,0xd9ffffff,0x83ffffff,0x2bffffff,0x07ffffff,0x00ffffff],
    [q+(1.-q)*a for a in [.0,.16,.31,.513,.72,.89,1.]]))
 v.c.drawPaint(paint)

def stage(v,t):
 u=t-h.ZERO
 k=S(t,123.451,124.066)
 q=S(t,123.536,123.925)
 c=lerp(h.HOOP,1261.+559.j,k)
 r=lerp(h.RADIUS,479.+65.*res(t,p.ZERO,p.DAWN),k)
 age=1.-S(t,123.525,123.739)
 thread=age
 v.all(mix(C,p.sky(t),S(t,123.373,123.995)))
 with v.at(*xy(c),r/h.RADIUS):
  v.c.translate(*xy(-h.HOOP))
  if thread>.0:
   with fade(v,thread):spool.strand(v,t)
  v.dot(*xy(h.HOOP),h.RADIUS,C)
  if q<1.:
   with fade(v,1.-q):
    h.hoop(v,u)
    if t>123.563:
     z,k1,r1=p.rise(t)
     point=h.HOOP+(z-c)*(h.RADIUS/r)
     a=986.*S(t,123.563,123.941)
     if a>.0:
      paint=sk.Paint(BlendMode=sk.BlendMode.kDstOut)
      paint.setShader(sk.GradientShader.MakeRadial(xy(point),a,
        [0xffffffff,0xffffffff,0x97ffffff,0x00ffffff],[.0,.59,.842,1.]))
      v.c.drawPaint(paint)
  if age>.0:
   with fade(v,age):h.display(v,u)
 with fade(v,S(t,123.558,123.93)):p.lights(v,t)
 writing=1.-S(t,123.418,123.708)
 if writing>.0:
  with fade(v,writing):h.labels(v,u)
def moment(v,t):
 if t<123.683:return
 z,k,rot=p.rise(t)
 _,base,r=p.scene(t)
 f=S(t,123.683,124.209)
 with fade(v,S(t,123.683,123.891)):
  with v.at(*xy(z),k/base,rot-r):
   v.c.translate(*xy(-p.target(t)))
   p.tenderness(v,t)
  if f<1.:halo(v,z,496.+1516.*f,501.)
def change(v):
 t=v.t
 stage(v,t)
 moment(v,t)
 if t<124.119:
  with fade(v,1.-S(t,123.948,124.119)):p.pin(v,t)
 p.labels(v,t)
def install():mount('warmth',BEGIN,END,change)
