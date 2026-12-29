"""The registered clasp. A painted backing, five cupped lobes pressed
from the original drawing and a single cream button on their common post."""
from paper import *
from motion_eyes import _surface
import shore9_enamel as nail,waterglass40 as art
import motion
from indicate import xy
from functools import lru_cache
DARK=0xff142342
MID=0xff1b2e4f
import shore9_scene as entry
@lru_cache(1)
def flower():
 path,center,dia,tips,r=nail.gauge(False)
 b=np.asarray(xy(center))
 p=sk.Path(path);p.offset(-center.real,-center.imag)
 return p,center,b,dia,tips,r
def transform(m,c):
 return sk.Matrix.MakeAll(m[0,0],-m[0,1],c[0],-m[1,0],m[1,1],c[1],0.,0.,1.)
def base(v,a):
 p=nail.gauge(False)[0]
 v.path(p,DARK,6.16,a)
 v.path(p,DARK,.0,a)
def foreground(v,t,k,g):
 if not k or g<.001:return
 # The lock above the brow turns underneath the pin at its leading edge.
 weight=art.bell(t,124.37,124.84,125.36)+.61*art.bell(t,125.03,125.584,126.26)-.45*art.bell(t,126.42,127.15,127.67)
 shift=2.4*weight
 if k>=7:
  # Carry two tapering cream streaks already painted in the bob under the
  # clip. Let one dark lock fall across a few pixels of the far petal.
  f=[.0,.3,.748,.0,.0,.26,.11,.08][k-7]
  if k not in (8,11):
   v.curve([(676.,156.),(689.,159.,704.,162.,720.,162.3),
       (728.,162.85,734.+shift,163.03+f,739.+shift,162.5+f),
       (731.,164.44+f,714.,166.04,694.,162.0),
       (687.,160.,683.,158.8,676.,156.),()],0xfff9f2e2,a=.98*g)
  if k in (8,9,10,11,12,14):
   x,y=[(0.,0.),(704.,249.),(707.,248.),(706.,246.46),(716.,248.),(714.,249.),(0.,0.),(709.,248.16)][k-7]
   along=1.31 if k in (8,11) else .81
   v.curve([(611.,173.),(629.,219.,660.+shift,240.+f*4.,x,y),
     (665.+shift,244.+f*4.+along,630.,227.,611.,173.),()],0xff142343,a=.94*g)
   if k not in [8,9,11]:
    v.curve([(625.,201.),(645.,225.,655.,235.,690.+shift,245.7),
       (663.,239.,643.,229.,625.,201.),()],0xff74869e,a=.501*g)
  if k in (7,8,10,13,14):
   drift={7:0.,8:2.46,10:-1.63,13:2.7,14:1.67}[k]
   y=291.+drift
   v.curve([(636.,247.),(665.+shift,278.2,699.,y,747.,297.+drift),
         (707.,293.+drift,666.+shift,278.,636.,247.),()],0xff132341,a=.927*g)
   v.curve([(637.,249.),(649.,261.,678.,284.6+drift,714.,293.+drift),
       (680.+shift,287.+drift,658.,269.,637.,249.),()],0xff657d9a,a=.587*g)
  return
 if k in [1,5]:
  o={1:.47,5:2.39}[k]
  v.curve([(594.,155.),(616.,205.,660.+shift,244.+o,725.,253.+o),
     (670.+shift,243.+o,626.,206.,594.,155.),()],0xff122240,a=.947*g)
  v.curve([(613.,185.),(623.,203.,653.,232.+o,694.+shift,243.+o),
     (666.,237.+o,631.,211.,613.,185.),()],0xff8995a1,a=.417*g)
 if k in [2,4]:
  y0={2:9.54,4:8.152}[k]
  v.curve([(616.,204.),(634.,251.,701.,288.+y0,774.+shift,298.+y0),
    (716.,293.+y0,640.,267.,616.,204.),()],0xff14223f,a=.985*g)
  v.curve([(616.,211.),(640.,259.,670.,272.+y0,711.+shift,287.+y0),
    (672.,277.+y0,639.,263.,616.,211.),()],0xff627ba4,a=.66*g)
 if k in [3,4,6]:
  drag={3:-2.12,4:2.41,6:1.23}[k]
  v.curve([(603.,107.),(667.,133.,683.+shift,160.+drag,754.,168.+drag),
    (687.+shift,165.+drag,670.,136.,603.,107.),()],0xff142440,a=.956*g)
  v.curve([(612.,111.),(642.,126.,670.+shift,146.+drag,717.,159.+drag),
    (674.+shift,150.+drag,653.,133.,612.,111.),()],0xff9aaabc,a=.41*g)
def coat(v,t,d,pose=art.plot):
 q=art.pop[d]
 envelope=S(t,124.123,124.214)
 if envelope<=.0:return
 blend=envelope<1.
 if blend:
  v.c.saveLayerAlpha(sk.Rect.MakeLTRB(530.,81.,947.,378.),round(255*envelope))
 envelope=1.
 m,L,h=pose(t,q)
 path,center,b,dia,tips,r=flower()
 base(v,envelope)
 k=art.rise(t,124.19,124.684)
 half=L+np.array([.0,.0,1.]);half/=np.linalg.norm(half)
 T=m.T@L;H=m.T@half
 ray=complex(T[0],-T[1]);ray/=max(.0001,abs(ray))
 warm=art.bell(t,126.642,127.108,127.671)
 gloss=q.light*(.756+.119*warm)*envelope*(1.-.667*S(t,127.337,127.757))
 # Cast a compact shadow tangent to the lock, entirely outside the red.
 tilt=m.copy()
 c=b+np.array([m[0,2],-m[1,2]])*1.82*h
 w=min(.73,gloss*(.41+.067*warm))
 rim=m.copy();rim[:,:2]+=np.outer(L,-m[2,:2])*.045
 with v.at():
  v.c.concat(transform(rim,c+np.array([-L[0],L[1]])*(8.37+7.44*h)))
  v.path(path,0xff07112c,a=w)
 with v.at():
  v.c.concat(transform(tilt,c))
  v.path(path,0xfffa523b,a=envelope)
  nail.edge(v,path,.088*r*ray,0xffbb2621,.498*gloss)
  nail.edge(v,path,-.048*r*ray,0xffffb960,.676*gloss)
  z=complex(H[0],-H[1])*.564+ray*(.123+.069*h)
  if d>=8:z=complex(H[0],-H[1])*.492+complex(L[0],-L[1])*(.214+.115*h)
  nail.facets(v,path,.0j,tips,z,.979*gloss,.24)
  with v.at(2.48*h*T[0],-2.48*h*T[1]):
   v.dot(.9,1.676,17.88,0xffaf271d,gloss*.51)
   v.oval(0.,0.,*dia,C,envelope)
   nail.bead(v,.0j,dia,ray,z,gloss)
 foreground(v,t,q.strand,k)
 if blend:v.end()
def apply(style=5,pose=art.plot):
 previous=motion.animate_face
 if getattr(previous,'_harborside40',False):return
 existing=entry.paint
 def old(ink,t,small,mode,gain):
  if not small and 124.123<t<127.872:gain*=1.-S(t,124.123,124.214)
  return existing(ink,t,small,mode,gain)
 entry.paint=old
 def touch(name,t,out,outside,mirrored=False):
  previous(name,t,out,outside,mirrored)
  if name!='touch' or not 124.121<t<127.872 or outside(550.,99.,907.,356.):return
  s=_surface(out)
  coat(Paper(s.getCanvas(),t),t,style,pose)
  s.flushAndSubmit()
 touch._harborside40=True
 motion.animate_face=touch
def install():apply(14)
