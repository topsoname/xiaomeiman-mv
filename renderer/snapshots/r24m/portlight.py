"""Inside the skylight, the same beacon and the first of seven moons."""
from night import *
from indicate import xy,turn
from sunlace import fade
import f_moon as sea
from rooflight import Lens,YKEY
import windowkey as key
import starwell
NEXT=136.136
FIRST=135.417
LAST=136.819
def outside(v,t):
 l=S(t,132.789,133.633)
 v.all(D)
 stars(v,t-starwell.AT,68,5,bright=1.-.41*l,avoid=((64,153,711,893),(1390,140,1875,860)))
def design(t,i):
 lens=Lens(t)
 if t<FIRST:return lens,.0,.0
 b=S(t,135.494,136.437)
 if i==0:
  lens.center-=complex(316.,-5.)*b
  lens.size*=1.+2.37*b*b
  lens.bank*=1.-b
  lens.tilt*=1.-b
  return lens,S(t,135.948,136.451),S(t,135.963,136.451)
 if i==1:
  lens.center-=complex(133.,3.)*b
  lens.size*=1.+.338*b
  lens.bank*=1.-.53*b
  return lens,S(t,135.633,136.259),S(t,135.671,136.223)
 lens.center+=complex(24.,4.)*b
 lens.size*=1.+.097*b
 lens.bank*=1.-.38*b
 return lens,S(t,135.568,136.314),S(t,135.587,136.11)
def pane(l):
 return polygon([xy(l.project(x,y,.0))for x,y in ((-357.,-355.),(357.,-355.),(357.,355.),(-357.,355.))])
def world(v,t,lens,i):
 u=t-NEXT
 a=S(t,135.543,136.623)
 b=S(t,135.515,136.383)
 p=res(t,NEXT,141.266)
 # The first crescent becomes the first portrait on the orbital arc.
 sky=mix(0xff385db5,D,b)
 v.all(sky)
 sea.longstars(v,u,p)
 # Keep some of the fine stars behind the blue of the still-closed window.
 if b<1.:
  stars(v,t-132.926,140,98,C,11,.88*(1.-b),((966,203,1221,489),),1.29)
 blend=S(t,135.818,136.502)
 z=lerp(1127.+343.j,962.+461.j+399.*turn(207.+6.*p),blend)
 z-=31.j*sin(pi*blend)
 r=lerp(97.,32.,blend)
 with v.at(*xy(z),r):
  v.dot(.0,.0,1.,mix(C,P,blend))
  v.dot(-.46-.19*blend,-.24+.12*blend,1.04+.02*blend,sky)
 k=S(t,136.342,136.581)
 if k>.001:
  with fade(v,k):sea.calendar(v,u,p,1)
 sea.copper(v,u)
 sea.coast_town(v,u,.55+.45*a,-46.*(1.-a))
 gleam=S(t,133.745,133.886)*(1.-S(t,134.099,134.328))
 if gleam>.001:
  x,y=xy(lens.aim())
  with fade(v,gleam):
   light=sk.Paint()
   light.setShader(sk.GradientShader.MakeRadial((x,y),160.,[C,P,P,0x00ffcd68],[.0,.39,.59,1.]))
   v.c.drawPaint(light)
def room(v,t,i):
 lens,expose,lift=design(t,i)
 outline=pane(lens)
 if expose<=.0:
  with v.at():
   v.clipshape(outline)
   world(v,t,lens,i)
 else:
  world(v,t,lens,i)
  if expose<1.:
   with fade(v,1.-expose):
    outside(v,t)
    fall=1.+311.*S(lift,.04,.86)
    reach=353.+76.*lift
    with v.at(*xy(lens.center),lens.size,lens.bank):
     v.c.concat(lens.matrix())
     def fade_edge(d):
      points=[xy(d*(-reach-fall)),xy(d*(reach+fall))]
      a=fall/(2.*(reach+fall))
      return sk.GradientShader.MakeLinear(points,[0x00ffffff,0x7cffffff,0xffffffff,0xffffffff,0x7cffffff,0x00ffffff],
        [.0,.5*a,a,1.-a,1.-.5*a,1.])
     shade=sk.Paint(BlendMode=sk.BlendMode.kDstOut)
     shade.setShader(sk.Shaders.Blend(sk.BlendMode.kModulate,fade_edge(1.+.0j),fade_edge(.0+1.j)))
     v.c.drawPaint(shade)
 if lift<1.:
  with fade(v,1.-lift):lens.frame(v,3,None)
def enter(v,i=2):
 t=v.t
 outside(v,t)
 room(v,t,i)
 if t<136.273:
  with fade(v,1.-S(t,135.916,136.257)):key.text(v)
