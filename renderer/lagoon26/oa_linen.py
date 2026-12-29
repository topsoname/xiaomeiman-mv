"""A surface pass on the billowing hem. Light is evaluated in warp/weft
coordinates and projected with the same points as the printed stitches.
"""
from paper import *
from oa_dawn import pose
from oa_breach import pump
import canvasail as cloth,linen,daytide
COLD=0xff86bfea
CANDLE=0xffffcf68
def ramp(x,a,b):
 f=np.clip((x-a)/(b-a),0.,1.)
 return f*f*(3.-2.*f)
@lru_cache(12)
def warp(x0,x1,n,m):
 f,k=np.meshgrid(np.linspace(x0,x1,n),np.linspace(-1.,1.,m))
 index=np.arange(m*n).reshape(m,n)[:-1,:-1].ravel()
 tri=(index[:,None]+np.array([0,1,n,n,1,n+1])).ravel().tolist()
 return f,k,tri
def shade(v,P,col,indices):
 pts=P.reshape(-1,2)
 vertices=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,list(map(tuple,pts)),None,
                               col.astype(np.uint32).ravel().tolist(),indices)
 v.c.drawVertices(vertices,pm(WH))
def tonemap(cool,warm,shimmer,strength):
 # Color glazes in one shared mesh, with no overlapping transparent
 # polygons along a diagonal seam. Thin areas transmit more sunlight.
 c=np.clip(cool*strength,0.,.82)
 h=np.clip(warm*strength,.0,.8)
 g=np.clip(shimmer*strength,.0,.96)
 a=np.maximum(np.maximum(c+h+g,.0001),.001)
 w=(np.minimum(1.,a)*255.+.5).astype(np.uint32)<<24
 for i in (16,8,0):
  px=(c*((COLD>>i)&255)+h*((CANDLE>>i)&255)+g*255.)/a
  w|=np.clip(np.rint(px),0,255).astype(np.uint32)<<i
 return w
def lit(v,a,k):
 if k<.002:return
 # Across the full silk use the actual tangent of the original 3D
 # developable strip. Its travelling crest controls the large highlight.
 b=a.a.base if isinstance(a,cloth.Patch) else a
 f,z,idx=warp(.0,1.,113,33)
 p=a.map(f,z)
 u=(f-.5)*b.W*b.ca+.5*b.H*z*b.sa
 dv=b.base[1]-b.base[0]
 theta=np.interp(u,b.base[:-1]+.5*dv,b.psi)
 shadow=np.gradient(theta,u[0],axis=1)*143.93
 raw=np.stack([b.ca*np.sin(theta),b.sa*np.sin(theta),-np.cos(theta)],axis=-1)
 normal=raw@b.pose.T
 sun=normal@np.array([.748,-.053,-.66])
 cool=.199*ramp(sun,.39,-.26)+.059*ramp(sun,.174,.113)
 hot=.138*ramp(sun,.783,.996)+.062*ramp(sun,.889,.963)
 cool+=.084*ramp(shadow,-.007,-.055)
 white=.463*ramp(shadow,.023,.092)*ramp(sun,.02,.96)
 # Gold transmitted through the fabric comes from the source in the
 # reflected water. Occlusion across the fold moves independently.
 h=pose(v.t)
 X=p[...,0]-h.beam+.256*(p[...,1]-474.)
 sunlit=np.exp(-(X/334.)**2-((p[...,1]-494.)/492.)**2)
 key=(.88+.21*pump(v.t,156.316,157.211,157.568))*sunlit
 hot+=key*(.202+.222*ramp(sun,.245,.936))
 cool*=1.-.893*key
 white*=1.-.721*key
 # Keep the middle exposing clean ivory behind the four characters.
 protect=.68+.32*ramp(abs(z),.124,.81)
 edge=np.minimum(np.minimum(f,1.-f)*2.06,.51*(1.-abs(z)))
 roll=ramp(edge,.007,.047)
 cool*=roll*protect
 hot*=roll*protect
 white+=.379*ramp(edge,.04,.001)
 fog=tonemap(cool,hot,white,k)
 with v.at():
  v.clipshape(polygon(linen.Bolt.edges(a)))
  shade(v,p,fog,idx)
def crease(v,p,k):
 # Keep the same transmitted illumination over the three turns. An
 # exposed face receives the lamp, a folded layer gets its cool back.
 a=p.a
 u=a.u
 j=p.face
 early=u<-.172
 if not early and j==2:k*=1.-S(a.d,.262,.527)
 if k<.001:return
 L,H=cloth.LIP,cloth.SIDE
 f0,f1=(0.,1.) if early else ((0.,L),(L,H),(H,1.),(H,1.),(H,1.))[j]
 f,z,idx=warp(f0,f1,57 if early else 27,19)
 point=p.map(f,z)
 E=np.eye(3)
 panel=E if early else (a.B@a.A,a.B,a.C,E,E)[j]
 normal=(a.view@panel)[:,2]
 cosine=abs(normal[2])
 rel=np.exp(-((point[...,0]-1394.+.256*(point[...,1]-474.))/334.)**2-((point[...,1]-494.)/492.)**2)
 thin=1.-.54*ramp(normal[2],.147,-.373)
 hot=(.269+.139*(1.-cosine))*rel*thin
 cool=(.032+.273*(1.-cosine)**1.41)*(1.-.914*rel)
 stitch=np.minimum(np.minimum(f,1.-f)*2.06,.51*(1.-abs(z)))
 white=.366*ramp(stitch,.04,.001)
 # One narrow contact shadow follows the approaching crease.
 if j==1 and not early:
  cool+=.223*np.exp(-((f-L)/.046)**2)*event(a.a,.0,.997)
 if j==4:
  cool+=.253*np.exp(-((f-H)/.044)**2)*event(a.b,.0,.992)
 if j==3 and not early:
  cool+=.209*np.exp(-((1.-f-.5*(1.+z)*(1.-H))/.049)**2)*event(a.d,.0,.911)
 colored=tonemap(cool,hot,white,k)
 if early:
  with v.at():
   v.clipshape(polygon(linen.Bolt.edges(p)))
   shade(v,point,colored,idx)
 else:shade(v,point,colored,idx)
def wind(v,p):
 a=p.a
 t=a.u
 if t<.336:return
 # Rising triangular sail. Pressure builds most near the fastened
 # edge; the left shoulder of the fold follows it about a beat later.
 k=S(t,.336,.681)*(1.-S(v.t,160.291,161.356))
 if k<.002:return
 f,z,idx=warp(cloth.SIDE,1.,34,14)
 P0=p.map(f,z)
 edge=(1.-f)*cloth.W/cloth.H
 g=(1.+z)*.5-edge
 if a.air>0.:
  m=np.interp(edge,a.rr,np.gradient(a.ribbon.imag)*384./cloth.H)
 else:m=np.zeros_like(z)
 cool=.248*ramp(m,.162,.957)*(.613+.387*ramp(z,.24,1.))
 cool+=.219*ramp(g,.16,.0)
 hot=.274*ramp(m,.0,-.592)+.201*ramp(edge,.344,.0)
 white=.674*ramp(abs(m-.163),.57,.0)
 glow=tonemap(cool,hot,white,k)
 shade(v,P0,glow,idx)
 for f0,h0,l in ((.989,-.55,.038),(.982,.521,.118)):
  t0=np.linspace(0.,1.,28)
  q=f0-l*t0
  u=h0+(.097+.044*sin(t*3.43))*t0
  w=.011*np.sin(pi*t0)**1.2
  v.poly(np.r_[p.map(q,u+w),p.map(q,u-w)[::-1]],J,a=.539*k)
def install():
 if getattr(linen,'_oa_cotton',False):return
 linen._oa_cotton=True
 base=linen.hem;loom=daytide.thread;seam=cloth.selvage
 def border(v,A,strength=1.):
  if 156.247<v.t<157.629 and not isinstance(A,daytide.Plume):
   lit(v,A,1.-S(v.t,157.489,157.629))
  if 157.489<v.t<158.817 and isinstance(A,cloth.Patch) and (A.a.u<-.172 or A.face!=3):
   crease(v,A,S(v.t,157.489,157.629))
  return base(v,A,strength)
 def silk(v,l,s):
  if 155.882<v.t<156.302:lit(v,l,S(v.t,155.884,156.091))
  return loom(v,l,s)
 def sail(v,t,how=1):
  if 158.116<v.t<158.504:crease(v,t,1.-S(t.a.u,.336,.681))
  if 158.116<v.t<161.366:wind(v,t)
  return seam(v,t,how)
 linen.hem=border
 daytide.thread=silk
 cloth.selvage=sail
