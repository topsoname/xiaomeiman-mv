"""Small coherent gusts carried by the strands extending into the sunset.
Solve angular responses along 3-D tangents in the frame of the skull.
"""
from functools import lru_cache,wraps
from copy import copy
from scipy.spatial.transform import Rotation
import noon30_sidelight as side
from dataclasses import dataclass
from types import SimpleNamespace
from scipy.interpolate import CubicSpline
from scipy.sparse import coo_matrix,diags,block_diag
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
import numpy as np
import endface as face
import noon64_leeward as old
from stagebody import smooth
import kindwind
from paper import S,sk,sampler

# Lock axis in ink coordinates, from its last fixed crossing toward the tip.
# Return strokes without a separate root share the last moving section.
rods=[
 [(1000,101),(1033,106),(1062,106),(1093,102),(1115,100),(1140,103),(1160,111),(1176,128),(1183,146),(1181,159),(1175,170),(1170,175)],
 [(1024,138),(1044,151),(1076,157),(1102,158),(1128,159),(1149,163),(1163,174),(1170,187),(1171,197),(1165,211)],
 [(1015,167),(1046,198),(1070,214),(1095,224),(1121,226),(1146,223),(1170,217),(1195,215),(1215,221),(1231,231),(1246,247),(1252,268),(1247,288),(1235,302),(1217,304)],
 [(1015,247),(1045,265),(1074,280),(1108,292),(1131,295),(1155,296),(1176,299),(1194,306),(1206,320),(1209,337),(1201,352),(1184,358)],
 [(1026,210),(1061,230),(1090,242),(1121,255),(1146,266),(1165,281),(1176,300),(1174,322),(1163,335),(1143,341)],
 [(1027,291),(1056,310),(1074,329),(1090,359),(1095,391),(1086,417),(1068,430),(1050,427)]
]

@lru_cache(2)
def handles():
 r=[]
 for k,points in enumerate(rods):
  xy=np.array(points,float)
  x,y=xy.T
  src=face.Scalp(x,y)
  z=src.face[:,2]
  z+=np.sin(np.linspace(0,np.pi,len(z)))*(5.,9.,-11.,18.,-12.,-8.)[k]
  xyz=face.inverse(x-898.,y,z)
  d=np.diff(xyz,axis=0)
  h=np.linalg.norm(d,axis=1)
  r.append((xy,d,(np.cumsum(h)-h*.5)/sum(h)))
 return r

@lru_cache(2)
def surface(head):
 active=(head.x>1004.)&(head.y>61.)&(head.y<447.)
 ids=np.flatnonzero(active);xy=head.coord[ids]
 bend=old._curvature(head.coord,active,ids)
 edge=old._lengths(head,active,ids)
 targets=np.concatenate([a for a,d,L in handles()])
 dist,near=cKDTree(xy).query(targets,k=6)
 weights=np.exp(-dist**2/23.)
 weights/=weights.sum(1,keepdims=True)
 damp=np.ones(len(targets));damp[:12]=[0.,0.,0.,.36,.29,.18,.1,.05,0.,0.,0.,0.];weights*=damp[:,None]
 free=smooth(xy[:,0],1004.,1078.)*smooth(xy[:,1],61.,102.)
 pin=.018+.22*(1.-free)
 B=coo_matrix((weights.flatten(),(np.repeat(np.arange(len(targets)),6),near.flatten())),shape=(len(targets),len(ids))).tocsr()
 L=diags(pin**2)+.497*(bend.T@bend)+.383*(B.T@B)
 A=block_diag((L,L))+2.46*(edge.T@edge)
 C=(.383*B.T).toarray()
 R=splu(A.tocsc()).solve(block_diag((C,C)).toarray())
 Rz=splu(L.tocsc()).solve(C)
 return ids,R,Rz

@dataclass(frozen=True)
class Model:
 gain:float
 wave:float
 open:float
 rate:float=1.
 z:float=.63
 delay:float=.207
 lead:float=.0
 timing:float=.0
 profile:tuple=(1.3,.61,.82,.83,.74,.6)

@dataclass(frozen=True)
class Thread:
 lower:Model
 lift:float
 spring:float
 fan:float
 sweep:float=1.
 forward:float=.0
 offset:float=.0
 flow:float=.0

Y=Thread(Model(.604,.261,.155,.97,.56,.269,-.017,profile=(.42,.63,.81,.714,.731,.401)),
         1.166,.42,.475,1.5,.068,.05,.35)

def foam(x,m):return .5*(x+np.sqrt(x*x+m*m))

@lru_cache(16)
def train(m):
 # The locks sample the same changing breeze as the red neckerchief.
 # Two responses per strand. The bending wave travels toward the free tip.
 ts=np.arange(205*240,215*240+1)/240.
 gust=np.array([kindwind.WIND(t) for t in ts])
 speed=np.gradient(gust,ts)
 f=np.array([15.1,12.8,8.9,10.6,11.5,10.7])*m.rate
 damp=np.array([.49,.61,.56,.53,.65,.61])
 # Extra elastic response follows the same crests in the drawn hair.
 target=np.stack([gust-.396,speed,speed*.32+(gust-.41)*.45],axis=1)
 white=np.array([1.,1.11,.94,1.1,1.,1.])
 q,v=np.zeros((2,3,6));back=[]
 for x in target:
  src=x[:,None]*white[None,:]
  v+=((src-q)*f*f-2*f*damp*v)/240.
  q+=v/240.
  back.append(q.copy())
 return CubicSpline(ts,np.array(back),axis=0)

def drive(f,m):
 t=f/60.+m.timing
 omega=train(m)
 result=[]
 for i,(xy0,tang,r)in enumerate(handles()):
  phase=[.064,.043,.012,-.024,-.038,-.017][i]
  clock=t+phase+m.lead-m.delay*r
  bend,spin,whip=omega(clock)[:,:,i].T
  pressure=smooth(r,.0,.43)
  roll=m.gain*bend*-.34
  flutter=np.cos(r*3.1-.4)*spin*m.wave*.209
  openweight=smooth(r,.53,.94)
  unwrap=-openweight*(m.open*(.825*bend+.25*spin))
  a=(roll+flutter+unwrap)*pressure*m.profile[i]
  b=m.z*(whip*.41+bend*.16)*(1-.84*openweight)*pressure*m.profile[i]
  dx,dy,dz=tang.T
  xx=dx*np.cos(a)-dy*np.sin(a)
  yy=dy*np.cos(a)+dx*np.sin(a)
  step=np.column_stack((xx*np.cos(b)-dz*np.sin(b),yy,xx*np.sin(b)+dz*np.cos(b)))
  result.append(np.vstack((np.zeros(3),np.cumsum(step-tang,axis=0))))
 return np.concatenate(result)

def weight(f):return S(f,12510.25,12573.21)*S(f,12815.65,12771.7)

# Cut through the negative space. At the closest approach there are fewer
# than two clear texels between the two tapered strokes.
def boundary(x,y,slope=.59,base=1168.49,top=130.,turn=186.,stop=1189.8):
 cut=np.maximum(top,176.5+(x-base)/slope)
 return np.maximum.reduce([y-cut,y-turn,(x-stop)*1.35])

def bilinear(xy):
 x,y=xy.T-.5
 u=x.astype(int);v=y.astype(int);x-=u;y-=v
 a=np.asarray(face.source())[...,3]
 return (1-y)*((1-x)*a[v,u]+x*a[v,u+1])+y*((1-x)*a[v+1,u]+x*a[v+1,u+1])

def topology(head):
 xy=head.coord
 tri=head.faces
 x,y=xy.T
 val=boundary(x,y)
 flag=val<0.
 active=tri[(x[tri].max(1)>1053.)&(y[tri].min(1)<205.)]
 crossing=active[flag[active].sum(1)%3!=0]
 I,J,K=[],[],[]
 segments=[]
 # Copy and subdivide an edge on the boundary only where it crosses
 # the empty space. Reuse one index on coincident sides of a lock.
 vertices=list(xy)
 orig=np.arange(len(vertices))
 edges={}
 def cut(a,b):
  if (a,b) in edges:return edges[(a,b)]
  d=val[a]/(val[a]-val[b])
  i=len(vertices)
  vertices.append(xy[a]*(1.-d)+xy[b]*d)
  edges[(a,b)]=edges[(b,a)]=i
  I.extend([i,i]);J.extend([a,b]);K.extend([1-d,d])
  return i
 base=[];blade=[]
 for a,b,c in crossing:
  verts=[a,b,c]
  span=[]
  for label,panel in ((True,blade),(False,base)):
   out=[]
   for p,q in zip(verts,[b,c,a]):
    if flag[p]==label:out.append(p)
    if flag[p]!=flag[q]:
     i=cut(p,q)
     out.append(i)
     if label:span.append(i)
   for k in range(1,len(out)-1):panel.append([out[0],out[k],out[k+1]])
  segments.append(span)
 vertices=np.array(vertices)
 aa,bb=vertices[np.array(segments)].transpose(1,0,2)
 pts=(aa[:,None,:]+(bb-aa)[:,None,:]*np.linspace(0.,1.,29)[None,:,None]).reshape(-1,2)
 ink=bilinear(pts)
 if ink.max()>33.:raise RuntimeError('Cut too near the soft pen tip')
 M=coo_matrix((np.r_[np.ones(len(orig)),K],(np.r_[orig,I],np.r_[orig,J])),shape=(len(vertices),len(orig))).tocsr()
 rest=tri[~((x[tri].max(1)>1053.)&(y[tri].min(1)<205.))]
 top=active[flag[active].all(1)]
 low=active[~flag[active].any(1)]
 lower=np.concatenate([rest,low,base])
 top=np.concatenate([top,blade])
 patch,idx=np.unique(top.ravel(),return_inverse=True)
 top=idx.reshape(top.shape)+len(vertices)
 uv=np.vstack((vertices,vertices[patch]))
 return SimpleNamespace(M=M,idx=np.vstack((lower,top)),uv=uv,base=len(vertices),patch=patch,lock=vertices[patch],edge=ink)

@lru_cache(2)
def lay(h):
 z=topology(h)
 # From the crown along the bend towards the fine tip.
 guide=np.array([[1042,105],[1063,106],[1084,104],[1111,100],[1133,101],[1157,109],[1176,129],[1183,148],[1178,166],[1170,175]],float)
 arc=np.cumsum(np.r_[0.,np.linalg.norm(np.diff(guide,axis=0),axis=1)])
 scan=CubicSpline(arc,guide)(np.linspace(0.,arc[-1],201))
 loc=np.round(cKDTree(scan).query(z.lock)[1]*arc[-1]/200.,3)
 # Tangentially interpolate the rotations about anchors on the actual
 # moving guide. Preserve the length of an isolated tip at full strength.
 dd,pp=cKDTree(h.coord).query(guide[1:-1],k=4)
 w=np.exp(-dd**2/22.);w/=w.sum(1,keepdims=True)
 z.uvs=[sk.Point(*p)for p in z.uv.tolist()]
 z.index=z.idx.flatten().tolist();z.joints=(pp,w)
 z.loc=loc
 z.rings=np.array([smooth(loc,r-14.,r+14.)for r in arc[1:-1]])
 return z

def motion(f,c):
 phase=np.array([0.,.03,.071,.119,.163,.204,.239,.295])
 q,p,r=train(c.lower)(f/60.+.075+c.offset-phase*c.sweep)[:,:,0].T
 op=np.array([.013,.035,.061,.221,.296,.36,.26,.073])
 gain=np.array([.192,.414,.464,.391,.31,.19,.087,.015])
 wave=np.array([.43,.535,.38,.131,-.218,-.515,-.533,-.26])
 strength=weight(f)
 gust=foam(q-.004,.083)
 # The wind has to climb before the backward curl begins to come out.
 first=1.-S(f,12624.,12696.)
 wind=c.lift*gain*(.016+.284*gust)
 wave=c.spring*wave*np.tanh(1.15*p)*.065
 bloom=c.fan*op*(.01+.421*foam(q+.091*p-.027,.08))
 z=-strength*(wind+wave+bloom)*(1.+(first-.58)*c.flow*.27)
 y=strength*(op+.17)*(.072+c.forward*.58)*(r+.39*p)
 return np.column_stack([y*.173,y,z])

def place(h,g,p,c):
 f=g.t*60.
 if c.lower.gain or c.lower.wave:
  ids,R,Rz=surface(h)
  q=drive(f,c.lower)
  q[:12]*=np.array([0.,0.,0.,.36,.29,.18,.1,.05,0.,0.,0.,0.])[:,None]
  hinge=(R@q[:,:2].T.ravel()).reshape(2,-1).T
  dp=np.column_stack((hinge,Rz@q[:,2]))
  p[ids]+=dp@(g.head.r*weight(f)).T
 return p

def free(h,g,p,c):
 z=lay(h)
 ix,a=z.joints
 poles=np.sum(p[ix]*a[:,:,None],axis=1)
 here=z.M@p
 hair=here[z.patch]
 angles=motion(g.t*60.,c)@g.head.r.T
 for k in reversed(range(len(angles))):
  loc=z.rings[k]
  if np.linalg.norm(angles[k])<.0000001:continue
  center=poles[k]
  rv=angles[k]*loc[:,None]
  r=Rotation.from_rotvec(rv).as_matrix()
  hair=center+np.einsum('kij,kj->ki',r,hair-center)
 return np.vstack((here,hair))

class ReflectionUV:
 """Remap the old sunlight samples on the moving split triangles.

 Keep the colour and falloff of the original sunrise. Transport the surface
 frame separately on the upper tip. A change in the size of the gap must
 not read as a change in thickness of the two strokes beside it.
 """
 def __init__(self,mat,mesh):
  self.old=mat.uv
  y,x=mat.id
  self.active=active=(x>=1052)&(y<191)
  pos=np.column_stack((x[active]+.5,y[active]+.5))
  near=mesh.idx[(mesh.uv[mesh.idx[:,0],0]>1037.) & (mesh.uv[mesh.idx[:,0],1]<206.)]
  abc=mesh.uv[near]
  pick=cKDTree(abc.mean(1)).query(pos,k=30)[1]
  inv=np.linalg.inv(abc[:,1:]-abc[:,:1])
  delta=pos[:,None,:]-abc[pick,0]
  w=np.einsum('bti,btij->btj',delta,inv[pick])
  fit=np.concatenate((1.-w.sum(2,keepdims=True),w),axis=2)
  inside=np.min(fit,axis=2)>=-1.e-6
  assert inside.any(1).all()
  q=np.arange(len(pos));i=inside.argmax(1)
  j=pick[q,i]
  self.tri=near[j]
  self.part=fit[q,i].astype(np.float32)
  self.inv=inv[j].astype(np.float32)

 def sample(self,share):
  r=self.old.sample(share)
  r[self.active]=(share[self.tri]*self.part).sum(1)
  return r

 def project(self,xy):
  p,dx,dy=self.old.project(xy)
  z=xy[self.tri]
  p[self.active]=(z*self.part).sum(1)
  basis=np.einsum('nij,nj->ni',self.inv,z[:,1:]-z[:,:1])
  dx[self.active],dy[self.active]=basis.T
  return p,dx,dy

@lru_cache(2)
def sun(h,mat):
 mesh=lay(h)
 light=copy(mat)
 light.uv=ReflectionUV(mat,mesh)
 light.adj=mesh.idx.flatten()
 a,b,c=mesh.uv[mesh.idx.T]
 e,k=b-a,c-a
 area=e[:,0]*k[:,1]-e[:,1]*k[:,0]
 mass=np.bincount(light.adj,weights=np.repeat(area,3))
 # The former tip indices are unused after splitting. Their values are
 # replaced by samples from the independent triangles, not zero divided.
 light.mass=np.where(mass>0.,mass,1.)
 return light

def install():
 org=face.Head.place;draw=face.Head.draw
 if getattr(org,"_gust313",False):return
 @wraps(org)
 def breeze(h,g):
  if weight(g.t*60.)<=0.:return org(h,g)
  return place(h,g,org(h,g),Y)
 @wraps(draw)
 def sketch(h,v,g,tex=None):
  if weight(g.t*60.)<=0.:return draw(h,v,g,tex)
  if tex is None:tex=face.source()
  p=free(h,g,h.place(g),Y)
  mesh=lay(h)
  surface=SimpleNamespace(place=lambda _:p,faces=mesh.idx)
  tx=sun(h,side.material(h,tex)).bake(surface,g)
  xy=face.camera(p)
  pts=[sk.Point(z.real,z.imag)for z in xy]
  grid=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,pts,mesh.uvs,None,mesh.index)
  paint=sk.Paint(AntiAlias=True)
  paint.setShader(tx.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sampler('linear')))
  v.c.drawVertices(grid,paint,sk.BlendMode.kModulate)
 breeze._gust313=True
 face.Head.place=breeze
 face.Head.draw=sketch
