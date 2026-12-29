"""The five-lobe clasp rotates in her head frame between cel cameras.
Orthographic projection from Primrose02.blend, counter-signed at both holds.
"""
from paper import *
from carmine26 import read,at,facet
from petalglass26 import geometry,extract,tips,ellipse
from contextlib import contextmanager
import twinpin26 as flower,nacre6_cut as ink
from arcface import RED
def load():
 q=read('Primrose02-light.json','aa7b6c95b28d09790bae31a126c88027086f789a404837d45b760da7d158af12')
 r=read('Primrose02-petals.json','8132ea2fa06284969f07e862be35fdc392085a716afe9fd277df72fbc6138bf5')
 s=read('PrimroseSeat02.json','11ddc016d6d4ef94eb767226395b346c5f406fcbed0fc8f75951ca56f0d9ca11')
 angles=np.array([q[str(i)]for i in range(11656,12096)])
 base=np.array([geometry(r[str(i)]) for i in range(11932,11953)])
 seats=np.array([s[key]['centre']for key in ('11932','11952')])
 delta=np.array([s[key]['knots']for key in ('11932','11952')])-base[[0,-1]]
 return angles,base,seats,delta
class MotionPaper:
 # Keep the loose locks and twin ink reflections separated from the
 # temporary layout mark. No texture transformation takes place here.
 def __init__(self,v):self.v=v
 def __getattr__(self,k):return getattr(self.v,k)
 @contextmanager
 def at(self,*a,**kw):
  if len(a)>=2 and 1433.42<a[0]<1434. and 372.9<a[1]<373.81:
   with self.v.at(*a,**kw):
    self.v.c.clipRect(sk.Rect.MakeEmpty())
    yield
  else:
   with self.v.at(*a,**kw):yield
def pose(u,w):
 p=at((11932.+20.*u)/60.,base,11932)
 p=p+delta[0]+w*(delta[1]-delta[0])
 cen=seats[0]+w*(seats[1]-seats[0])
 return cen,p
feet=np.float64([[[-31.,48.4],[36.,50.7],[110.,46.4],[180.2,53.],[250.5,46.7]],
                [[-32.5,58.],[37.2,62.7],[107.3,57.5],[183.8,61.],[251.5,61.]]])
def foot(pts,w):
 # Weld the five visible lobes just short of the notch on each side.
 # A common tangent connects the projected ellipse to each seam.
 spec=feet[0]*(1.-w)+feet[1]*w
 z=spec[:,1]*np.exp(1j*np.deg2rad(spec[:,0]))
 p=np.column_stack([z.real,z.imag])
 e=ellipse(pts)
 d=pts[:5,:2]
 def anchor(i,x):
  q=np.linalg.solve(e[i],x-d[i])
  s=q@q
  if s<1.:return x
  a=q/s
  b=np.array([-a[1],a[0]])*np.sqrt(s-1.)
  a1=d[i]+e[i]@(a+b);a2=d[i]+e[i]@(a-b)
  return max((a1,a2),key=lambda q:q@q)
 points=[]
 for i in range(5):
  points.extend([tuple(p[i-1]),tuple(anchor(i,p[i-1])),tuple(d[i]),tuple(anchor(i,p[i]))])
 return shape(*points,())
def draw(f):
 v=f.v;t=flower.clock
 centre,pts=pose(f.u,f.w)
 ax,degs=extract(pts)
 with v.at(*centre):
  v.path(foot(pts,f.w),mix(0xffff5638,RED,f.w))
  for i in range(6):
   with v.at(pts[i,0],pts[i,1],1.,degs[i]):
    v.oval(.0,.0,ax[i,0]*2.,ax[i,1]*2.,(mix(0xffff5638,RED,f.w) if i<5 else f.skin))
  power=.817-.037*f.w
  # Keep the bright enamel inside the five measured edges.
  facet(v,t,at(t,lights,11656),tips(pts),2.*ax[-1],power)
def install():
 global lights,base,seats,delta
 if getattr(ink.Turn,'_sunward26',False):return
 ink.Turn._sunward26=True
 lights,base,seats,delta=load()
 flower.keys=lights
 prev=ink.Turn.fringe
 def fringe(f):
  v=f.v
  try:
   f.v=MotionPaper(v)
   prev(f)
  finally:f.v=v
  draw(f)
 ink.Turn.fringe=fringe
