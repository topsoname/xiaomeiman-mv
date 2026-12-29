"""Articulated profile, separate supporting hand and living fringe.
Both portrait and kitten still belong to the same piece of paper.
"""
from paper import *
from indicate import xy
import stagebody as st
from stagebody import local,project,Rxyz,vec,Bone,smooth
from acting_curves import Curve
import motion as mt
import pawelbow as paw
from breaksmile import BREATH
GAP=((578.,517.),(558.,502.),(548.,485.),(537.,461.),(501.,448.),(457.,440.),(424.,432.),(405.,406.),(359.,386.),(180.,360.))
SKIN=0xFFFEF1E1
INK=0xFF172747
neckline=shape((163.,-31.),(1580.,-31.),(1580.,563.),(1112.,579.),(1010.,539.),
 (946.,514.),(932.3,536.5),(895.,545.),(862.,554.),(827.,566.),(790.,577.),
 (779.,576.35),(767.,582.,755.,585.,734.,589.),(698.,596.),(639.,596.),(629.,571.),
 (620.5,552.),(618.,541.,608.,525.,597.,522.),(593.,519.),*GAP,())
outline=shape((163.,-31.),(1580.,-31.),(1580.,563.),(1068.,549.),(956.,524.),(927.,520.),
 (905.,518.),(883.,541.),(812.,545.),(766.,542.),(761.,540.,754.,536.,745.8,532.),(748.4,572.),
 (716.,592.),(668.,588.),(635.,578.),(626.3,546.4),
 (617.,536.,611.,528.,602.,523.),(599.,521.,599.,519.,595.,516.),*GAP,())
def upper(v,source):
 with v.at():
  v.clipshape(outline)
  v.c.drawImage(source,0.,0.,sampler('linear'))
 v.curve([(758.,514.),(763.8,519.8),(761.5,539.,764.3,542.,770.4,551.),
    (763.,544.4,756.6,538.5,749.6,537.1),(747.3,532.),()],INK)
 v.curve([(739.,527.),(750.,530.),(755.,541.9),(743.7,537.6),(739.,534.4),()],INK)
 v.curve([(595.85,515.4),(599.9,517.6,598.95,521.45,602.2,523.56),
    (612.4,529.95,620.28,539.42,628.81,550.33)],INK,4.58)

@lru_cache(1)
def smallsurface():
 return sk.Surface(96,64)
def exposure(t):
 rig=mt._rig('touch')
 c=smallsurface().getCanvas()
 c.clear(0)
 c.save()
 c.scale(1./16.,1./16.)
 from sunday import shirt
 rig.render(c,t,shirt(1),1536.,1024.,pm(C),sampler('linear'),False)
 c.restore()
 return rig.cel


# Positive pitch turns her chin up. Retain a little neck compression
# at the bottom of each laugh. The carrier is a separate camera move.
PITCH=Curve(196.836,0.,197.169,0.,197.266,.81,197.419,9.73,
      197.604,26.49,197.804,37.34,198.016,32.4,198.14,34.71,198.292,32.21,
      198.567,41.31,198.727,39.87,198.958,29.76,199.16,24.47)
CHEST=Curve(196.836,0.,197.115,0.,197.293,3.73,197.521,-.93,
            197.798,-4.38,198.021,1.67,198.287,3.72,198.62,-3.92,
            198.834,-2.44,199.116,2.72)
def atlas(t):
 d=PITCH(t)
 a=local(782.,418.,19.)
 u=d/37.
 return Bone(a,Rxyz(-3.*u,-6.*u,d),a+vec(56.,-34.,12.)*u+vec(0.,CHEST(t),0.))

# A traveling bend on the gust. Solve the response to her moving head
# once, independent of the time order in which the film is exposed.
@lru_cache(1)
def response():
 dt=1./480.
 t0=196.82
 times=t0+np.arange(1281)*dt
 p=np.array([PITCH(t)for t in times])
 r=np.array([0.,0.])
 v=r.copy()
 result=[]
 omega=np.array([19.7,15.8])
 loss=np.array([.54,.71])
 for a in p:
  v+=dt*(omega*omega*(a-r)-2.*loss*omega*v)
  r+=v*dt
  result.append(r.copy())
 return times,np.array(result)
def trail(t):
 tt,y=response()
 return np.array([np.interp(t,tt,r)for r in y.T])

def depth(x,y):
 bulge=1.-((x-770.)/326.)**2-((y-296.)/296.)**2
 f=1.-smooth(x,784.,1094.)
 z=f*(69.+123.*np.sqrt(.16+.84*np.maximum(0.,bulge)))-47.*smooth(x,788.,1399.)
 return local(x,y,z)
def aim(bone,x,y):
 return complex(*project(bone(depth(x,y))))
def fitted(v,bone):
 a=aim(bone,755.6,539.)
 b=aim(bone,907.,518.)
 # Common tangent to the loose curl and the far edge of the collar.
 # The neckline cuts through the ink, not across the white throat.
 e=aim(bone,760.,544.)
 unit=(e-a)/max(abs(e-a),.1)
 l3=784.22+579.8j
 l1=a+(l3-a)*.263+unit*3.4+2.
 l2=l3-(.49+.87j)*max(15.,abs(l3-a)*.262)
 r3=934.3+539.8j
 r2=921.8+535.5j
 r1=b+6.+6.j
 v.curve([xy(a-10.j),xy(aim(bone,836.,481.)),xy(b-3.j),xy(b),
          (*xy(r1),*xy(r2),*xy(r3)),(836.,613.),xy(l3),
          (*xy(l2),*xy(l1),*xy(a)),()],SKIN)
 v.curve([xy(a-9.-6.j),xy(a),(*xy(l1),*xy(l2),*xy(l3))],INK,6.52)
 v.curve([(777.5,569.9),(781.,575.7,778.3,577.,772.,581.9),
          (777.,579.7,784.8,590.,788.3,594.3),
          (786.8,581.4,785.4,575.5,777.5,569.9),()],INK)
 v.curve([xy(b-6.-8.j),xy(b),(*xy(r1),*xy(r2),*xy(r3))],INK,6.43)


class Profile(st.Material):
 def __init__(self):
  self.coord,self.faces=st.active_grid((296,0,1476,604),7.25)
  self.x,self.y=self.coord.T
  self.uv=[sk.Point(*p)for p in self.coord.tolist()]
  self.idx=self.faces.ravel().tolist()
  self.refarea=self.area(self.coord)
  self.points=depth(self.x,self.y)
  self.distance=np.maximum(0.,self.x-843.)
  self.L=np.arange(0.,max(self.distance)+6.,5.)
  self.flex=smooth(self.L,0.,396.)
  self.swing=smooth(self.L,172.,549.)
  self.mandible=(smooth(self.y+.098*(self.x-618.),497.,549.)*
     (1.-smooth(self.x,676.,735.))*smooth(self.x,531.,581.))[:,None]
 def line(self,t):
  p=PITCH(t)
  high,low=trail(t)
  # The local pitch must give back most of the head rotation. Some
  # high-frequency motion stays at the tips. Forward transport keeps
  # the strand length between adjacent stations exactly five units.
  air=4.42*np.sin((t-197.136)*9.17-.0072*self.L)*S(t,197.196,197.719)
  torque=1.23*p+.93*(p-high)+.34*self.swing*(p-low)
  bend=-np.deg2rad((torque+air)*self.flex)
  mid=(bend[:-1]+bend[1:])*.5
  path=np.stack([np.cos(mid),np.sin(mid)],axis=-1)
  return bend,5.*np.vstack([np.zeros(2),np.cumsum(path,axis=0)])
 def shape_at(self,t,bone):
  p=self.points.copy()
  u=self.distance
  l=self.L
  bend,line=self.line(t)
  slope=np.interp(u,l,bend)
  p[:,0]+=np.interp(u,l,line[:,0])-u-np.sin(slope)*(self.y-216.)
  p[:,1]+=np.interp(u,l,line[:,1])+(np.cos(slope)-1.)*(self.y-216.)
  placed=bone(p)
  jaw=bone.joint(local(739.,399.,87.),Rxyz(0.,0.,-6.19*BREATH(t)))
  return placed+self.mandible*(jaw(self.points)-placed)
 def draw_head(self,v,source,bone,t):
  pp=self.shape_at(t,bone)
  self.draw(v.c,pp,st.matte(source,upper),pm(C),sampler('linear'))
@lru_cache(1)
def profile():return Profile()
def live(v,t):
 bone=atlas(t)
 src=exposure(t)
 fitted(v,bone)
 paw.chest(v,src,neckline)
 profile().draw_head(v,src,bone,t)
 paw.curl(v,t)
