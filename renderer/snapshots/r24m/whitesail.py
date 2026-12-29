"""A single sailor blouse. Shoulder seams, arms and sleeve openings share
the same moving sockets. The dark crescent belongs behind the upper arm."""
from kindwind import *
from handlight import wet,pairwise,direction,dot,SKIN,INK
from palmrim import Eased
import endface as portrait
CLOTH=0xffffefdb
WHITE=0xfffff4e4
NAVY=0xff172746
CORAL=0xfffc533a
A=pairwise
def pencil(v,p,q,r,h=2.9,col=INK):
 # Tapered brush line. q is its controlling tangent point.
 u=1.j*direction(r-p)*h
 x=lerp(p,q,.711)
 y=lerp(r,q,.71)
 v.curve([xy(p),A(x+.07*u,y+u,r),A(y-u,x-.07*u,p)],col)
def angle(p,q,r,w=1.):
 d=direction(q-p);e=direction(r-q)
 return q-w*d,q+w*e
class Frame:
 def __init__(self,g):
  self.g=g
  self.stage=g.open
  self.b=g.breath
  self.rib=g.rib
 def __call__(self,x,y,z=52.):
  return camera(self.rib(inverse(x,y,z)))
 def anchor(self,x,y,z=74.):
  w=S(y,810.,611.)
  return self(x+(.4*self.b-1.4*self.g.hold)*w,
   y-(4.3*self.b+6.1*self.stage)*w,z+6.8*self.b)
class Sleeve:
 def __init__(self,a):
  self.a=a
  g=a.g
  self.F=F=Frame(g)
  s=a.s
  root=self.root=camera(a.root)
  end=self.end=camera(a.elbow)
  self.arm=a
  self.limb=Eased(a)
  u=self.u=direction(end-root)
  n=self.n=-1.j*s*u
  h=abs(end-root)
  self.arch=h
  air0=air(g.t)
  t=a.t
  r=self.r=a.open
  w=self.wind=air0[0]-.36
  self.k=k=S(r,.0,.896)
  flutter=2.97*w+1.78*sin(6.6*g.t+1.23*s)
  # Cylinder rolled about the humerus. The hem is a flattened ellipse
  # perpendicular to the arm in space. Weight pulls the bottom down.
  self.radius=radius=86.91-6.71*(1.-k)+2.17*w
  center=lerp(root,end,.598-.011*k)+1.j*(5.83+3.73*k+flutter)
  self.center=center
  self.n2=n2=unit_complex(n-.079*u+.037*u*k)
  self.u2=u2=n2*1.j*s
  self.radius2=d=9.72+15.04*abs(a.upper[2])+.076*radius+4.18*r
  self.top=top=center+n2*radius
  self.bottom=bottom=center-n2*radius
  self.near=near=A(top-u2*d*1.33333,bottom-u2*d*1.33333,bottom)
  self.far=far=A(bottom+u2*d*1.33333,top+u2*d*1.33333,top)
  # Anchor both outer edges under the same back collar.
  self.mount=b=F(s*(143.+4.7*k),483.21-12.27*k-3.68*self.breath(),31.)
  reach=abs(top-b)
  p1=b+direction(s+.03j+.206j*r)*(.529*reach)
  p2=top-u*(.358*reach)+n*6.
  self.arc=arc=A(p1,p2,top)
  self.join=j=F(146.*s,616.+24.*r-5.6*g.breath,19.)
  q=abs(j-bottom)
  self.fold=fold=A(bottom-u*.341*q+.0*n,j+u*.49*q+15.6j,j)
  self.round=shape(xy(top),near,far,())
  self.skin=shape(xy(b),arc,near,fold,xy(F(120.*s,569.,30.)),())
 def breath(self):return self.a.g.breath
 def under(self,v):
  v.path(self.round,NAVY)
  v.path(self.round,INK,2.68)
  self.limb.near(v)
  # A narrow, warm half-tone turns under the cuff only where the
  # upper arm is exposed. It disappears behind the crossing forearm.
  a=S(self.r,.454,.891)
  if a:
   with v.at():
    v.clipshape(self.limb.full)
    d=12.91*self.u2-2.3*self.n2
    outline=shape(xy(self.top+d),
      A(self.top+d-self.u2*(self.radius2*1.11),
        self.bottom+d-self.u2*(self.radius2*.68),self.bottom+d),
       xy(self.bottom-self.u2*87.),xy(self.top-self.u2*87.),())
    v.path(outline,0xffffd9bf,.0,.781*a)
 def sleeve(self,v):
  s=self.a.s;u=self.u;n=self.n;r=self.r
  F=self.F;g=F.g
  b,j=self.mount,self.join
  top,bot=self.top,self.bottom
  d=self.radius2
  v.path(self.skin,CLOTH)
  v.path(shape(xy(b),self.arc,self.near,self.fold),INK,3.06)
  with v.at():
   v.clipshape(self.skin)
   # The folded edge rides over the volume of the sleeve.
   hem=lerp(51.,45.33,r)
   a0=top-u*(hem-9.)+14.*n
   a1=bot-u*(hem+1.)-9.*n
   v.curve([xy(a0),A(a0-u*(d*1.35+2.4),a1-u*(d*1.51+7.4),a1)],INK,2.64)
   # Folds pull towards the armpit on extension, closed at first.
   q=F(s*182.5,502.-3.12*r,29.)
   p1=j+u*6.+n*1.4
   # One shared point at the underarm, one crease from the deltoid
   # and a shorter fold opening out towards the cuff.
   y=lerp(F(232.*s,547.,43.),lerp(top,b,.478)+n*(-57.+7.*r),.943*r)
   m=lerp(q,p1,.677)+s*(7.41-3.13*r)
   pencil(v,q,m,p1,4.57)
   pencil(v,y,lerp(y,p1,.557)+17.*s+7.j,p1,5.44)
   edge=lerp(j,bot,.467)
   pencil(v,j+u*7.,lerp(j,edge,.32)+n*7.32,edge,2.08+2.23*r)
 def front(self,v):
  # Bring the forearm in front of the sleeve and the scarf. Keep the
  # seam at the elbow inside the previous silhouette.
  e=self.end
  w=camera(self.a.wrist)
  u=direction(w-e)
  k=1.j*u
  x=e+u*45.
  a=x+690.*k
  with v.at():
   v.clipshape(polygon([xy(z)for z in (a,a+782.*u,a+782.*u-1380.*k,a-1380.*k)]))
   v.path(self.limb.front,SKIN)
   with v.at():
    v.clipshape(self.limb.front)
    self.limb.ink(v)
   v.path(self.limb.front,INK,3.06)

def unit_complex(z):return z/max(.00001,abs(z))
def skirt(v,f):
 # A small roll of the hips gives the front folds a shallower fan
 # than the folds on the windward side. All begin at the same seam.
 t=f.g.t
 power=air(t)
 a,b,c=power[2:5]-.351
 p=f(-19.,827.,34.)
 l=f.stage
 wind=9.*b+19.*c
 sway=7.*(f.b-.37)+wind
 with v.at(*xy(p),1.,-.41-.67*l):
  seam=shape((-130.,5.),(-236.,147.,-249.+sway,197.,-349.+wind,440.),
       (377.+4.*sway,455.),(258.+1.62*sway,174.,205.,71.,131.,6.),())
  v.path(seam,NAVY)
  with v.at():
   v.clipshape(seam)
   for j,(x,d,span,w,ht) in enumerate([(-123.,-116.,62.,8.,28.),(-91.,-77.,44.,17.,36.),
     (-46.,-30.,26.,10.,31.),(-11.,17.,19.,4.,73.),(37.,71.,17.,18.,31.),
     (86.,151.,26.,8.3,45.),(117.,212.,35.,12.,30.)]):
    k=1.-j*.087
    y=ht+3.6*(a+.19)*j
    dx=d+1.6*sway+5.*sin(1.1*j+.83*t)
    # The white facets grow from a point and taper differently. They
    # neither run parallel nor change in lockstep with the loose tie.
    h=190.-y
    r=d*.556
    end=x+dx
    start=x+(y-31.)*.0051*d
    r1=x+r*.47-5.3*k+2.*a
    r2=x+.69*dx+4.*wind*.17
    v.curve([(start,y),(r1,y+h*.61,r2,219.,end,339.),
             (end+w*2.6,339.),(r2+w*1.68,231.,r1+2.+.19*w,y+h*.573,start,y)],WHITE)
  v.curve([(-139.,2.),(-130.,32.),(-68.,38.,69.,38.,131.,32.),(139.,.0,)],NAVY)
  v.curve([(-133.,29.),(-69.,35.,64.,36.,134.,29.)],WHITE,2.)
def shirt(v,f):
 # The folds do not travel across the waist seam.
 b=f.g.breath
 r=f.stage
 t=f.g.t
 sway=air(t)[1]-.27
 def p(x,y):
  return f(x+2.1*sway*S(y,565.,758.),y-3.1*b*S(y,781.,644.),37.)
 def h(x,y):return xy(p(x,y))
 def path(l):
  return shape(*[tuple(c for j in range(0,len(u),2) for c in h(*u[j:j+2]))for u in l])
 skirt(v,f)
 blouse=path([(-180.,511.),(-92.,511.,86.,521.,173.,514.),
   (163.,584.,156.+4.*r,678.,149.,733.),(147.,780.,160.,797.,145.,816.),
   (133.,833.,112.,828.,103.,832.),(32.,836.,-54.,836.,-143.,832.),
   (-179.,838.,-196.,823.,-190.,801.),(-181.,772.,-180.,741.,-184.,695.),
   (-179.,621.,-197.,533.,-189.,492.),()])
 v.path(blouse,CLOTH);v.path(blouse,INK,3.21)
 with v.at():
  v.clipshape(blouse)
  for pts in [
   [(-181.,801.),(-141.,749.,-124.,715.,-92.,638.+34.*r),(-121.,738.,-137.,758.,-181.,801.)],
   [(-146.,805.),(-179.,816.,-172.,835.,-138.,836.),(-151.,818.,-169.,837.,-146.,805.)],
   [(-122.,834.),(-89.,805.,-86.,805.,-48.,781.),(-69.,803.,-81.,805.,-97.,826.),(-42.,825.),(-69.,832.,-91.,832.,-122.,834.)],
   [(24.,795.),(54.,788.,80.,758.,92.,728.),(73.,757.,63.,762.,24.,795.)],
   [(39.,824.),(94.,806.,101.,810.,117.,830.),(107.,819.,92.,818.,39.,824.)],
   [(110.,804.),(160.,740.,153.,693.,136.,642.),(146.,709.,147.,728.,110.,804.)],
   [(-54.,823.),(-38.,806.,-24.,792.,-18.,780.),(-21.,795.,-32.,810.,-54.,823.)],
   [(-190.,789.),(-181.,730.,-155.,680.,-154.,614.),(-172.,692.,-191.,733.,-190.,789.)]]:
   v.path(path(pts),NAVY)
