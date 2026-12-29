"""A smile shared by a cloud and the kitten, photographed on six shots.
Keep the existing thunder pose until the two glances have met; the rain
then travels in front of the still face. Roll it away in the last gust.
"""
import weather as sky, thunderhead as head
from paper import *
from math import sin,cos,asin
from functools import wraps
from relay import pool
START=1970.64
SOFT=2148.75
def message(v,t):
 f=t*60.
 d=t-.236*S(t,32.508,32.900)
 # Keep the exact incoming line of sight. The smile leads the
 # kitten's responding blink, just before the tip of the ear catches.
 lean=S(f,START,1988.6)
 react=event(f,1991.,10.7)
 absorb=event(f,1993.18,10.17)
 recover=S(f,1996.,2015.)
 rest=S(f,1998.,2017.)
 hush=(1.-S(f,2127.5,SOFT))*(1.-(1.-.741)*rest)
 sigh=rest*.68*(.54-.46*cos((f-2016.)*.104))
 drag=rest*.68*(sin((f-2016.)*.093))
 tone=mix(C,0xff93bfe5,.388*rest)
 duck=.65*react
 angle=-4.36+(4.36-.648)*lean+.88*absorb-3.1*recover
 x=-27.36+lean*(28.-21.6)+13.*recover
 x+=drag*6.9
 y=22.89-6.4*lean+4.46*react+7.*recover+4.52*sigh
 scl=1.
 cap=1.-S(f,1973.42,1985.91)
 dimple=.697*(event(f,2040.,24.4)+.692*event(f,2068.88,29.5))
 blush=.812*event(f,2083.,27.2)
 x-=13.8*dimple
 y+=4.8*dimple-5.79*blush
 angle+=1.84*dimple
 scl*=1.-.068*blush
 chirp=event(f,1975.,12.82)
 with v.at():
  v.clipshape(sky.silhouette(t))
  with v.at(x,y,scl*(1.+.058*duck),angle,scl*(1.-.201*duck-.14*dimple)):
   with v.at(-21.+34.5*rest,32.-12.37*lean-4.*chirp,1.-.037*sigh,-1.6*sin(3.7*d)):
    # Turn the closed face about a curved surface rather than sliding
    # its features across the silhouette.
    yaw=-.351*S(f,2126.,2157.8)
    def roll(cx,cy):
     x0=cx/301.
     d=asin(x0)+yaw
     power=1.-S(abs(d),1.053,1.528)
     mx=max(.0001,cos(d)/cos(asin(x0)))
     return v.at(301.*sin(d),cy+13.*sin(d)*yaw,mx),power
    space=1.-.72*(.391*event(f,2046.,37.51)+.121*event(f,2081.,32.))
    stretch=.451*(.89*event(f,2052.,37.51)+.38*event(f,2090.,24.))
    for j in (-1.,1.):
     if cap>.0001:
      v.bar(91.*j,-103.-9.*chirp+13.*lean,71.*cap**.64,-j*(6.-18.*lean),C,10.49*(.667+.333*cap),cap)
     onset=S(min(d,32.6289),32.61,32.807)
     wink=S(f,1977.3+.477*j,1984.85+.477*j)
     lid=onset+(1.-onset)*wink
     cx=89.*j-10.
     cy=-55.+3.9*chirp-1.36*absorb-2.*blush
     part,opacity=roll(cx,cy)
     with part:
      if tone==C:head.lid(v,.0,.0,lid,32.,False,hush*opacity)
      else:
       u,h=head.stroke(False)
       v.poly(h,tone,0.,hush*opacity*space,True)
     ah=(.544+.44*blush)*S(f,1978.78,1987.)*hush*space
     if ah>.001:
      part,opacity=roll(j*125.-7.,-28.+1.16*absorb)
      with part:
       for i in (-1.,0.,1.):
        v.bar(10.87*i,0.,13.56,-61.,P,3.72,ah*opacity)
    w=32.+4.6*lean-4.73*duck-6.2*dimple+6.8*blush
    part,opacity=roll(-13.,-18.+3.86*chirp-7.5*duck)
    with part:
     with v.at(.0,.0,1.-stretch*.66,.0,1.-stretch*.63):
      v.curve([(-w,-16.),(-w*.64,5.,w*.53,11.,w,-19.)],tone,7.21,hush*opacity*space)
  # Bounce from the ear, confined to the moving silver edge.
  h=.29*hush*event(f,1985.,22.51)
  pool(v,-128.+4.*react,98.,122.,56.,0xff8bb6eb,h)
def install():
 old=sky.cloudface
 if getattr(old,"_resting266",False):return
 @wraps(old)
 def look(v,t):
  f=t*60.
  if START<f<SOFT:return message(v,t)
  return old(v,t)
 look._resting266=True
 sky.cloudface=look
