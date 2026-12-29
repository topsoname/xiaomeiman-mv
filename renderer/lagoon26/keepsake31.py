"""Cel pass for the small print. A single continuous moving object links
the previous flower to the blue underline in the photograph margin."""
import rosedrift31 as rig
from paper import *
import yearbook,cut
current=[0]
def track(f,k):
 return rig.params(f,k,yearbook.layout(f/60.))
def analytic(f,k):
 return rig.matrix(track(f,k))
model=analytic
def emblem(v,f,k):
 p=track(f,k)
 x,y,h,r,spin,yaw,tilt,fold,open=p
 m=model(f,k)
 outlines=rig.axes(m)
 # Apply one translucent cast, never a separate opacity on each lobe.
 # On the moving edge of paper the cast dies before the seal is set.
 if open>.023:
  opacity=k.gloss*open*min(1.,abs(f-k.stop)/8.)
  v.c.saveLayerAlpha(sk.Rect.MakeLTRB(x-50.,y-50.,x+70.,y+74.),round(255.*opacity))
  with v.at(x+open*6.4,y+open*11.1,1.-.055*open):
   for cx,cy,w,b,a in outlines[:5]:
    with v.at(cx-x,cy-y,1.,a):
     v.oval(0.,0.,w,b,N)
  v.end()
 for j in sorted(range(5),key=lambda u:m[u,2,3]):
  cx,cy,w,b,a=outlines[j]
  normal=m[j,:,2];normal=normal/np.linalg.norm(normal)
  bright=.034*open*min(1.,max(.0,-1.7*normal[0]-1.35*normal[1]))
  shade=.074*open*min(1.,max(.0,normal[0]+1.5*normal[1]))
  with v.at(cx,cy,1.,a):
   v.oval(0.,0.,w,b,mix(mix(R,N,shade),C,bright))
 cx,cy,w,b,a=outlines[-1]
 with v.at(cx,cy,1.,a):
  v.oval(0.,0.,w,b,C)
def layer(v,caller,k):
 t=v.t;f=t*60.
 if not k.start<f<k.stop:
  if k.stamp<=0 or f<k.stop or f>12089:return caller(v)
  s=yearbook.layout(t)[2]
  if s*k.stamp>=16.25:return caller(v)
  old=v.flower
  def mark(x,y,r,*args,**kw):
   if abs(x-.809*s)<.01 and abs(y-1.034*s)<.01 and abs(r-15.)<.001:
    r=track(f,k)[3]
   return old(x,y,r,*args,**kw)
  v.flower=mark
  try:return caller(v)
  finally:v.flower=old
 # Capture exactly two existing drawings of this seal. In this short
 # interval one call or the other may be absent. The new seal survives
 # the cut which only affects the lyrics and the photograph.
 old=v.flower
 rule=v.line
 def keep(x,y,r,*args,**kw):
  if abs(x-206.)<.01 and abs(y-681.)<.01 and abs(r-25.)<.001:return
  if 100.<x<164. and abs(y*.809-x*1.034)<.01 and abs(r-15.)<.001:return
  return old(x,y,r,*args,**kw)
 def grow(x,y,X,Y,*args,**kw):
  if k.draw>0 and abs(y-Y)<.001 and 128<y<192 and abs(y*.905+x*1.037)<.01:
   pos=track(f,k)
   xx,yy,s,a=yearbook.layout(t)
   d=(pos[0]-xx)*cos(radians(a))+(pos[1]-yy)*sin(radians(a))
   D=sat((d-.116*s-x)/(X-x))
   u=lerp(1.,D,k.draw)
   X=lerp(x,X,u)
  return rule(x,y,X,Y,*args,**kw)
 v.flower=keep;v.line=grow
 try:caller(v)
 finally:v.flower=old;v.line=rule
 emblem(v,f,k)
def install():
 if getattr(cut,'_keepsake',False):return
 cut._keepsake=1
 prior=cut.draw
 def relay(v):
  index=current[0]
  if index<0:return prior(v)
  return layer(v,prior,rig.cases[index])
 cut.draw=relay
