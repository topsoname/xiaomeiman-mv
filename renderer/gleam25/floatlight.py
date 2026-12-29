"""Warm or cool light caught on the damp grain of the three planks.
The foreground rider throws a small shadow across them, followed by the cat."""
from paper import *
from jetty import day,night
import wharf
from relay import pool
import wakeglint as edge
import cv2
def wood(s,v,lo,hi):
 t=v.t;d=s.night
 a=night(t) if d else day(t)
 if a<.001:return
 p=lambda x,z:s.uv(x,955.,z)
 c=0xffb9edff if d else 0xfffff1bc
 u=t-(163.01 if d else 55.034)
 with v.at():
  area=polygon([p(lo,-239.),p(hi,-239.),p(hi,136.),p(lo,136.)])
  v.clipshape(area)
  # The side of the bench closest to the light is cooler at night.
  x=lo+126.-24.*cos(.62*u) if d else 242.+37.*cos(u*.82)
  xx,yy=p(x,-57.)
  pool(v,xx,yy,526.,178.,0xffcce3ff if d else 0xffffe8b8,.562*a if d else .566*a)
  pool(v,*p(758.,-98.),175.,167.,0xff162047,.477*a)
  for j in range(3):
   z=(-121.,-13.,94.)[j]
   v.line(*p(lo,z+3.),*p(hi,z+3.),c,3.12,.37*a)
  for i in range(10):
   thickness=1.14+.54*cos(3.17*i+u*.943)
   pivot=x+177.*sin(i*6.035+u*.23)+100.*cos(i*1.788)
   z=-216.+i*33.9
   w=61.+29.*cos(i*3.422)
   v.line(*p(pivot-w,z),*p(pivot+w,z),C,thickness*2.14,(.38+.255*cos(i*2.871+u*2.3))*a)
  # Shadow across the underside of her sleeve. Keep the small hand lit at the outer edge.
  v.oval(*p(513.,-24.),487.,42.,0xff233666,.28*a)
  if d:
   v.oval(*p(827.,11.2),162.,19.,0xff183775,.58*a)
 v.line(*p(lo,136.),*p(hi,136.),c,3.15,.76*a)
 # A single narrow catch follows the upper chamfer.
 v.line(*p(lo,-237.),*p(hi,-237.),C,4.05,.869*a)

def rim(v,data,d):
 a=night(v.t) if d else day(v.t)
 if a<.004:return
 mask=data[:,:,3]
 k=edge.shift(mask,6.5 if d else 3.7,3.4 if d else 5.8)
 bright=cv2.subtract(mask,k)
 # Keep a navy outside line. Avoid illumination of translucent tips.
 fat=cv2.erode(mask,edge.disc(1))
 thin=cv2.min(bright,fat)
 with v.at():
  v.clip(-2.,0.,1031.,810.)
  paint=sk.Paint(AntiAlias=True)
  colors=([0x5089caff,0x567accff,0x238a9fff,0x002f4983] if d else
          [0x79ffce72,0x56ffb158,0x22ffbd79,0x00ffae44])
  paint.setShader(sk.GradientShader.MakeLinear([(0.,-60.),(0.,722.)],colors,[0.,.31,.713,1.]))
  paint.setAlphaf(sat(a)*(.817 if d else .709))
  v.c.drawImage(edge.skin(edge.soft(thin,.594)),.0,.0,sampler('best'),paint)
def install():
 basis=wharf.Seat.bench
 def jetty(s,v,lo=-558,hi=1428):
  basis(s,v,lo,hi);wood(s,v,lo,hi)
 wharf.Seat.bench=jetty
 original=edge.details
 def actor(v,surface,pix,d,mode):
  original(v,surface,pix,d,mode)
  rim(v,pix,d)
 edge.details=actor
