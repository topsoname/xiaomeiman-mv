"""A lapped timber casement over the bay. Added after shuttered31.
Only the stationary surround, its soft shadow, and hinge occlusion change.
The key-star, hinge angles, driven Blender mesh, lyrics and dolly are inherited.
"""
from math import radians, sin, cos
import cv2
import numpy as np
from paper import S, sk, polygon, mix, N
from indicate import turn, xy
from relay import tint, pool
import rooflight as roof
import ns_harbor as bay

# Sloping lower reveal and the rain hood. Depth is positive toward camera.
HOOD=1.42
SILL=1.21
BOARD=.89
SHADE=.91
PAINT=.402
WASH=.45
LEVEL=358.4

def point(d,x,y,z):
 x,y,k=d.on(x,y,z)
 return x/k,y/k

def path(d,*points):return [point(d,*p)for p in points]

def edge(d,v,width,y,z,c,thick=2.,a=1.):
 v.line(*point(d,-width,y,z),*point(d,width,y,z),c,thick,a)

def section(d,v,q,r,c,stroke=.83):
 x,y,z=q
 h,j,k=r
 vertices=path(d,(-x,y,z),(x,y,z),(h,j,k),(-h,j,k))
 v.poly(vertices,c)
 if stroke:v.poly(vertices,c,stroke,.92,True)
 return vertices

def slat(v,pts,c,w=1.):
 v.poly(pts,c)
 if w:v.poly(pts,c,w,1.,True)

def plane(d,v,x0,y0,x1,y1,z,c):
 slat(v,path(d,(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)),c)

def bath(d,v):
 # The faintest hint of the lapped boards, carried on the slope.
 with v.at():
  v.c.concat(d.matrix())
  # Retain the original opening all the way down to the glitter on the water.
  aperture=sk.Path()
  aperture.addRect(sk.Rect.MakeLTRB(-356.,-354.,356.,354.))
  v.clipshape(aperture,True)
  pool(v,0.,-72.,808.,792.,0xff4068a9,.36*BOARD)
  for j in range(-4,5):
   y=114.*j-15.
   a=.64*(1.-abs(y)/670.)*BOARD
   span=730.-abs(y)*.37
   paint=sk.Paint(AntiAlias=True)
   paint.setShader(sk.GradientShader.MakeLinear([(-span,y),(span,y)],
      [tint(0xff6d92d3,k*a)for k in(0.,.43,.43,0.)],[.0,.213,.787,1.]))
   v.c.drawRect(sk.Rect.MakeLTRB(-span,y-2.4,span,y),paint)
   paint.setShader(sk.GradientShader.MakeLinear([(-span,y),(span,y)],
      [tint(0xff040b27,k*a)for k in(0.,.72,.72,0.)],[.0,.204,.796,1.]))
   v.c.drawRect(sk.Rect.MakeLTRB(-span,y,span,y+8),paint)
  cap=389.+46.*HOOD
  lip=391.+48.*SILL
  r=107.*SILL
  y=LEVEL+.079*r+29.
  # One silhouette cast by the joinery rather than overlapping rectangles.
  drop=.332*r
  tx=drop*.406
  delta=.292*57.*HOOD
  side=403.
  frac=SHADE
  w=0xff0a1531
  v.poly([(-side,-377.),(-cap+.19*delta,-377.),(-cap+delta*.356,-377.+delta*.67),(-side,-356.),
      (-side,358.),(-lip+13.,y-17.),(-lip+tx+5.,y+drop),
      (lip+tx-4.,y+drop),(lip+tx,y+drop-6.),(lip+2.,y-28.),(side+12.,352.),(side+12.,-355.),
      (cap+delta*.355,-376.+delta*.86),(cap+delta*.31,-396.),(side-3.,-394.),(-side,-377.)],w,.0,frac)
  v.box(-401.,-369.,802.,732.,0xff142750)

def jamb(d,v):
 # The pivot plates sit on the stationary reveal, not the swinging leaf.
 side=mix(0xff2d4b86,0xff447fa0,PAINT)
 rim=mix(0xff83adea,0xff95d6eb,PAINT)
 for sign in (-1,1):
  def at(x):return x*sign
  plane(d,v,at(352.),-371.,at(401.),364.,.0,0xff142650)
  plane(d,v,at(358.),-370.,at(392.),361.,11.,side)
  plane(d,v,at(360.),-369.,at(370.),361.,12.,0xff1c3768)
  plane(d,v,at(389.),-369.,at(399.),361.,9.,0xff223868)
  for x,w,ink in ((399.,2.7,rim),(379.,2.3,mix(side,rim,.41)),(363.,3.,0xff6092dc)):
   v.line(*point(d,at(x),-365.,12.),*point(d,at(x),363.,12.),ink,w)
  for y in (-219.,218.):
   with v.at():
    v.c.concat(d.matrix(w=13.))
    v.sq(at(366.),y,31.,55.,0xff19294d,4.)
    v.sq(at(367.),y-1.,26.,46.,0xff567ab2,3.)
    v.bar(at(367.),y-20.,11.,0.,0xff8badd9,2.)
    v.dot(at(373.),y,3.,0xff1f3968)
  with v.at():
   v.c.concat(d.matrix(w=12.))
   v.poly([(at(353.),-373.),(at(401.),-373.),(at(401.),-315.+sign*5.),(at(353.),-315.)],0xff091239,.0,.5)
   v.poly([(at(353.),-315.),(at(401.),-315.+sign*5.),(at(401.),-296.+sign*5.),(at(353.),-296.)],0xff0e1b3b,.0,.31)

def lintel(d,v):
 # The rain cap has a dark soffit. A slightly wider drip hangs over the joint.
 k=HOOD
 width=389.+46.*k
 bright=mix(0xff8eb7f4,0xffbfe1f2,PAINT)
 steel=mix(0xff35589a,0xff457caa,PAINT)
 face=mix(0xff244780,0xff315e87,PAINT)
 shadow=0xff132851
 recess=0xff0c193b
 height=-353.
 a=(402.,height,.0)
 b=(403.,height-3.6,12.)
 c=(402.,height-22.,12.)
 m=(width-21.,height-27.,36.*k)
 e=(width,height-29.,57.*k)
 f=(width,height-43.,57.*k)
 g=(width-6.,height-49.,53.*k)
 for p,q,color in ((a,b,recess),(b,c,face),(c,m,shadow),(m,e,recess),(e,f,steel),(f,g,0xff5b89c8)):
  section(d,v,p,q,color)
 edge(d,v,*b,0xff658ad3,2.7)
 edge(d,v,*m,0xff39588c,2.2)
 edge(d,v,*e,0xff6793d7,2.4)
 edge(d,v,*g,bright,3.22)
 v.poly(path(d,(-e[0],*e[1:]),(-f[0],*f[1:]),(-g[0],*g[1:]),g,f,e),bright,2.12)

def moon(d,v,ledge,z,h):
 t=d.t
 if t<=134.074:return
 # Direction from the moon in camera space. Slats and arch are masked by
 # the solid bottom rail from this angle. Cast the bottom edge onto the nosing.
 q=bay.Tide(t)
 moon=q.first_moon[0]
 p=(moon-d.center)/(d.size*turn(d.bank))
 fn=roof.FOCAL
 dx=-p.real/(d.c*fn+d.s*p.imag)
 dy=(d.s*fn-d.c*p.imag)/(d.c*fn+d.s*p.imag)
 dy=max(.155,dy)
 level=LEVEL
 slope=(h-level)/z
 def light(x,y,u):
  along=(level+slope*u-y)/(dy-slope)
  zc=u+along
  return point(d,x+dx*along,level+slope*zc,zc)
 def both(sg):
  th=radians(roof.opening(t,sg))
  cs=cos(th);sn=sin(th)
  def corner(i,w,y=348.):
   x=sg*(roof.PIVOT-i*cs+w*sn)
   b=roof.ZA+i*sn+w*cs
   return light(x,y,b)
  # Only z on the ledge matters. Limit the two long end edges to a
  # short distance past the camera-facing lip.
  zc=min(roof.WIDTH,(z+15.)/max(.001,sn))
  cloud=np.float32([corner(i,w,y)for i in(0.,zc)for w in(-roof.THICK,roof.THICK) for y in (348.,302.)])
  hull=cv2.convexHull(cloud).reshape(-1,2)
  v.clipshape(polygon(hull),True)
 glow=S(t,134.095,134.594)*(1.-S(t,135.618,136.03))
 if glow<.001:return
 with v.at():
  v.clipshape(polygon(ledge))
  v.clipshape(polygon([point(d,x+dx*j,level+slope*j,j)for x,j in[(-351.,.0),(351.,.0),(351.,z),(-351.,z)]]))
  both(-1);both(1)
  u=WASH*glow
  x=p.real
  paint=sk.Paint(AntiAlias=True)
  paint.setShader(sk.GradientShader.MakeLinear([(x-293.,.0),(x+436.,.0)],
   [tint(c,u*a)for c,a in [(0xff74a5df,.43),(0xffcee8ff,.81),(0xffb1cfff,.68),(0xff82ace9,.45),(0xff749bda,.26)]],
   [.0,.39,.47,.61,1.]))
  v.c.drawPaint(paint)
  edge(d,v,412.,h,z,0xffccefff,6.,.54*u)

def sill(d,v):
 # From the first sliver the moon catches the inner bevel. The sill nose
 # is cast in relief, broad but never becomes a second horizontal horizon.
 w=391.+48.*SILL
 z=107.*SILL
 h=LEVEL+.079*z
 edge0=(386.,LEVEL,.0)
 edge1=(w-4.,h,z)
 edge2=(w,h+6.,z+3.)
 edge3=(w,h+28.,z+3.)
 edge4=(w-7.,h+33.,z-5.)
 edge5=(w-33.,h+32.,27.)
 edge6=(397.,h+51.,26.)
 base=mix(0xff2c4b87,0xff3c7293,PAINT)
 brim=mix(0xff537ab1,0xff73adb7,PAINT)
 top=mix(0xff345998,0xff6595b6,PAINT)
 low=0xff102044
 section(d,v,(392.,354.8,.0),(392.,h+49.,16.),0xff1f345c)
 for p,q,c in((edge6,edge5,base),(edge5,edge4,low),(edge4,edge3,0xff172d58),
               (edge3,edge2,base),(edge2,edge1,brim)):
  section(d,v,p,q,c)
 ledge=section(d,v,edge0,edge1,top)
 moon(d,v,ledge,z,h)
 edge(d,v,*edge6,0xff45649c,2.82)
 edge(d,v,*edge3,0xff4a70a8,2.42)
 edge(d,v,*edge2,mix(0xff91baf4,0xffc4e2ed,PAINT),3.66)

class Pin:
 """Keep all of the earlier skins, light and handles. Move just the white capsules behind the shutter."""
 def __init__(self,v):self.v=v
 def __getattr__(self,key):return getattr(self.v,key)
 def sq(self,x,y,w,h,*args,**kw):
  if abs(x)==roof.PIVOT and y in(-219.,218.)and (w,h) in ((19.,59.),(11.,51.)):return
  return self.v.sq(x,y,w,h,*args,**kw)
 def line(self,x,y,z,b,*args,**kw):
  if x==z and abs(x)==roof.PIVOT and (y,b) in ((-222.,-216.),(215.,221.)):return
  return self.v.line(x,y,z,b,*args,**kw)

def pivot(d,v):
 for side in (-1,1):
  with v.at():
   v.c.concat(d.matrix(w=roof.ZA))
   # The inner edge is seated in a mortise in the heel of the leaf.
   v.clip(347. if side>0 else -387.,-316.,40.,632.)
   for y in(-219.,218.):
    x=side*roof.PIVOT
    # Bore to the actual axis. The point of the barrel under the leaf
    # is hidden naturally by the lip as the shutter turns.
    rad=roof.THICK
    v.sq(x,y,2.*rad+2.,60.,N,5.)
    v.sq(x,y,2.*rad-2.,55.,0xff5e7bad,4.)
    v.sq(x+side*3.,y-1.,2.*rad-11.,50.,0xffa5bfe4,3.)
    v.line(x+side*4.,y-23.,x+side*4.,y+24.,0xffccdfef,2.7,.82)
    v.line(x-11.,y-4.,x+11.,y-4.,0xff355280,3.)
    v.line(x-11.,y+5.,x+11.,y+5.,0xff355280,3.)

def install():
 old=roof.Lens.frame
 if getattr(old,'_shore59',False):return
 def frame(self,v,i=2,sky=roof.panel_light):
  if i!=3 or sky is not None or not 132.996<=self.t<=136.449:
   return old(self,v,i,sky)
  with v.at(*xy(self.center),self.size,self.bank):
   bath(self,v)
   jamb(self,v)
   lintel(self,v)
   sill(self,v)
   pivot(self,v)
   art=Pin(v)
   for side in (-1,1):self.door(art,side,i)
 frame._shore59=True
 roof.Lens.frame=frame
