"""Exposure study. The gold point keeps travelling across the change of focus."""
from paper import *
import stardrift as film
import moonbranch as tree

BEGIN=144.705
END=145.856
def background(v,t,h):
 if h<1.:
  tree.illumination(v,t)
 if h>.0:
  if h<1.:v.c.saveLayerAlpha(None,round(255.*h))
  v.all(D);film.field(v)
  if h<1.:v.end()

def shutter(v,t,version):
 x,y,r=film.disc(t)
 if version==4:
  # Rack focus on a pool of blue rather than pulling the moon across the
  # whole screen. Use one gradient. At the end it is a flat, inked disc.
  a=S(t,144.755,145.698)
  sharp=S(t,144.998,145.751)
  if sharp>.999:
   v.dot(x,y,r,U)
  elif a>.0:
   p=sk.Paint(AntiAlias=True,Alphaf=a)
   radius=r*(1.+.371*(1.-sharp))
   interior=r/radius
   blur=(1.-sharp)*.218
   p.setShader(sk.GradientShader.MakeRadial((x,y),radius,[U,U,
    (199<<24)|(U&0xffffff),(94<<24)|(U&0xffffff),(16<<24)|(U&0xffffff),U&0xffffff],
    [.0,interior-blur,interior-.47*blur,interior,interior+.71*blur,1.]))
   v.c.drawCircle(x,y,radius,p)
 elif version==1:
  # Retain the little blade and ease the aperture over a longer path.
  q=tree.sprig(t,1)
  u=S(t,144.886,145.731)
  if u<.999:
   tree.aperture(v,145.181+.238*res(t,144.886,145.731),q,x,y,r)
  else:v.dot(x,y,r,U)
 elif version==2:
  # The warm script has a quiet pool of light behind it before the change.
  a=S(t,144.504,145.711)
  k=S(t,145.001,145.79)
  v.dot(x,y,r*(.86+.14*k),U,a)
 else:
  # A slow arc of shadow on the same disc. Only the leading rim brightens.
  p=S(t,144.687,145.663)
  a=S(t,144.943,145.652)
  if p>.0:
   with v.at():
    v.disc(x,y,r)
    v.dot(x,y,r,0xff294c8c,p)
    v.dot(x-(1.-p)*664.,y+107.*(1.-p),r,U,a)
 k=S(t,145.374,145.841)
 v.dot(x,y,r+21.,L,.43*k,2.)

def enter(v,version=4):
 t=v.t
 if t<BEGIN:tree.main(v,t);return
 if t>=END:
  v.all(D);film.field(v);film.narrow(v);return
 h=S(t,144.768,145.604)
 background(v,t,h)
 if version!=1:shutter(v,t,version)
 # Fly the point back out of the leaf on its original arc.
 out=S(t,145.036,145.407) if version==4 else S(t,145.043,145.576)
 if out<1.:
  if out>.0:v.c.saveLayerAlpha(None,round(255*(1.-out)))
  with v.at(-21.*out,46.*out):
   tree.branchlayer(v,t,version==1)
  if out>.0:v.end()
 if version==1:shutter(v,t,version)
 tree.lyrics(v,t)
 w=S(t,145.305,145.815)
 if w>.0:film.lit(v,power=.955,flood=(w,-2090.))
 film.lyrics(v,S(t,145.259,145.436))
 film.gold(v)
