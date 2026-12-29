"""A shaft of light crossing the mail boat. Coordinates are referred to
the two photographic planes, then expressed in the moving ferry's axes.
Install as relay+crosswake+shoal6_cut for the two late photographs."""
from paper import *
import cut,passage as pt, seafold as sf, accordions as g, crosswake as cw
from lampboat import Board
from relay import tint,pool,ray,wavelet
HIT=192.65954
START,A,B=191.871,192.414,194.439
GILT=pt.GILT
FACETS={C:(0xffc8dcf2,0xffffedb7),L:(0xff79a7d1,0xffffd990),R:(0xfff2553e,0xffff8d42)}
def bearing(t):
 # The bearing of the projected mast relative to the lighthouse on the
 # foredeck sound's measured maximum. Only that knot is locked to sound.
 return sf.keys(t,((192.414,176.4,-45.),(HIT,157.686458,-96.),
                    (192.928,131.8,-96.),(193.21,102.7,-104.),(193.474,81.,-45.)))
def beacon(t):
 wt=g.right(t)
 eye=wt.O+104.*wt.normal
 scale=g.F/eye[2]
 return g.EYE+scale*complex(eye[0]+184.92,eye[1]-99.58),scale
def sweep(t):
 return S(t,A,192.601)*(1.-S(t,193.012,193.451))
def sector(v,t):
 a=sweep(t)
 if a<=.001:return
 with v.at(184.92,-99.58,1.,bearing(t)):
  p=sk.Paint(pm(WH))
  p.setShader(sk.GradientShader.MakeLinear([(0.,0.),(447.,.0)],
   [tint(GILT,.629*a),tint(GILT,.274*a),tint(P,.143*a),tint(P,.0)],
   [.0,.253,.664,1.]))
  v.c.drawPath(shape((3.,-3.1),(447.,-48.),(447.,48.),(3.,3.1),()),p)
  pool(v,0.,0.,45.,45.,GILT,.59*a)
  v.sq(0.,0.,12.,8.33,C,1.8,a)
def cabinlights():
 for row,n,x,y,d in ((0,8,-58.5,-44.,18.),(1,4,-16.2,-66.,14.)):
  for j in range(n):
   yield row,j,(x+j*(15.1 if not row else 15.5),y,d)
def dot(z,n):return z.real*n.real+z.imag*n.imag
def xy(z):return z.real,z.imag
def flash(t):return event(t,HIT-.207,.414)
class Mail(Board):
 def __init__(self,t,yaw,tilt):
  super().__init__(t,yaw,tilt)
  x,y,self.scale,_,_,roll=sf.rock(t)
  self.shift=complex(x,y)
  self.rotate=sf.turn(roll)*self.scale
  self.source,self.factor=beacon(t)
  self.along=sf.turn(bearing(t))
  self.normal=self.along*1j
  # Express the lighthouse beam in the ferry's own sloping picture plane.
  n=sf.turn(-roll)*self.normal
  axis=dot(self.source-self.shift,self.normal)/self.scale
  spread=self.spread(self.shift-61j*self.rotate)/self.scale
  self.line=[xy(n*(axis-spread)),xy(n*(axis+spread))]
  self.lit=sweep(t)
  self.night=S(t,192.425,192.832)*(1.-S(t,194.305,194.433))
  self.inks={}
  self.windows=[(r,j,p,self.signal(p))for r,j,p in cabinlights()]
 def world(self,p):return self.shift+self.rotate*complex(*self.pt(*p))
 def spread(self,q):
  d=dot(q-self.source,self.along)
  return max(3.,.1012*d+2.81*self.factor)
 def signal(self,p):
  # Keep lit windows lit. Leading edge hits the stern before the bow,
  # including the slight roll and changing projection of both decks.
  q=self.world(p)
  off=dot(q-self.source,self.normal)
  h=self.spread(q)
  return S(off,-1.21*h,.78*h) if self.t<193.321 else 1.
 def coat(self,v,path,c):
  if c not in self.inks:
   dusk,hit=FACETS[c]
   base=mix(c,dusk,self.night)
   p=sk.Paint(pm(base))
   if self.lit>.003:
    warm=mix(base,hit,self.lit)
    edge=mix(base,warm,.62)
    p.setShader(sk.GradientShader.MakeLinear(self.line,
        [base,edge,warm,edge,base],[.0,.145,.5,.855,1.]))
   self.inks[c]=p
  v.c.drawPath(path,self.inks[c])
 def skin(self,v,pts,c,stroke=0.):
  if c not in FACETS:return super().skin(v,pts,c,stroke)
  p=polygon([self.pt(*a)for a in pts])
  p.close()
  self.coat(v,p,c)
  if stroke:v.path(p,N,stroke)
 def stripe(self,v,a,b,c):
  rim,base=super().stripe(v,a,b,0 if c in FACETS else c)
  if c in FACETS:
   p=polygon([*rim,*base[::-1]])
   p.close()
   self.coat(v,p,c)
  return rim,base
 def cabin(self,v):
  self.box(v,-69.,58.,-56.,-31.,18.)
  self.stack(v)
  self.box(v,-31.,44.,-78.,-56.,14.)
  for row,d,y in [(0,18.,-44.),(1,14.,-66.)]:
   with v.at():
    v.c.concat(self.plane(d))
    for r,j,(xx,yy,zz),k in self.windows:
     if r!=row:continue
     v.sq(xx,yy,10.6,11.6,N,2.4)
     if k>.002:v.sq(xx,yy,8.3,8.95,mix(N,P,k),1.59)
    x0,x1=(-71.4,61.) if not row else (-35.4,49.)
    v.sq((x0+x1)*.5,y-11.6,x1-x0,3.8,N,1.7)
def contact(v,t,b,z):
 # At reduced speed there is no cresting foam, but water still passes
 # the stem. A thin pair of wavelets follows the very same moving keel.
 a=S(t,193.004,193.405)*(1.-S(t,194.304,194.432))
 if a<=.001:return
 u=t-193.04
 for d,w0,w1,start,end,edge,col,strength in [
       (1.,-42.,-149.,.98,3.32,2.23,0xff9dccf7,.62),
       (2.,-32.,-108.,4.4,10.1,2.36,0xffbde4ff,.43),
       (4.,26.,88.,1.37,-2.4,2.15,0xff93ccfb,.77),
       (5.,-4.,77.,2.88,1.35,1.9,0xffc0e4ff,.44)]:
  left=b.world((w0,0.,.0)).real
  right=b.world((w1,0.,.0)).real
  edge_pts=[]
  for j in range(24):
   r=j/23.
   x=lerp(left,right,r)
   ph=9.71*r+5.63*u+2.1*d
   y=sf.surface(x,t)+z*(lerp(start,end,r)+.826*sin(ph)+.82*r*cos(1.27*ph))
   width=a*z*edge*sin(pi*r)**.6*(.68+.308*cos(ph*1.12))
   edge_pts.append((x,y,width))
  v.poly([(x,y-w)for x,y,w in edge_pts]+[(x,y+w)for x,y,w in edge_pts[::-1]],
          col,0.,a*strength,True)
def reflection(v,t,boat,z):
 for r,j,base,k in boat.windows:
  if k<=.01:continue
  q=boat.world(base)
  sx=q.real
  u=sf.surface(sx,t)
  m=S(t,192.53,192.663)*(1.-S(t,194.278,194.433))
  for i in range(3):
   theta=.77*j+1.69*i-6.176*(t-192.)
   old_m=sx+(i+.8)*z*1.848*cos(theta+.64*r)
   old_y=u+.533*(u-q.imag)+z*(3.84*i+1.02*cos(theta))
   old_w=z*(6.74+2.11*cos(theta))
   old_a=.84*(.79+.21*cos(theta+.2*i))*(1.-.18*i)
   # A few interrupted horizontal strokes instead of a grid of
   # miniature window shapes. Displacement is shared across the row.
   ph=1.312*(sx-1470.)/36.+2.313*i+5.711*(t-192.897)+1.33*r
   flicker=.973*cos(3.69*j+1.75*r-5.13*(t-193.)+i*1.32)
   x=sx+z*((1.66+1.45*i)*cos(ph)+3.7*flicker)
   y=u+.447*(u-q.imag)+z*(5.316*i+1.61*sin(ph)+1.87*flicker)
   length=(11.36+3.94*flicker)*(1.+.11*i)
   amp=(.72+.215*cos(ph*.684))*(.933-.203*i)*(.89+.11*flicker)
   wavelet(v,lerp(old_m,x,m),lerp(old_y,y,m),lerp(old_w,z*length,m),
        z*lerp(4.6,3.23+.47*sin(ph),m),GILT,k*lerp(old_a,amp,m))
  pool(v,sx,u+lerp(.565,.468,m)*(u-q.imag),z*lerp(13.,16.,m),16.*z,P,.224*k)
 contact(v,t,boat,z)
def mirror(v,t,boat,x,y,z,angle):
 with v.at():
  v.clipshape(cw.waterclip(t))
  for j,(dy,w,h,shift,col) in enumerate(((4.,83.,8.,-4.,0xff11264d),(9.,67.,5.,3.,0xff687dbc),
        (13.,58.,4.8,6.,R),(17.,52.,5.8,1.,C),(21.,49.,4.,-4.,0xff162f68))):
   l=boat.world((shift-w,-dy,11.)).real
   r=boat.world((shift+w,-dy,11.)).real
   if r<=l:continue
   tube=[]
   for i in range(19):
    f=i/18.
    u=lerp(l,r,f)
    phase=1.24*(u-x)/24.-(t-192.)*6.35+.37*j
    u+=5.*z*sin(phase+.21*j)
    line=sf.surface(u,t)+z*(dy+1.62*cos(phase)+.75*sin(phase*1.79+j))
    tube.append((u,line,h*z*(.73+.27*cos(phase+1.1*j))*sin(pi*f)**.45))
   v.poly([(a,b+c*.5)for a,b,c in tube]+[(a,b-c*.5)for a,b,c in tube[::-1]],col,
          0.,.37 if j==2 else .42 if j==0 else .24,True)
  reflection(v,t,boat,z)
  # One more, much quieter reflection below the lamp. Break it into
  # horizontal flecks along the same rolling wave as the windows.
  m=boat.world((24.,-123.,0.))
  u=sf.surface(m.real,t)
  base=u+.462*(u-m.imag)
  k=(flash(t)*.61+.144*S(t,192.521,192.733))*(1.-S(t,194.278,194.431))
  pool(v,m.real,base,z*19.,z*21.,P,.37*k)
  for i in range(5):
   a=1.79*i-(t-192.57)*6.33
   dx=sin(a)*z*(1.8+1.03*i)
   dy=(i-2)*4.54*z+2.15*z*cos(a+.67)
   wavelet(v,m.real+dx,base+dy,z*(12.61+3.75*cos(a)),z*3.47,
           C if i==2 else GILT,k*(1.-.154*abs(i-2)))
class OnWater:
 """Pass through the existing geometric ribbon and paper cutouts unchanged.
    Only the two solid blue strokes take on the water near either bank."""
 def __init__(self,v,t):
  self.v=v
  left,right=g.left(t),g.right(t)
  # Portals move while unfolding. The blend endpoints follow the projected
  # faces. There is an unlit reserve at each bank for a continuous colour.
  l,r=left.x+left.size*231.,right.x-right.size*222.
  curve=sf.bridge(t)
  k=S(curve,.055,.69)*S(t,191.871,192.221)
  def shore(o,c,px):
   pos=sat(((sf.surface(px,t)-o.y)/max(.1,o.size)+22.)/265.)
   return mix(U,mix(*c,S(pos,.296,1.104)),k)
  a=shore(left,(0xff4579dc,0xff3155ab),l)
  z=shore(right,(0xff243f79,0xff172a52),r)
  self.gradient=sk.GradientShader.MakeLinear([(l,0.),(r,0.)],
      [a,mix(U,0xff436ec5,k),mix(U,0xff2c5199,k),z],[.0,.326,.698,1.])
 def __getattr__(self,k):return getattr(self.v,k)
 def poly(self,points,c,sw=0.,a=1.,close=False):
  if c!=U:return self.v.poly(points,c,sw,a,close)
  path=polygon(points)
  if close:path.close()
  p=sk.Paint(paint(U,sw))
  p.setShader(self.gradient)
  self.v.c.drawPath(path,p)

class Moon:
 """As the mast passes through the moon road, pull only the immediately
 adjacent glints down. The rest of the moving water remains untouched."""
 def __init__(self,v,t):
  self.v=v
  o=g.right(t)
  x,y,z,yaw,pitch,roll=sf.rock(t)
  mast=complex(*Board(t,yaw,pitch).pt(24.,-123.,0.))
  q=complex(x,y)+z*sf.turn(roll)*mast
  self.origin=(q-complex(o.x,o.y))/o.size
  self.level=S(t,192.647,192.772)*(1.-S(t,193.081,193.288))
 def __getattr__(self,k):return getattr(self.v,k)
 def reduce(self,x,y,r):
  d=self.origin-complex(x,y)
  h=complex(max(0.,abs(d.real)-r),d.imag*1.45)
  return 1.-.872*self.level*(1.-S(abs(h),7.,41.))
 def oval(self,x,y,w,h,c,a=1.,sw=0.):
  self.v.oval(x,y,w,h,c,a*self.reduce(x,y,.456*w),sw)
 def star(self,x,y,r,c,a,*arg):
  g=self.reduce(x,y,.23*r)
  self.v.star(x,y,r*sqrt(g),c,a*g,*arg)
def install():
 # The same ferry appears in other photos and at the start of the film.
 # Swap only these cards' lighting during their own exposures.
 if getattr(cut,'_shoal6_cut',False):return
 before=cut.draw
 def render(v):
  if not START<=v.t<B:return before(v)
  old=cw.Board,cw.echo,cw.ray,pt.lightbeam,sf.ribbon,pt.orig.glint
  def tip(p,x,y,r,a,slant):
   ray(p,x,y,14.51*flash(v.t),a,slant)
  try:
   if v.t>=A:
    cw.Board,cw.echo,cw.ray,pt.lightbeam=Mail,mirror,tip,sector
   if v.t<192.987:
    sf.ribbon=lambda v,t:old[4](OnWater(v,t),t)
   if 192.647<v.t<193.288:
    pt.orig.glint=lambda v,t,cx,j:old[5](Moon(v,t)if j else v,t,cx,j)
   return before(v)
  finally:cw.Board,cw.echo,cw.ray,pt.lightbeam,sf.ribbon,pt.orig.glint=old
 cut.draw=render
 cut._shoal6_cut=True
