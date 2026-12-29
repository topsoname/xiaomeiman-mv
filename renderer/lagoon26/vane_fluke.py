"""The two flukes and the spine share an ink contour at the notch."""
from paper import *
from voyage_whale import pathxy
def vertex(p):return tuple(map(float,p))
def cubic(a,b,c):return (*vertex(a),*vertex(b),*vertex(c))
def points(p):return np.array([tuple(z)for z in p.getPoints(p.countPoints())],float)
class Wings:
 def __init__(self,v):self.v=v;self.outer=[];self.inner=[]
 def __getattr__(self,name):return getattr(self.v,name)
 def path(self,p,c,sw=0.,a=1.):
  if sw==0 and p.countPoints()==100:self.outer.append(points(p))
  if sw==0 and p.countPoints()==89:self.inner.append(points(p)[:44])
  self.v.path(p,c,sw,a)
def notch(q,m,k):
 if len(m.outer)!=2 or len(m.inner)!=2 or k<.001:return
 top,low=m.outer
 rail,ray=m.inner
 v=q.v;ink=q.ink
 u,d=q.upper,q.lower
 center=(u[-1]+d[-1])*.5
 # Shared top/down tangent. Soften the elbows where the stalk meets
 # the lobes; let one white path turn under the blue lobe.
 a=u[-10];b=top[16]
 A=vertex(a),cubic(u[-6],top[7],b)
 c=low[14];e=d[-8]
 B=vertex(c),cubic(low[6],d[-4],e)
 g=vertex(rail[33]);f=vertex(ray[35])
 v.curve([*A,g,vertex(top[87]),vertex(low[88]),f,*B,()],q.mid,a=k)
 # The cold facet continues around the side nearer to the moon.
 v.curve([g,vertex(rail[32]),vertex(rail[31]),vertex(rail[30]),
          vertex(top[85]),vertex(top[86]),vertex(top[87]),vertex(low[88]),
          cubic(lerp(low[89],center,.61),rail[41],rail[33]),()],q.low,a=k)
 w=q.stations
 band=np.clip(.20+.30*np.sin(np.pi*np.clip((w+497)/821.,0.,1.)*1.3)
              +.10*np.sin(np.pi*np.clip((w+497)/821.,0.,1.)*2),q.top,q.bottom)
 face=q.surface(band)
 K=face[-10]
 v.curve([vertex(a),cubic(u[-6],ray[41],ray[35]),
          vertex(ray[34]),vertex(ray[33]),vertex(ray[32]),
          vertex(low[17]),vertex(low[16]),vertex(low[15]),
          vertex(c),cubic(low[8],face[-6],K),()],q.bright,a=k)
 # A short tapered indigo crease, never a black bar across the root.
 seam=lerp(low[89],top[89],.49)
 stop=lerp(center,seam,.34)
 v.curve([vertex(top[84]),vertex(top[85]),vertex(top[86]),cubic(top[88],top[89],seam),
          cubic(low[89],low[88],low[86])],ink,q.stroke*.88,k)
 v.curve([vertex(seam+[.34,1.77]),cubic(seam,stop,stop),
          cubic(stop,lerp(seam,stop,.25)-[.34,1.71],seam-[.34,1.71]),()],ink,a=k)
 v.curve(list(A),ink,q.stroke*.96,k)
 v.curve([vertex(low[18]),vertex(low[17]),vertex(low[16]),vertex(low[15]),*B],ink,q.stroke*.93,k)
class Feather:
 """Return the leading edge and its underside after the wing turns."""
 def __init__(self,v,q,k):self.v=v;self.q=q;self.k=k;self.back=None;self.cove=None
 def __getattr__(self,n):return getattr(self.v,n)
 def path(self,p,c,sw=0.,a=1.):
  if sw==0. and p.countPoints()==111:
   self.back=points(p)[:49]
   self.bound=p
   with self.v.at():
    self.v.clipshape(self.q.outline)
    # Soft wedge underneath the moving pectoral, pinned at its root.
    with self.v.at(self.back[0,0],self.back[0,1],1.039,.874):
     self.v.c.translate(*(-self.back[0]))
     self.v.path(p,0xff698ac8,0.,.238*self.k)
    with self.v.at(6.4,7.1):
     self.v.path(p,0xff5985c7,0.,.185*self.k)
  if sw==0. and p.countPoints()==98:self.cove=points(p)[:49][::-1]
  self.v.path(p,c,sw,a)
 def rim(self,t):
  if self.back is None or self.cove is None:return
  v=self.v;x=self.back;y=self.cove
  grid=np.linspace(0.,1.,len(x))
  def dab(lo,hi,base,radius,clr,k):
   f=np.clip((grid-lo)/(hi-lo),0.,1.)
   thickness=radius*np.sin(pi*f)**1.56
   left=x+(y-x)*(base-thickness)[:,None]
   right=x+(y-x)*(base+thickness)[:,None]
   pts=(grid>lo)&(grid<hi)
   v.path(pathxy(np.r_[left[pts],right[pts][::-1]],True),clr,0.,k*self.k)
  with v.at():
   v.clipshape(self.bound)
   # On the upstroke the cool underside occupies a greater fraction
   # of the visible fin. A pale edge is left at the narrowest point.
   dab(.214,.963,.206,.114,0xffffe1a6,.433)
   dab(.337,.918,.21,.058,WH,.823)
   dab(.081,.734,.876,.118,0xffc7dfff,.346)
def air(q,m,t,a):
 if len(m.outer)<2 or a<.002:return
 tip=m.outer[1][44]
 v=q.v
 peak=S(t,.642,1.09)*(1.-S(t,2.273,2.71))
 if peak<.002:return
 # Two wisps taking the last downstroke past the tail.
 for j in range(2):
  x,y=tip
  f=.5+.5*sin(4.31*t+j*1.8)
  x+=10.+32.*f+29.*j
  y+=9.+18.*j+7.*sin(6.*t+j)
  L=109.+61.*f-28.*j
  with v.at(x,y,L*.01,16.-17.*S(t,.77,1.86),1.):
   v.curve([(0.,0.),(29.,9.,66.,10.,100.,6.),
            (69.,12.+2.*f,31.,14.,0.,0.),()],C,a=peak*a*(.24+.25*f))
