"""Sun, rope and four simulated pieces of cotton, all in one moving camera."""
from hn_tint import *
import clothesline as cloth, sunthrough as noon
from indicate import turn,xy,keys
from cut import shots
from hn_heat import shot

@lru_cache(2)
def topology(h,w):
 idx=[]
 for j in range(h-1):
  for i in range(w-1):
   n=i+j*w
   idx.extend((n,n+1,n+w,n+w,n+1,n+w+1))
 return idx

def paint_fabric(v,node,xyz,sun,r,angle):
 # Transmitted light fades with distance to the projected disc. A cool fill
 # reaches only the material turned away from it. Sample the true mesh normal.
 h,w=node.shape[:2]
 sx,sy=xy(sun)
 dx,dy=sx-node[:,:,0],sy-node[:,:,1]
 n=np.cross(np.gradient(xyz,axis=1),np.gradient(xyz,axis=0))
 n/=np.linalg.norm(n,axis=2)[...,None]
 lx,ly=dx/1160.+.25,dy/1050.-.235
 cosine=(n[:,:,0]*lx+n[:,:,1]*ly+.923*n[:,:,2])/np.sqrt(.923**2+lx**2+ly**2)
 dist=np.hypot(dx,dy)
 warm=np.clip((r+62.-dist)/127.,0.,1.)
 warm=(.816*warm*warm*(3-2*warm)+.184*np.exp(-((dist/r)**2)*.382))
 cool=np.clip((.84-cosine)*.378+.058,0.,.386)*(1.-.941*warm)
 red=255.-82.*cool
 green=248.-25.*cool-14.*warm
 blue=234.+26.*cool-57.*warm
 rgb=np.uint32(np.rint(np.stack((red,green,blue),axis=0)))
 colours=0xff000000+(rgb[0]<<16)+(rgb[1]<<8)+rgb[2]
 # Extend the mesh beyond its antialiased spline clip. No triangle edges
 # should show, including at the corners when a bottom hem turns.
 verts=node.copy()
 verts[:,0]+=(node[:,0]-node[:,1])*.225
 verts[:,-1]+=(node[:,-1]-node[:,-2])*.225
 verts[0]+=(node[0]-node[1])*.222
 verts[-1]+=(node[-1]-node[-2])*.222
 mesh=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,
      [tuple(r) for r in verts.reshape(-1,2)],None,colours.ravel().tolist(),topology(h,w))
 v.c.drawVertices(mesh,pm(WH))

def row(node,k):
 i=min(len(node)-2,max(0,int(k)))
 return node[i]+(node[i+1]-node[i])*(k-i)

def seam(v,n,j,w,c,a):
 h=row(n,j)
 v.path(cloth.contour([h[0],h]),c,w,a)

def taper(v,n,from_x,to_x,start,stop,bow,w,col,a):
 # Each fold is a sliver of the same cloth, ending in the nearest tension
 # point instead of passing through the printed letter.
 ys=np.linspace(start,stop,10)
 u=np.linspace(.0,1.,10)
 def line(x):
  return np.asarray([row(row(n,j),i) for i,j in zip(x,ys)])
 x=from_x+(to_x-from_x)*u+bow*np.sin(pi*u)
 y=x+w*np.sin(pi*u)**.88*(1.-.313*u)
 left,right=line(x),line(y)[::-1]
 v.path(cloth.contour([left[0],left,right],True),col,.0,a)

def tuck(v,n,xyz,sun,r):
 # Long top folds cast from the gripped corners. At the bottom the turn
 # of each edge follows the wind-swept lower half of the simulated cloth.
 for peg,d in ((2,1.),(10,-1.)):
  z=complex(*n[0,peg])
  light=S(abs(z-sun)/r,1.89,.48)
  facing=xyz[12,peg,2]-xyz[12,6,2]
  fold=S(d*facing,-46.,64.)
  c=mix(0xff91afd4,0xffdc7b49,light)
  offset=.17-.42*fold+.174*sin(z.real*.026)
  taper(v,n,peg-.08*d,peg+.75*d,.0,3.702+1.95*fold+cos(z.real*.043),offset,.848*d,c,.137+.11*fold)
  taper(v,n,peg+.13*d,peg-.932*d,.36,5.06+1.92*fold,.187*d,-.49*d,WH,.572)
  taper(v,n,peg-1.218*d,peg-1.87*d,15.961,9.64-.74*fold,-offset,.81*d,c,.13+.138*fold)
  taper(v,n,peg-.315*d,peg+.896*d,15.95,11.57-1.62*fold,.235*d,.72*d,WH,.35+.21*fold)
  # A folded lateral edge cools as it turns away.
  side=n[:,0 if peg==2 else -1]
  j=n[:,1 if peg==2 else -2]
  edge=side+.196*(j-side)
  v.path(cloth.contour([side[0],side,edge[::-1]],True),c,.0,.16)
 warm=S(abs(sun-complex(*n[-1,6]))/r,1.81,.79)
 seam(v,n,14.77,7.42,mix(0xffaad1ea,0xffdf9349,warm),.69)
 seam(v,n,15.136,2.5,mix(0xff87b7da,0xffdc9049,warm),.82)
 seam(v,n,15.924,4.,WH,.77)
 seam(v,n,.528,3.1,0xffafcbe4,.432)

def peg_frame(n,ix,sun,r):
 z=complex(*n[0,ix])
 axis=complex(*(n[0,ix+1]-n[0,ix-1]))
 tilt=degrees(atan2(axis.imag,axis.real))
 spread=(4.5 if ix==2 else -4.5)
 return z,tilt+spread,S(abs(z-sun)/r,1.85,.693)

def grip_shadow(v,n,sun,r):
 for ix in (2,10):
  z,a,h=peg_frame(n,ix,sun,r)
  with v.at(*xy(z),1.,a):
   offset=14.*(z.real-sun.real)/1201.-7.
   p=shape((-13.,.0),(9.,.0),(11.+offset,45.),(8.+offset,49.),(-11.+offset,49.),())
   wash(v,(.0,.0),(offset,48.),[op(0xff6e5a60,.244),op(0xffba6a46,.063)],None,p)

def pins(v,node,sun,r):
 for j in (2,10):
  z,a,h=peg_frame(node,j,sun,r)
  with v.at(*xy(z),1.,a):
   # Two arms above the spring, a narrow mouth wrapped around the rope.
   jaw=shape((-14.,-39.),(-14.,-43.,-10.,-43.),(-5.7,-43.),(-4.,-43.,-3.9,-41.),
      (.0,-24.),(3.9,-41.),(4.,-43.,5.7,-43.),(10.,-43.),(14.,-43.,14.,-39.),
      (11.,-15.),(11.,21.),(10.,29.,6.,31.),(2.1,31.),(.0,18.),(-2.1,31.),
      (-6.,31.),(-10.,29.,-11.,21.),(-11.,-15.),())
   v.path(jaw,mix(0xffd34132,0xffe55035,h),3.62)
   v.path(jaw,R)
   v.curve([(-11.,-39.),(-8.5,-39.),(-5.,-21.),(-6.,18.),(-8.,26.),(-9.,-17.),()],0xffbf392d,0.,.78)
   v.curve([(7.,-40.),(12.,-40.),(8.,-18.),(8.,19.),(6.,25.),(5.,-16.),()],0xffffbe83,0.,.92)
   v.dot(.0,-8.2,7.1,N)
   v.dot(.0,-8.2,4.26,C)
   v.dot(.0,-8.2,1.89,R_ON_SKY)
   v.curve([(-1.9,28.),(.0,9.),(2.,28.),()],0xffb83525)

def sheet(v,n,xyz,i,letter,k,sun,r,angle):
 boundary=cloth.contour([n[0,0],n[0],n[:,-1],n[-1,::-1],n[::-1,0]],True)
 with v.at():
  v.clipshape(boundary)
  paint_fabric(v,n,xyz,sun,r,angle)
  tuck(v,n,xyz,sun,r)
  grip_shadow(v,n,sun,r)
 # Keep the art department's print scale, weight, angle and cue timings.
 x,y=.62*n[8,6]+.38*n[9,6]
 dx=(n[8,10]-n[8,2])/224
 dy=(n[12,6]-n[4,6])/233.5
 a=atan2(dx[1],dx[0]);b=atan2(-dy[0],dy[1])
 h=.74*a+.26*b
 sx=.69+.31*max(.78,min(1.1,hypot(*dx)))
 sy=.73+.27*max(.78,min(1.1,hypot(*dy)))
 with v.at(x,y,sx,degrees(h),sy):
  v.c.skew(.29*(a-b),0)
  v.char(letter,0,0,162*k,N if i<2 else R,'m900',k)

def jib(t):
 # Ease under the line. The first sheet must remain readable until the fourth
 # ink is full. Give the last sheet time to clear the incoming sun.
 t-=.052
 p=keys(t,((76.296,.0,.0),(76.47,29.,355.),(76.61,104.,739.),
     (76.68,167.,1044.),(76.75,251.,1354.),(76.83,375.,1681.),
     (76.92,529.,1695.),(77.03,689.,1152.),(77.271,862.,.0)))
 q=S(t,76.381,77.273)
 return 1512.+47.*q,415.-p,11.51*4.*q*(1.-q)


def gust(t):
 # One draft lifts the second sheet away from the viewer, along the axis
 # of the line. The far end travels to the right last. Keeping both pins
 # fixed lets us see the full row before the next word clears the hem.
 # Ease the last 52 simulation steps across the full outgoing move.
 sample=keys(t,((76.046,1.015,1.),(76.506,1.449,.839),
                (76.842,1.706,.674),(77.105,1.864,.522))) if t>76.046 else t-noon.ORIGIN
 nodes,xyz=cloth.coords(sample)
 if t<=76.486:return nodes,xyz
 for i,(start,end,angle) in enumerate(((76.526,76.936,-1.86),(76.486,76.861,34.7),
                                    (76.539,76.949,7.7),(76.588,77.022,-8.3))):
  a=radians(angle*S(t,start,end))
  if abs(a)<.00001:continue
  m=xyz[i]
  pivot=m[0].copy()
  axis=pivot[10]-pivot[2]
  axis/=np.linalg.norm(axis)
  off=m-pivot
  m[:]=pivot+off*cos(a)+np.cross(axis,off)*sin(a)+(off@axis)[...,None]*axis*(1.-cos(a))
 c=np.array([960.,540.])
 return (xyz[...,:2]-c)*2070/(2070+xyz[...,2,None])+c,xyz

def air(v,t):
 x,y,a=jib(t)
 if y< -411.:return
 pivot=1512.+415.j
 sx,sy,r=noon.sky(t)
 light=pivot+(complex(sx,sy)-complex(x,y))*turn(-a)
 with v.at(x,y,1.,a):
  v.c.translate(-1512.,-415.)
  n,xyz=gust(t)
  for i,(letter,start) in enumerate(zip(*Q['sheet'])):
   k=arrive(v.t,start-(.21 if i<3 else .251),.36)
   sheet(v,n[i],xyz[i],i,letter,k,light,r,a)
  v.curve([(-100,120),(861,507,2048,78)],N,5.34)
  for i in range(4):pins(v,n[i],light,r)

def light(v,sample=3):
 t=v.t
 if not (74.594<=t<77.473):return _old_light(v,sample)
 shot(v,t)
 air(v,t)

_linen=next(shot for shot in shots if shot.name=='linen')
_old_linen=_linen.fn
_old_light=noon.light
def linen(v,u,d,p):
 if 74.594<=v.t<77.473:return light(v)
 return _old_linen(v,u,d,p)
def install():
 _linen.fn=linen
 noon.light=light
