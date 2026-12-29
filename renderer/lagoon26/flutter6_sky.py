"""From the flare at the aperture to the flower that comes to rest on her fringe."""
from paper import *
from indicate import xy,turn
from breezy import breath
from graphics import cloud
from flutter6_hand import wedge
from flutter6_pose import active,BEGIN,RESTORE
import petalcatch as cat

old_air=cat.backdrop
old_flower=cat.floret
old_blossom=cat.blossom
old_glint=cat.glint

def ribbon(v,a,b,colors,stops):
 ink=sk.Paint(AntiAlias=True)
 ink.setShader(sk.GradientShader.MakeLinear([a,b],colors,stops))
 v.c.drawPaint(ink)

def glow(v,x,y,r,col,alpha):
 if alpha<.002 or r<.01:return
 ink=sk.Paint(AntiAlias=True)
 ink.setShader(sk.GradientShader.MakeRadial((x,y),r,
   [op(col,alpha),op(col,.451*alpha),op(col,.135*alpha),op(col,0.)],[.0,.44,.772,1.]))
 v.c.drawCircle(x,y,r,ink)

def frame(t):
 u=t-cat.LAUNCH
 # Leave breathing room above the pads at the exact instant of print.
 # The toe only breaks the circle after the camera has seen its outline.
 follow=S(t,70.77,71.237)*(1.-S(t,71.257,72.137))
 return (493.+17.*S(u,.08,1.95)+76.*follow,
     548.-41.*S(u,-.19,1.131)-9.*follow,425.+26.*S(u,.0,1.45)-8.*follow)

def air(v,option=1):
 t=v.t
 if option!=1 or not BEGIN<=t<RESTORE:return old_air(v,option)
 u=t-cat.LAUNCH
 x,y,r=frame(t)
 a=active(t)
 v.all(C)
 v.dot(x,y,r,L)
 with v.at(x,y):
  v.disc(0.,0.,r)
  ribbon(v,(83.,-r),(-89.,r),
      [op(0xff8cbdf2,.413*a),op(L,0.),op(0xffffedc9,.44*a)],[.0,.512,1.])
  glow(v,238.,-262.,465.,0xffffefc6,.183*a)
  # The trailing edge of the original shutter. Let the bloom travel
  # diagonally up the lens and fall away before the pads touch the rim.
  flare=breath(t,70.462,70.58,70.978)
  if flare>.002:
   z=blossom(t)[0]
   glow(v,z.real-x-61.,z.imag-y,766.,0xffffebbf,.63*flare)
  clear=1.-S(t,71.461,72.398)
  cloud(v,-243.+u*14.+16.*clear,-272.-14.*clear,245.-81.*clear,C)
  cloud(v,323.-u*14.-55.*clear,165.-11.*clear,279.-50.*clear,C)
  for px,py,r,b in ((-101.,-214.,21.,.23),(-150.,-179.,9.,.334),
           (167.,251.,18.,.846),(.0,266.,10.,1.092),(-257.,-109.,14.,1.589)):
   v.star(px,py,r*breath(u,b-.32,b,b+.414),C,1.,12.*u,1.26)

def blossom(t):
 z,k,a,b=old_blossom(t)
 if not BEGIN<=t<RESTORE:return z,k,a,b
 # Start at the lens reflection as the picture develops. As soon as
 # the word appears, the flower has crossed to the left of its margin.
 flash=S(t,70.848,70.459)**2.295
 z+=(1348.7+474.5j-z)*flash-225.j*flash*(1.-flash)
 p=breath(t,71.555,71.624,71.75)
 z+=(2.51-1.13j)*p
 # One small, delayed turn after the touch. Arrive on the hairpin's
 # measured position and orientation, without a second bounce.
 a+=15.324*breath(t,71.63,71.856,72.277)
 b-=.037*breath(t,71.603,71.771,71.972)
 return z,k,a,b

def floret(v):
 t=v.t
 if not BEGIN<=t<RESTORE:return old_flower(v)
 z,k,a,b=blossom(t)
 x,y=xy(z)
 h=active(t)
 press=breath(t,71.55,71.627,71.764)
 g=breath(t,70.499,70.623,70.864)
 if g>.001:glow(v,x,y,124.,0xffffcd71,.43*g)
 with v.at(x,y,k,a,k*b):
  v.path(cat.FLOWER,R)
  # A small turn of the face passes through the highlight. The original
  # five-lobed silhouette is the same one that will become the hairpin.
  dx,dy=xy(turn(-a)*(2.7+4.5j))
  wedge(v,cat.FLOWER,dx,dy,0xffffac5e,h*.684)
  wedge(v,cat.FLOWER,-dx*.96,-dy,0xffbd2730,h*.45)
  v.dot(.87,2.12,16.12,0xffcc3033,.54*h)
  v.dot(0.,0.,15.08,C)
  v.dot(-4.,-5.,4.58,WH,h*.93)
  if press>.001:
   # The little warm cast is clipped to the petal underneath the toe.
   v.clipshape(cat.FLOWER)
   v.c.scale(1.,1./b)
   v.c.rotate(-a)
   v.dot(-69.,-1.,25.8,0xffb92329,.437*press)

def glint(v):
 t=v.t
 if t<BEGIN or t>=RESTORE:return old_glint(v)
 if t<=71.56 or t>=71.901:return
 a=breath(t,71.56,71.652,71.883)
 q=S(t,71.561,71.916)
 x=913.+82.*q
 y=216.-26.*q
 # The two strokes open out from the touch. Keep the star beneath
 # them small enough to leave the silhouette of the outer toe visible.
 p=breath(t,71.579,71.666,71.789)
 v.star(x+31.,y+10.5,13.*p,0xffefa03a,.94,8.,1.1)
 for j,(u,w,k,r) in enumerate(((-10.,-23.,31.,-16.),(20.,-17.,21.,21.))):
  roll=breath(t,71.585,71.678,71.901) if j else a
  if roll<.002:continue
  with v.at(x+u,y+w,roll,r):
   v.curve([(-1.9,0.),(-3.5,-.19*k,-4.9,-.816*k,-2.8,-k),
       (-1.2,-k-2.6,3.6,-k-1.,4.2,-k),(4.9,-.76*k,3.1,-.19*k,1.7,0.),()],R)
