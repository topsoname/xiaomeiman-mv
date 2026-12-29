"""One front element, first holding the previous exposure, then the horizon.
Use mip levels while the reflection contracts through the lens.
"""
from paper import *
from relay import pool,tint,ray
import lensmount as front
from indicate import keys
START=181.666
MARK=184.353
SHRINK=185.587
END=186.954
negative=front.negative
def reflected(v,u,k,opacity=1.):
 if not (START<=v.t<START+.711):return negative(v,u,k,opacity)
 if opacity<=0.:return
 q,img=front.sight(front.STEP+u,S(u,-.137,.132),front.RADIUS,front.DISTANCE)
 offx,offy,m=q.position
 f=S(u,-.165,.069)
 s=lerp(m,k.red/823.,f)
 x=lerp(offx-474.*m,k.x-500.*s,f)
 y=lerp(offy-1528.*m,k.y-772.*s,f)
 v.dot(k.x,k.y,k.red,R)
 dst=rect4(*front.VIEW)
 with v.at(x,y,s):
  # The exposure starts at portrait scale and shrinks 5.7x. A cubic
  # kernel on the full-res cel skips the thin ink of eyes and cuffs.
  blend=S(u,.0,.063)
  if blend<1.:
   v.c.saveLayer(dst,None)
   v.c.drawImageRect(img,dst,sampler('best'),pm(WH,1.-blend))
  paint=pm(WH,opacity*blend)
  if blend<1.:paint.setBlendMode(sk.BlendMode.kPlus)
  v.c.drawImageRect(img.withDefaultMipmaps(),dst,sampler('high'),paint)
  if blend<1.:v.c.restore()
def ramp(v,x,y,w,h,direction,colors,offsets):
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeLinear(direction,colors,offsets))
 v.c.drawRect(rect4(x,y,w,h),p)
def strength(t):
 return S(t,182.116,182.527)*(1.-S(t,186.356,186.791))
def advance(t):
 return S(t,184.093,184.822)
def front_light(v,t):
 # The scene above the pier appears as a narrow amber crescent at the
 # bottom of the convex surface. Keep the iris readable beneath it.
 k=strength(t)
 if k<.001:return
 near=advance(t)
 rest=1.-S(t,182.524,183.247)
 rise=S(t,185.256,185.639)
 ex=S(t,185.708,185.934)
 tinting=k*(1.-near*.21)*(1.-ex*.168)
 with v.at():
  v.disc(.0,.0,119.72)
  ramp(v,-121.,-121.,242.,242.,[(-79.,-91.),(72.,94.)],
   [tint(0xff90d5ff,.264*tinting),tint(0xff5d9edf,.042*tinting),
    tint(0xff287dda,.176*tinting),tint(0xffa1cefd,.247*tinting)],[0.,.433,.774,1.])
  with v.at(.0,72.8+12.9*near-9.*rest,1.,-2.3+2.3*near):
   v.curve([(-126.,-18.),(-74.,5.,50.,8.,125.,-18.),
      (61.,11.,-36.,9.,-126.,-18.),()],0xffffdc8e,0.,.71*tinting)
   x=37.+16.*rest-78.*near
   for i in range(5):
    y=7.41+i*4.57
    xx=x+13.5*sin(5.53*i+t*1.713)
    v.oval(xx,y,10.96+9.3*cos(t*2.15+i*4.215)**2,1.57,C,
      (.276+.179*sin(i+2.19*t))*tinting)
   pool(v,x,2.,37.,28.,P,.207*tinting)
  a=-149.+19.*near-19.*rest
  v.arc(.0,.0,114.5,a,48.-16.*near,C,3.67,.712*tinting)
  v.arc(.0,.0,114.5,a+54.-16.*near,3.1,C,3.44,.778*tinting)
  v.arc(.0,.0,110.4,a+5.3,25.,L,1.25,.56*tinting)
  v.arc(.0,.0,115.4,a+182.,43.,0xff92bdef,2.8,.623*tinting)
  ray(v,0.,0.,22.4, .783*k*event(t,185.504,.226),-6.,.864)
 q=-45.-13.*rest+21.*near
 v.arc(.0,.0,188.,q-112.,54.,P,1.91,tinting*.82)
 v.arc(.0,.0,189.4,q+71.,38.,J,2.53,tinting*.76)
def _angle(t):
 # Coast to a quiet resting point before the eyes seek the button.
 t-=START
 return keys(t,((.637,-21.021,-33.),(1.191,-32.1,0.),
    (2.394,-32.1,0.),(3.175,-63.29,0.),(3.244,-62.93,0.),
    (3.369,-71.04,-3.16),(3.422,-70.61,0.),
    (3.757,-70.61,0.),(3.963,3.2,691.),(4.283,35.6,0.)))
def wide(v,u,k):
 if not START<=v.t<MARK-.338:return _develop(v,u,k)
 if u>.637:k=front.replace(k,turn=_angle(v.t))
 _develop(v,u,k)
 with k.hinge(v,True):front_light(v,v.t)
def close(v,f,angle,opn,detail=1.):
 if not START<=v.t<END:return _barrel(v,f,angle,opn,detail)
 # In the straight-on view the whole barrel is hidden behind the
 # front element. Avoid stacking a faceted mask under the round ink.
 side=S(f.setup.tilt,.0,.946)
 if side>=1.:_barrel(v,f,_angle(v.t),opn,detail)
 else:
  if side>.001:
   vertices=[pt(0.,16.,205.,6.*j)for j in range(60)]
   mask=releaser.contour(f.plane_pt(vertices,0.)+f.plane_pt(vertices,63.))
   v.path(mask,C,0.,side)
   for z,h in ((.0,N),(34.,C),(43.,N),(59.,C)):
    edge=[pt(0.,16.,199.,6.*j)for j in range(60)]
    v.path(f.surface(edge,z),h,0.,side)
  with v.at():
   f.apply(v,63.)
   v.dot(.0,16.,205.,C)
   releaser.lens(v,.0,16.,193.,_angle(v.t),opn,detail=detail)
 with v.at():
  f.apply(v,63.)
  with v.at(.0,16.):front_light(v,v.t)
import releaser
_develop=front.develop
_barrel=releaser.barrel
def install():
 if getattr(front,'_surf6_glass',False):return
 front._surf6_glass=True
 front.negative=reflected
 import shorefocus
 shorefocus.develop=wide
 releaser.barrel=close
