"""A light study with three daylight levels.
The sunlight on the roofs, backlighting of the walls and neighbouring
buildings come from the two cameras and four visibility fields of the rig."""
from paper import *
from pathlib import Path
from functools import lru_cache
import numpy as np,hashlib
import marzipan235 as sets
import morninglane235 as drawing
import promenade235 as arch
WARM=0xffffe3ab;EDGE=0xffffeebf;CLEAR=0xffeaf5fd
SALT=0xff547cb2
SKY0=0xffabcbe3
rig=Path(__file__).parent/'blender'/'LittleDawn01-shade.npz'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
signature='5b1ee647119a01705ce836fa0c6567051b030bb56a9135a803973d5c9e0377b0'
@lru_cache(maxsize=2)
def model(early):
 assert sha(rig)==signature
 with np.load(rig,allow_pickle=False)as s:
  assert s['study'].item()=='R'
  assert np.max(s['gate'][:,2])<.001
  ptr,lux,xyz=s['ptr'],s['lux'],s['world']
  groups=arch.scene('R',early)
  n=0;order=[]
  for i,m in enumerate(groups):
   a=m.site;cells=[]
   for name,p in m.faces:
    face=xyz[ptr[n]:ptr[n+1]]
    assert np.max(abs(face-p))<1.e-7 and s['building'][n]==i
    sky=tuple(float(r)for r in lux[n])
    rgb=sets.stripe(a,name,early)
    cells.append((name,int(ptr[n]),int(ptr[n+1]),sky,rgb))
    n+=1
   order.append((m,tuple(cells)))
  assert n==len(lux)
  k=arch.F/xyz[:,1]
  home=960.+k*xyz[:,0]
  y=arch.h0(early)-(xyz[:,2]-arch.crane(early))*k
  return order,home,y,k
def shade(n,c,a,z,b,factor,band):
 sky=lerp(z[0],z[1],b) if b>=0. else z[2]
 ice=z[3]
 mica=factor*(1. if band else .55)
 if n in ('roof','roof_e','slope','ridge'):
  if a.color=='tile':
   return mix(c,0xffff9261,sky*mica*.65)
  if a.color=='dark':
   return mix(c,SALT,sky*mica*.537)
  return mix(c,EDGE,sky*.33*mica)
 if n=='wall_e':
  col=mix(c,0xff5287ca,(1.-ice)*.712*mica)
  return mix(col,EDGE,(.18*ice+sky*.29)*mica)
 if n in ('shade','brick_e'):
  return mix(c,0xffadcdea,(.163*ice+.267*sky)*mica)
 if n=='wall':
  if a.band==2 or a.style=='alto':
   return mix(mix(c,0xffeef2f8,.64*(1.-ice)*mica),EDGE,.245*sky*mica)
  return mix(c,PAPER,.23*mica*ice)
 if n.startswith('lip') or n=='pane' or n=='arch':
  return mix(c,0xff739ac5,mica*.307*ice)
 return c
PAPER=0xfffff2db
def blade(v,pts,idx,w,col,g):
 i,j=idx
 v.line(*pts[i],*pts[j],col,w,g)
def terrace(v,a,name,pts,z,b,factor):
 if a.band==0:return
 direct=lerp(z[0],z[1],b) if b>=.0 else z[2]
 sun=direct*factor
 if name=='wall' and len(pts)==4:
  x,y=pts[3];X,Y=pts[2];d=5.3 if a.band==2 else 3.2
  if a.style in ('loft','hip','alto'):
   v.poly([(x,y+1.),(X,Y+1.),(X,Y+d+1.),(x,y+d+1.)],0xff516797,0.,(.194+.111*(1.-z[3]))*factor)
 if name=='wall_e' and len(pts)==4:
  x,y=pts[3];X,Y=pts[2];d=5.3 if a.band==2 else 3.7
  if a.style in ('loft','hip','alto'):
   v.poly([(x,y+1.),(X,Y+1.),(X,Y+d+1.),(x,y+d+1.)],0xff4161a4,0.,(.312+.066*(1.-z[3]))*factor)
 if name=='roof' and a.style=='alto':
  blade(v,pts,(1 if a.x<960. else 0,2),2.1,EDGE,.86*sun)
 if name=='roof' and len(pts)==4:
  blade(v,pts,(2,3),1.9,EDGE,.64*sun)
 if name=='slope':
  blade(v,pts,(2,3),2.2,EDGE,.782*sun)
 if name=='roof_e' and a.style=='alto':
  blade(v,pts,(1,2),1.95,EDGE,.681*sun)
 if name.startswith('lip_t'):
  blade(v,pts,(0,1),1.7,WARM,.942*sun)
 if name=='shade' and a.band>=2 and z[3]>.51:
  blade(v,pts,(2,3),2.27,WARM,.766*factor*z[3])
def juniper(v,u,early,m,weight):
 a=m.site
 # Lift the lower third gently with the wind; the point of growth stays put.
 def pt(x,y,z):
  return arch.view(m.world(x,y,z),u,early)
 def bush(x,z,s):
  x0,y0=pt(x,-2.,z)
  ph=.4*a.x+3.4*v.t
  swing=.056*sin(ph)
  with v.at(x0,y0,s):
   line=[(-46.,44.),(-45.,11.),(-47.,6.,-44.,-1.,-35.,-.5),
    (-38.,-12.,-23.,-19.,-16.,-12.),
    (-12.+swing,-24.,6.+swing,-27.,10.,-13.),
    (20.,-21.,32.,-13.,29.,-6.),(36.,-7.,42.,-3.,40.,3.),
    (46.,4.,48.,14.,45.,44.),()]
   v.curve(line,0xff79aad7)
   up=[(-45.,15.),(-39.,10.,-37.,9.,-31.,10.),
     (-30.,5.,-20.,-1.5,-12.,3.),(-8.,-3.,4.,-7.,10.,1.),
     (13.,-2.,26.,-5.,29.,6.),(41.,8.,45.,14.,46.,25.),(46.,48.),(-45.,48.),()]
   v.curve(up,0xff547fc1)
   if weight>1.:
    for dx,dy in ((-12.,-5.),(-6.,-13.),(18.,-9.)):
     v.curve([(dx,dy),(dx+1.,dy-6.,dx+2.,dy-7.,dx+9.,dy-6.),
              (dx+8.,dy-3.,dx+5.,dy+1.,dx,dy),()],0xffdaecf4,0.,.9)
 x0,yy=pt(0.,.0,-11.)
 def trunk(left,right,wind,height,c):
  def q(x,t):
   return pt(x+wind*max(t,0.)**2,10.,-(1.-t)*height)
  c0=lerp(left,right,.39)
  path=[q(left,-2.81),q(left,-.073),
   q(1.034*left,.453)+q(.66*left,.956)+q(c0,1.),
   q(.59*right,1.011)+q(1.065*right,.521)+q(right,-.127),
   q(right,-2.81),()]
  v.curve(path,c)
 w=.5*a.w
 wind=1.72*sin(2.34*v.t-a.x*.062)
 trunk(-w,w,wind,a.r,0xff6699ce)
 trunk(-w,.32*w,wind,.949*a.r,0xff4478b5)
 if a.key=='tree04':
  bush(8.,-147.,1.19)
 if a.key=='tree02':
  bush(21.,-101.,.74)
 if a.key=='tree00':
  bush(-7.,-95.,.882)
 if a.key=='tree06':
  bush(-16.,-125.,1.09)
def draw(v,u,style):
 t=v.t;early=t<10.
 b=S(t,4.337,6.736)if early else -1.
 orders,x,y,k=model(early)
 pts=np.column_stack((x-arch.cam(u)*k,y)).tolist()
 factor,edge,*plant=style
 for m,cells in orders:
  a=m.site;dx=(u-.605)*a.spot
  l=a.x-dx
  if not -216.<l<2164.:continue
  if a.style=='cypress':
   if plant:juniper(v,u,early,m,plant[0])
   else:sets.hedge(v,u,early,m)
   continue
  for n,left,right,z,rgb in cells:
   pos=pts[left:right]
   if min(pt[1] for pt in pos)>965.:continue
   color=shade(n,rgb,a,z,b,factor,a.band)
   v.poly(pos,color)
   if edge:terrace(v,a,n,pos,z,b,edge)
levels={'U':(.57,.643),'V':(1.,1.),'W':(.897,.0),'X':(1.47,1.18),'Y':(.776,.862,1.),'Z':(.681,.812,2.)}
def seaside(v,u):
 if drawing.pick not in levels:return sets.focus(v,u)
 draw(v,u,levels[drawing.pick])
 return True
def install():
 drawing.village=seaside
 drawing.install()
