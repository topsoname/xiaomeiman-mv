"""Trial the pressure of the bow wave on the two free paper corners.
The windows themselves stay open, as do the animated card layers behind.
"""
from paper import *
from relay import tint
from functools import lru_cache
import accordions as g, washline31 as rig
@lru_cache(None)
def rim(j,r):
 return rig.frame(r,j,39)
@lru_cache(None)
def data(j,r):
 xy=rim(j,r)
 n=rig.direction(r,j)
 u=rig.axes(xy,j,r)
 return xy,n,u
def request(j,r,t):
 u=rig.force(t,j,r)
 if u<.000001:return None
 x,n,dist=data(j,r)
 return x,n,u,rig.bend(dist,u,r)
def project(o,q):
 pos=o.O+q@o.faces.T
 return np.array([g.EYE.real,g.EYE.imag])+pos[:,:2]*(g.F/pos[:,2:])
def altitude(shape):
 xy,n,u,flat=shape
 dx,dz,s,c=flat.T
 return xy+dx[:,None]*n,dz,np.column_stack([s[:,None]*n,c])
def front(o,shape):
 p,z,k=altitude(shape)
 v=np.c_[p,z]
 return project(o,v-2.92*k),project(o,v+2.92*k)
def flatpath(q):
 p=polygon(q.tolist());p.close();return p
def skin(v,o,shape,r,t,j,f,b):
 _,n,u,_=shape
 # Screen-space falloff along the bend rather than a repeated tiled stripe.
 m=rig.end(r);tip=np.array([(-1 if j else 1)*321.,353.])
 mid=tip-m*n
 a=project(o,np.array([[*mid,-2.92],[*tip,-2.92]]))
 i=np.argmax(shape[-1][:,2])
 stop=f[i]
 ray=a[1]-a[0]
 along=a[0]+ray*(ray@(stop-a[0])/(ray@ray))
 if r.flags>=2:return paperlight(v,o,shape,r,t,j,f,a[0],along)
 bright=0xffffc255 if j else 0xff6594d3
 w=min(u/1.12,1.18)*r.light
 ink=sk.Paint(pm(WH))
 ink.setShader(sk.GradientShader.MakeLinear([tuple(a[0]),tuple(along)],
  [tint(0xff4b77bf,0.),tint(0xff5c83ba,w*.117),tint(0xff93abc8,w*.224),
    tint(bright,w*.405),tint(0xfffcf3d9,w*.56),tint(WH,w*.863)],[0.,.27,.56,.811,.93,1.]))
 v.c.drawPath(flatpath(f),ink)
def paperlight(v,o,shape,r,t,j,f,p,q):
 u=shape[2]
 w=min(u/1.24,1.09)*r.light
 h=0xff7189b8 if j else 0xff628bc4
 c=0xffffbf54 if j else 0xff80beeb
 t0=(t-192.09-.322*j)
 travel=S(t0,-.147,.399)
 p=p+(q-p)*(.015+.054*travel)
 b=.715+.118*travel
 ink=sk.Paint(pm(WH))
 if r.flags==2:
  val=[(0.,h,0.),(.21,h,.129),(.49,h,.272),(.811,c,.571),(.927,0xffffefd7,.581),(1.,WH,.844)]
 elif r.flags==3:
  val=[(0.,h,0.),(.281,h,.172),(.54,h,.179),(.624,h,.286),(.65,c,.411),
       (b,c,.322),(b+.059,0xfffdf9ee,.877),(.965,0xffffefd7,.62),(1.,WH,.84)]
 elif r.flags==5:
  val=[(0.,h,0.),(.407,h,.159),(.516,h,.153),(.668,h,.278),(.69,c,.327),
       (b,c,.408),(b+.048,c,.626),(b+.086,0xfffdf6f1,.775),(.972,c,.229),(1.,WH,.67)]
 elif r.flags==6:
  val=[(0.,h,0.),(.269,h,.156),(.512,h,.274),(.59,h,.198),(.646,c,.397),
       (b,c,.513),(b+.027,0xfffcf2da,.827),(.94,c,.613),(1.,WH,.876)]
 else:
  val=[(0.,h,0.),(.266,h,.081),(.54,h,.244),(.648,h,.216),
       (b,c,.544),(b+.025,c,.733),(b+.073,0xfffbf4eb,.955),
       (.94,c,.19),(1.,WH,.886)]
 ink.setShader(sk.GradientShader.MakeLinear([tuple(p),tuple(q)],
  [tint(col,alpha*w)for _,col,alpha in val],[s for s,_,_ in val]))
 v.c.drawPath(flatpath(f),ink)
def softshade(v,o,shape,r,t,j,p,z):
 u=-z
 strength=min(1.,shape[2]/.959)*r.shadow
 maxz=u.max()
 if maxz<.007 or strength<.005:return
 x,y=(321. if not j else -321.),353.
 n=shape[1]
 tip=np.array([x,y])
 # Project paper onto its plane along the lamp. A tight core is buried
 # in the lifted edge. The broad bounce comes from the outer sky.
 for gain,slope,span in ((.106,(.16,.41),.209),(.081,(.11,.275),.097)):
  control=project(o,np.stack([np.r_[tip-n*(.92*rig.end(r)),.0],np.r_[tip,.0]]))
  image=p+u[:,None]*np.array(slope)
  shade=sk.Paint(pm(WH))
  col=0xff32537e
  shade.setShader(sk.GradientShader.MakeLinear([tuple(u) for u in control],
      [tint(col,0.),tint(col,.55*gain*strength),tint(col,gain*strength)],[.0,.434,.83]))
  shade.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,.153+maxz*o.size*span))
  clip=flatpath(project(o,np.c_[image,np.zeros_like(u)]))
  v.c.drawPath(clip,shade)
def pressure(v,o,shape,r,t,j):
 p,z,k=altitude(shape)
 if r.shadow<.001:return
 if r.flags>0:return softshade(v,o,shape,r,t,j,p,z)
 u=-z
 aim=.41 if not j else .49
 signal=S(shape[2],0.,.47)*r.shadow
 shade=0xff485c8b if j else 0xff536a95
 for opacity,direction in ((.051,(aim, .93)),(.065,(.272,.751)),(.071,(.184,.597))):
  a=p+u[:,None]*np.array(direction)
  v.poly(project(o,np.c_[a,np.zeros_like(u)]).tolist(),shade,0.,opacity*signal,True)
def render(old,v,t,j,o,stamp,r,reader=request,painter=None):
 if not(191.647<t<193.521)or o.ink<.999 or o.size<.42:return old(o,v,t,j,stamp)
 shape=reader(j,r,t)
 if shape is None:return old(o,v,t,j,stamp)
 f,b=front(o,shape)
 direction=shape[1]
 diag=direction[::-1].copy()
 diag[0]*=-1.
 bounds=np.array([direction*x+diag*y for x,y in [(r.seat-22.,-650.),(r.seat-22.,650.),(841.,650.),(841.,-650.)]])
 edge=flatpath(project(o,np.c_[bounds,np.zeros(4)]))
 with v.at():
  v.c.clipPath(edge,sk.ClipOp.kDifference,False)
  old(o,v,t,j,stamp)
 with v.at():
  v.c.clipPath(edge,sk.ClipOp.kIntersect,False)
  pressure(v,o,shape,r,t,j)
  (surface if painter is None else painter)(v,t,j,o,r,shape,f,b)
def surface(v,t,j,o,r,shape,f,b):
 # The printed paper has two opaque faces. The folded lip is the far
 # outline, like the bevel on the untouched edge of the instant print.
 v.poly(b.tolist(),N,2.41,1.,True)
 v.poly(b.tolist(),N,0.,1.,True)
 v.poly(f.tolist(),C,0.,1.,True)
 skin(v,o,shape,r,t,j,f,b)
 v.poly(f.tolist(),N,4.8*o.size,1.,True)
def mount(key):
 prior=getattr(g.Window.frame,'_rillbase',g.Window.frame)
 r=rig.options[key]
 def run(o,v,t,j,stamp=True):
  render(prior,v,t,j,o,stamp,r)
 run._rillbase=prior
 g.Window.frame=run
def install():
 mount(int(os.environ.get('ARC31','0')))
