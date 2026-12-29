"""Keep the shadow of the near curls intact over all three pieces of the neck.
The cast is made once, after pinning the moving jaw to the clavicle."""
from paper import *
import nuzzle26 as contact, liftcoat as profile
from indicate import xy
def install():
 if getattr(profile,'_auricle',False):return
 profile._auricle=True
 cached=contact.stencils()
 old=profile.exposure
 def bare(t):
  # Keep the whole cast on the rest cel, clear it on the split one.
  # The two passes can share the same sample time but never the matte.
  if t<197.101:profile.mt._rig('touch').last=None
  sl,a=cached[10]
  try:
   cached[10]=sl,a*0.
   return old(t)
  finally:
   cached[10]=sl,a
   if t<197.101:profile.mt._rig('touch').last=None
 profile.exposure=bare
 prev=profile.Profile.draw_head
 def paint(self,v,src,bone,t):
  prev(self,v,src,bone,t)
  shade(v,bone,t)
 profile.Profile.draw_head=paint
def shade(v,bone,t):
 strength=.565*(1.-S(t,198.682,199.062))
 if strength<.00025:return
 # The warm penumbra follows hair, not the neckline of the blouse.
 # These local points are inside the interval between ear and collar.
 u=sat(profile.PITCH(t)/38.)
 a=profile.aim(bone,755.6,539.)
 b=profile.aim(bone,907.,518.)
 left=profile.aim(bone,772.,525.)
 top=profile.aim(bone,828.,467.)
 right=profile.aim(bone,882.,494.)
 c=profile.aim(bone,813.,522.)
 n=profile.aim(bone,791.,528.)
 tail=c+complex(27.-15.*u,48.-16.*u)
 q=shape(xy(left-4.j),xy(n-11.j),xy(top),xy(right-7.),
   (*xy(right+14.j),*xy(c+36.+14.j),*xy(c+3.7+4.j)),
   (*xy(c+8.+21.j),*xy(tail-10.-8.j),*xy(tail)),
   (*xy(c+5.+31.j-11.j*u),*xy(n+15.+16.j),*xy(n+3.j)),
   (*xy(n-7.+5.j),*xy(left+8.+3.j),*xy(left-4.j)),())
 fence=shape(xy(a+6.-44.j),xy(b-13.-63.j),xy(b-3.+5.j),(925.,536.),(838.,598.),(794.,579.),xy(a+7.),())
 with v.at():
  v.clipshape(fence)
  for soft,k in [(True,.41),(False,.59)]:
   p=sk.Paint(pm(0xfff8e0cc,k*strength));p.setBlendMode(sk.BlendMode.kMultiply)
   if soft:p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,1.51))
   v.c.drawPath(q,p)
