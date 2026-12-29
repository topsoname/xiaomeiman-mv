"""The stick slides up between the fingers before it becomes a kite line.
Join the cotton tuft to a growing three-dimensional whale along its
projected upper and lower tangents. The two tangents share a tail hinge."""
from paper import *
from cmath import phase
from voyage_whale import pathxy,beta,bounded
from kitecalf import posture,puppy
from indicate import turn,xy
from moonwake import blend
import spunsugar as sp,cottoncloud as cotton
CENTER=complex(*cotton.CENTER)

def candy(t):
 grip=cotton.screen(t,cotton.RIGID)
 x,y,k,a=cotton.easel((t-sp.FLOWER)/1.417)
 axis=k*turn(a+cotton.ANGLE(t))
 origin=grip+(CENTER-cotton.RIGID)*axis
 return origin,axis,grip

@lru_cache(1)
def tuft():
 m=sk.PathMeasure(cotton.puff(),True,10.)
 n=808
 pts=np.array([tuple(m.getPosTan(i*m.getLength()/n)[0]) for i in range(n)])
 z=pts[:,0]+1.j*pts[:,1]-CENTER
 tail=(np.argmax(z.real)+np.argmin(abs(z-(158.+1j))))//2
 return z,tail
def sample(a,n):
 a=a[:,0]+1j*a[:,1]
 r=np.r_[0.,np.cumsum(np.abs(np.diff(a)))]
 return np.interp(np.linspace(0.,r[-1],n),r,a)
def contour(w):
 p,f=tuft()
 return np.r_[sample(w.upper,f+1),sample(w.lower[::-1],len(p)-f+1)]
def dorsal(w):
 t=np.linspace(0,1,30)
 def landmark(x,h):
  x,r,y,z=[np.interp(x,w.stations,arr) for arr in (w.x,w.rad,w.y,w.z)]
  return [x,y-r*h,z]
 tip=landmark(164,2.17)
 return w.proj(np.r_[beta([landmark(64,.73),landmark(109,1.10),landmark(126,1.72),tip],t),
                        beta([tip,landmark(141,1.54),landmark(132,1.10),landmark(206,.65)],t)])

def shift(t):
 a=39.114
 e=39.616
 origin,axis,grip=candy(t)
 rise=S(t,a,e)
 pos=lerp(origin,647+344j,(1.-(1.-rise)**1.16))
 x,y,z,h=posture(t)
 glide=lerp(origin+46,complex(x,y),rise)
 wpose=(*xy(glide),z,h)
 return wpose,pos,axis
def drawcalf(v,t,w):
 tx,ty,tz=39.174,39.556,39.731
 placement,pos,axis=shift(t)
 a=S(t,tx,ty)
 A,cut=tuft()
 basis=pos+np.r_[A[:cut+1],A[cut:],A[:1]]*axis
 body=contour(w)
 d=lerp(basis,body,a)
 rim=pathxy(np.stack((d.real,d.imag),1),True)
 inks=lerp(abs(axis)*5.13,w.stroke,a)
 fin=S(t,tx+.098,tz-.063)
 tail=S(t,tx-.008,ty+.008)

 if tail>0.:
  x,y=w.one(w.x[-1],w.y[-1],w.z[-1])
  end=pos+(A[cut]-9.5*tail)*axis
  joint=lerp(end,complex(x,y),a)
  with v.at(*xy(joint),tail,(-23.)*(1.-tail)):
   v.c.translate(-x,-y)
   w.tail()
  if fin>.001:
   with v.at(*w.skin(-121.,.12),fin):
    v.c.translate(*(-w.skin(-121.,.12)))
    w.fin(1)
   q=dorsal(w);pivot=q[0]
   bounded(v,pivot+(q-pivot)*fin,w.bright,w.ink,w.stroke*fin)
 if t>=ty:
  v.path(w.outline,w.bright)
 else:v.path(rim,mix(cotton.FROST,C,a))
 if t<tx+.077:
  with v.at(*xy(pos),abs(axis),degrees(phase(axis))):
   v.c.translate(*(-cotton.CENTER))
   cotton.folds(v,1.-S(t,tx-.054,tx+.077))
 show=S(t,ty-.135,tz-.107)
 with v.at():
  v.clipshape(rim if t<ty else w.outline)
  blend(v,show,lambda v:w.abdomen())
  blend(v,S(t,ty-.176,ty+.035),lambda v:w.eye())
 if t<ty:
  arc=np.r_[d[:cut+1][::-1],d[cut+1:][::-1]]
  v.path(pathxy(np.stack((arc.real,arc.imag),1)),N,inks)
 else:v.path(pathxy(np.r_[w.upper[::-1],w.lower]),N,inks)
 if fin>.001:
  with v.at(*w.skin(-121.,.12),fin):
   v.c.translate(*(-w.skin(-121.,.12)))
   w.fin(-1)

def ascent(t):
 _,axis,grip=candy(t)
 glide=(S(t,38.951,39.189)-S(t,39.189,39.621))
 up=-axis*(.066+1.j)/abs(axis)*85.*glide
 down=complex(-3.,9.)*S(t,38.975,39.207)
 return up,down

def coat(v,t,fn):
 if t>=39.269:return
 p=(t-sp.FLOWER)/1.417
 if t<38.896:return cotton.position(v,p,fn)
 q=S(t,38.896,39.169)
 # Prepare the whole silhouette, then leave the plate around the fingertips.
 sp.wash(v,q,mix(U,L,.37+.4*S(t,39.041,39.241)))
 cotton.position(v,p,fn)
 delta=2459.*S(t,38.957,39.318)-462.
 wd=224. if fn==cotton.coat else 58.
 pr=[(delta-wd,611.),(delta+wd,614.)]
 paint=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 paint.setShader(sk.GradientShader.MakeLinear(pr,[0xffffff,0xffffffff]))
 v.c.drawPaint(paint)
 v.end()


def handoff(v,t,p,string):
 # Give the two coincident contours complementary coverage while the
 # stick rises. Adding premultiplied samples avoids a double blue fringe.
 q=S(t,39.016,39.111)
 if q<=0.:return cotton.position(v,p,cotton.lamp)
 with v.at():
  v.clip(776.,92.,541.,658.)
  v.c.saveLayerAlpha(None,255)
  k=round(q*255)
  for index,opacity in enumerate((255-k,k)):
   if opacity<=0:continue
   paint=sk.Paint(BlendMode=sk.BlendMode.kPlus)
   paint.setAlpha(opacity)
   v.c.saveLayer(None,paint)
   if index==0:cotton.position(v,p,cotton.lamp)
   else:
    place,pos,_=shift(t)
    w=puppy(v,t,place)
    string(v,t,w,(0j,pos))
    drawcalf(v,t,w)
   v.end()
  v.end()
def launch(v,t,string):
 if t<39.111:
  p=(t-sp.FLOWER)/1.417
  up,down=ascent(t)
  with v.at(*xy(down)):coat(v,t,cotton.coat)
  with v.at(*xy(up)):handoff(v,t,p,string)
  with v.at(*xy(down)):coat(v,t,cotton.holds)
  return
 if t>=39.731:
  w=puppy(v,t)
  string(v,t,w,None)
  w.draw()
  return
 up,down=ascent(t)
 place,pos,axis=shift(t)
 w=puppy(v,t,place)
 with v.at(*xy(down)):coat(v,t,cotton.coat)
 string(v,t,w,(up,pos))
 with v.at(*xy(down)):coat(v,t,cotton.holds)
 with v.at(*xy(up)):drawcalf(v,t,w)
