"""The flight from the harbour to the first flower. Append after the
existing Cape01, Cape02 and Cape03 layers, inside [255,438) at 60 fps.

Leave the iris, shimmer, camera, town geometry, ferry, kitten, flower
and title exposure on the original marks. Three distant birds follow
the lead across the sky. Only one silhouette enters the red roundel.
"""
from math import sin,cos
from paper import C,N,L,J,Paper,S,mix
from graphics import cloud
import windward as scene

# Preserve the five clouds but give the disc room above and at the
# sides, including the instant that it opens up behind the portrait.
BANK=((-154.,263.,376.,72.,.974),(1321.,94.,213.,72.,.862),
      (1626.,333.,547.,63.,.981),(514.,367.,203.,36.,.821),
      (144.,96.,163.,56.,.917))
OTHERS=((402.,125.,109.,14.,.551,.93),(261.,205.,133.,21.,.427,.826),
        (444.,257.,101.,15.,.334,.769))
MIST=0xffb6d6f2

def course(u,i):
 t=u+4.388
 if not i:
  # Single rightward pass. The star is at (1233,224) on frame 426.
  # Aim the leading tip, leaving the body to one side of the glint.
  f=u/2.69533
  centre=4.*f*(1.-f)
  x=514.+(1179.15-514.)*f-3.64*centre
  y=208.+57.*centre+5.92*sin(u*4.68-.691)-13.17*sin(1.579*u)
  y-=S(t,5.788,6.92)*17.2*(.5+.378)
  go=S(t,6.281,7.104)
  y+=go*(242.74-y)
  size=1.031-.131*S(t,5.653,6.757)-.161*S(t,6.137,7.273)
  bank=5.*cos(1.67*u-1.43)-6.21*S(t,5.671,6.639)+7.8*go
  a=1.-.923*S(t,6.979,7.199)
  col=mix(N,0xff713433,.166*S(t,5.611,6.04))
  col=mix(col,0xffd75538,.14*S(t,6.752,7.158))
 else:
  x0,y0,rate,amp,size,alpha=OTHERS[i-1]
  x=x0+rate*u+(1.-.957)*(105.+42.*i)
  y=y0+amp*sin(1.741*u+i)
  bank=4.93*sin(2.39*u+.871*i)
  a=alpha*.953*(1.-.741*S(t,6.673-.089*i,7.149-.057*i))
  col=mix(N,0xff87b1d1,.06*(.3+.217*i))
 # Undo the original group lift for the lead. Let the distant birds
 # carry a little of it and keep the original optical exposure.
 g=S(t,6.888,7.226)
 x-=114.*g
 y+=231.*g*(1. if not i else .61)
 if i:x+=27.*g
 return x,y,size,bank,a,col

def wingpair(u,i):
 # Keep the top line of the wing off the belly, even when the tips
 # are low. The wrist leads the tip into the fold on the upstroke.
 t=u+4.388
 w=4.361*.983+.199*i
 phase=(t-5.862)*w+1.731*i+.057
 ease=(.889-.212*i)*S(t,6.213,6.919)
 q=1.-ease
 def arm(offset):
  theta=phase+offset
  wrist=24.+14.86*cos(theta)*q+6.34*ease
  flex=max(.0,-sin(theta-.168))*q
  extent=69.226-12.34*flex
  hand=13.3+20.97*cos(theta-.531)*q+9.41*ease-4.21*flex
  return wrist,extent,hand
 return arm(.0),arm(-.324)

def glide(v,u,i):
 x,y,z,r,a,col=course(u,i)
 (p,m,l),(q,n,h)=wingpair(u,i)
 with v.at(x,y,z,r):
  v.curve([(-m,-l),(-.79*m,-p,-.288*m,-p-5.,.0,-2.9),
    (.261*n,-q-4.311,.711*n,-q-1.8,n,-h),
    (.696*n,-q*.634,.269*n,-q*.592,1.2,8.421),
    (-.247*m,-p*.591,-.631*m,-p*.639,-m,-l)],col,a=a)

class Street(Paper):
 """Value range for the two actual rows of cottages. The nearest roof
 on each side keeps its red or navy. Cool the distant facades and
 return some sunlight to eaves facing the centre of the bay."""
 def __init__(self,v):
  super().__init__(v.c,v.t,v.k)
  self.sx=scene.loc(v.t)[0]
 def at(self,x,y):
  self.px=x
  self.j=0
  return super().at(x,y)
 def poly(self,pts,col,*args):
  # The house cel emits front, side and roof in this order.
  self.j+=1
  if self.j==1:
   self.far=(col==0xffd7e8f3)
   centre=self.px+.55*pts[2][0]
   ray=centre-self.sx
   self.side=1.-S(ray,-209.,257.)
   haze=1.-S(abs(ray),155.,678.)
   high=S(centre,423.,201.)+S(centre,1371.,1784.)
   self.tint=(.316 if self.far else .138)*(.81+.19*haze)*(1.-.74*high)
   self.sun=.84*(.45+.55*haze)
   self.warm=.17*haze
   if self.far:col=mix(col,C,.126*self.sun)
  elif self.j==2:
   col=mix(col,0xffffeed7,.219*self.side*self.sun)
  elif self.j==3 and col in (L,J):
   col=mix(col,0xffffefcd,(.123+.203*self.side)*self.sun)
   col=mix(col,0xffffdec1,.244*self.warm)
  return super().poly(pts,self.ink(col),*args)
 def ink(self,col):
  return mix(col,MIST,self.tint)
 def line(self,x,y,x1,y1,c,*args):
  sun=self.sun if c in (L,J) else self.sun*.213
  col=mix(self.ink(c),0xffffedc1,.215*sun)
  return super().line(x,y,x1,y1,col,*args)
 def sq(self,x,y,a,b,c,*args):
  # The tiny distant windows get one more pass than the chimneys.
  return super().sq(x,y,a,b,self.ink(c),*args)
 def dot(self,x,y,r,c,*args):
  return super().dot(x,y,r,self.ink(c),*args)
 def box(self,x,y,a,b,c,*args):
  return super().box(x,y,a,b,self.ink(c),*args)

def install():
 if getattr(scene,'_shore20',False):return
 original,flight,village=scene.clouds,scene.flock,scene.houses
 def bank(v,u,*args,**kw):
  if not 4.241<v.t<7.291:return original(v,u,*args,**kw)
  for x,y,w,rate,a in BANK:cloud(v,x+rate*u,y,w,C,a=a)
 def gulls(v,u,*args,**kw):
  if not 4.241<v.t<7.291:return flight(v,u,*args,**kw)
  for i in (2,1,3,0):glide(v,u,i)
 def lit(v,u):
  if 4.241<v.t<7.291:v=Street(v)
  return village(v,u)
 scene.clouds=bank
 scene.flock=gulls
 scene.houses=lit
 scene._shore20=True
