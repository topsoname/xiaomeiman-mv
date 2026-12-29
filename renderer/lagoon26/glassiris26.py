"""A single window stays reflected in each eye through its occlusion.
The eye aperture, lash articulation and the tear belong to the original
performance; no new horizontal movement or blink is added."""
from paper import *
import raingaze as actor
from raingaze import paths,FAR,NEAR,oval,INK,TOOTH,fill,me,ae
from nuzzle26 import under
version=2
def eye(c,e,close=0.,up=0.,down=0.,k=0.,dx=0.,dy=0.,size=1.):
 sign=1. if e is FAR else -1.
 q,b=paths(e,close,up,down,k)
 c.save()
 if close<.956:
  r=tuple(a if j%2==0 else a-1.78*S(close,.956,.73) for j,a in enumerate(q))
  # Retain the visible lower rim of the eye. The last few pixels toward
  # the nose wrap up and meet the medial corner, even half closed.
  weight=S(close,.052,.443)*(1.-S(close,.84,.97))
  end=np.array(b[6:])
  reach=np.array(r[6:])
  w1=np.array(b[4:6])
  v1=reach-end
  K=end+v1*.52
  K[0]-=sign*1.34*weight
  side=(float(K[0]),float(K[1]),*b[6:])
  start=w1+np.array([-2.4*sign,-1.68])*weight
  p=shape(r[:2],r[2:],side,(*start,*b[2:4],*b[:2]),())
  c.clipPath(p,True)
  x,y,rx,ry,theta=e.pupil
  dx*=rx/42.
  dy=(dy-3.7*close)*ry/51.5
  # Roll the top of the pupil behind the lid along the eye's curve.
  rx*=1.-.118*S(close,.356,.881)
  dy-=1.56*S(close,.28,.82)
  oval(c,x+dx,y+dy,rx*size,ry*size,theta,INK)
  c.save()
  form=sk.Path();form.addOval(sk.Rect.MakeLTRB(-rx*size,-ry*size,rx*size,ry*size))
  mat=sk.Matrix.RotateDeg(theta)
  mat.postTranslate(x+dx,y+dy)
  form.transform(mat)
  c.clipPath(form,True)
  if version>1:
   v=Paper(c)
   under(v,x+dx,y+dy,rx*size,ry*size,theta,.576*(1.-.61*S(close,.624,.948)),0)
  for j,(a,l,w,h,r) in enumerate(e.glints):
   # She can blink across a bright window. The reflected source does
   # not shrink to a point in anticipation of the closing eyelid.
   haze=S(close,.422,.902)
   z=size*(1.-(.104 if j in(0,2) else .18)*haze)
   col=TOOTH
   if j==3:
    col=mix(col,0xffbadeff,.075+.78*haze)
    z*=(1.-.355*haze)*(1.-.89*S(close,.651,.923))
   elif j!=0:
    col=mix(col,0xffbad6fc,.23*haze)
   oval(c,a+dx*.84,l+dy*.91,w*z,h*z,r,col)
  c.restore()
 c.restore()
 if close<.956:
  w=S(close,.974,.536)*e.weight*.235
  z=lambda u:ae.cubic(b,u)
  for j in range(3 if e is FAR else 2):
   u=.062+.111*j
   x,y=z(u)
   fill(c,INK,(x,y),(x-sign*.77*w,y-.10*w,x-2.04*w*sign,y+1.9*w),(x-.88*w*sign,y+.37*w,*z(u+.13)))
  fill(c,INK,z(.052),
       (z(.36)[0],z(.36)[1]-.693*w,z(.67)[0],z(.67)[1]-.68*w,*z(1.)),
       (z(.67)[0],z(.67)[1]+.46*w,z(.36)[0],z(.36)[1]+.75*w,*z(.052)))
 me._ribbon(c,q,e.weight,3,1.,close)
 fan=S(close,.54,.04)
 if fan and e is NEAR:
  def loc(u,k):
   x,y,nx,ny=me._point(q,u)
   return x+nx*k*e.weight,y+ny*k*e.weight
  for j in range(4):
   u=(.741,.788,.845,.911)[j]
   x,y=loc(u,.365)
   a,b,nx,ny=me._point(e.top,u)
   a+=nx*.365*e.weight
   b+=ny*.365*e.weight
   tx,ty=((438.,520.),(426.,537.),(416.,548.),(424.,575.))[j]
   vx,vy=(tx-a)*fan,(ty-b)*fan
   dx,dy=vy,-vx
   loft=(.134,.117,.093,.061)[j]
   start=loc(u-.057*fan,.286)
   end=loc(u+.062*fan,.224)
   fill(c,INK,start,(x+vx*.28+dx*loft,y+vy*.28+dy*loft,x+vx*.68+dx*loft,y+vy*.68+dy*loft,x+vx,y+vy),
        (x+vx*.64+dx*(loft+.077),y+vy*.64+dy*(loft+.077),x+vx*.14+dx*.18,y+vy*.14+dy*.18,*end))

def install():
 actor.eye=eye
