"""Ink and glaze the breath as several expanding, unconnected curls
and a few glints. The same glint which skimmed the whale's skin is
the centre of the little flower as it unfolds."""
from paper import *
from relay import pool,ray,tint
import blowsheet30 as d,breathingsea as b,oa_crown as crown
import voyage
from voyage_whale import pathxy
from indicate import turn
from oa_breach import pump
from cmath import phase
import numpy as np
oldair=b.breeze;oldbud=voyage.blossom;oldsky=voyage.night
ICE=0xff96d5ff;SILVER=0xffc9ebff;GOLD=0xffffc16a
def ribbon(v,points,w,col,a):
 if len(points)<3 or max(w)<.05 or a<.003:return
 tangent=np.gradient(points)
 n=1j*tangent/np.maximum(.013,np.abs(tangent))
 npart=n*w
 p=np.r_[points+npart,(points-npart)[::-1]]
 v.path(pathxy(np.c_[p.real,p.imag],True),col,.0,a)
def mist(v,t,j,c,F,r):
 k=t-1.113-d.RAYS[j][4]
 energy=S(k,.0,.092)*(1.-S(k,.293,.755))
 if energy<.001:return
 batch=list(d.stream(t,j,c))
 if not batch:return
 xy=np.array([z[0] for z in batch])
 age=np.array([z[3] for z in batch])
 u=np.array([z[2] for z in batch])
 near=np.linspace(.0,1.,len(batch))
 normal=np.gradient(xy);normal=1j*normal/np.maximum(.012,abs(normal))
 trend=np.clip((abs(xy-F)-r*1.181-5.)/30.,0.,1.)
 sep=1.-(1.-trend*trend*(3.-2.*trend))*S(r,3.,13.)
 series=d.RAYS[j][5]
 sca=(.878,1.05,.811,.746)[j]
 wind=series+2.65*t
 size=(10.+38.*age)*sca
 for n in range(0,len(batch),3):
  # A compact optical depth lobe at the head, thinning down the stem.
  q=xy[n]
  w=size[n]*(.964+.435*sin(wind+5.76*u[n])**2)
  h=w*(1.18+.33*cos(wind+16.*age[n]))
  density=energy*c.veil*S(age[n],.0,.211)*(.83+.31*cos(u[n]*21.+wind))
  if density>.004:
   pool(v,q.real,q.imag,w*1.41,h*1.47,SILVER,.057*density)
   if n<18:
    pool(v,q.real,q.imag,w*2.42,h*2.427,ICE,.027*density)
 flow=np.sin(np.pi*near)**.64
 tide=(.75+.25*np.sin(age*29.+wind))
 width=(2.41+.439*size)*flow*tide*sep*S(k,.033,.241)
 # Cavities break the blade of the mist into shorter travelling patches.
 depth=(.89+.11*np.cos(27.*age+2.6*u+wind))
 pos=xy+.251*normal*width*np.sin(2.84*u+wind)
 ribbon(v,pos,width*1.034*depth,SILVER,c.ink*energy*.179)
 if c.hand:
  q=(.53+.41*np.cos(6.3*near-7.*k+series))*width
  ribbon(v,pos-.142*normal*width,q*.43,ICE,.236*energy*c.hand)
 for side in (0,1):
  w=np.maximum(.0,np.cos(13.2*near-.74*wind+side*2.7))**1.15
  rr=width*(.102+.072*side)*w
  path=xy+width*normal*(.478 if side else -.347)
  ribbon(v,path,rr,C,c.ink*energy*(.307 if side else .527))
def orb(v,p,r,spin,t,c):
 # Three sparks continue the rotation into the hand shot. They take
 # over only as the last of the fine droplets has left the flower.
 for j in range(3):
  h=S(t,1.587+j*.139,2.187+j*.096)
  if h<=.001:continue
  x,y=pt(p.real,p.imag,r*(1.48+.738*(1.-h)),spin+120*j+19.*(1.-h))
  v.star(x,y,r*(.14+.09*cos(radians(spin)+j))*h,P,h,9.,1.2)
# (arm, release delay, lift, lateral impulse, depth, radius, drag life)
FLECKS=(
 (1,.019,.974,62.,-16.,4.55,.861),(1,.047,1.03,-58.,73.,2.41,.613),
 (0,.061,.997,-97.,57.,5.33,.776),(2,.086,.942,84.,77.,4.12,.651),
 (0,.093,.872,-107.,-56.,2.03,.764),(0,.152,.827,14.,22.,3.71,.619),
 (2,.141,1.031,-86.,18.,3.51,.719),(1,.176,.941,-17.,-84.,4.15,.637),
 (3,.096,1.018,147.,-19.,5.46,.772),(3,.144,.914,165.,68.,2.83,.773),
 (0,.221,.987,87.,16.,5.,.81),(0,.241,1.016,127.,65.,2.336,.744),
 (2,.227,.971,11.,-58.,4.49,.719),(1,.295,.972,-72.,38.,4.31,.619),
 (2,.318,.812,174.,34.,3.85,.621),(3,.316,.938,207.,94.,5.15,.652),
 (3,.345,.891,177.,28.,2.18,.577),(0,.339,.931,-37.,83.,3.36,.597),
 (2,.399,.936,-12.,27.,3.26,.588),(0,.401,.897,48.,25.,2.31,.587))
def bead(v,t,i,m,c,F,r):
 j,o,up,bias,h,s,life=m
 e=1.11+o+d.RAYS[j][4]*.67
 u=(t-e)/life
 if u<=0. or u>=1.:return
 p,z=d.move(t,e,j,c,bias,up,h,650.)
 q,_=d.move(t-.006,e,j,c,bias,up,h,650.)
 sep=S(abs(p-F)-max(r*1.218,8.*(1.-S(t,1.48,1.64))),13.,44.)
 amp=S(u,.0,.196)*(1.-S(u,.393,.99))*c.dew*sep
 if amp<.01:return
 d0=s*(.427+.573*amp)*(1.+z/2751.)
 ratio=min(1.76,1.+abs(p-q)*.234)
 with v.at(p.real,p.imag,d0,degrees(phase(p-q))):
  v.oval(.0,.0,1.94*ratio,1.95/ratio**.456,ICE if i%3==0 else C,amp)
  if s>4.1:v.oval(.27,.206,1.05,.638,WH,amp*.828)
 if i in (2,6,8):
  a=min(1.,amp*c.stars*pump(u,.097,.312,.771))
  if a>.002:
   ray(v,p.real,p.imag,min(16.,d0*(.815+1.437*a)),a,18.-17.*u,1.13)
def carry(v,t,F,r,c):
 if t>1.81:return
 a=d.pump(t,1.0425,1.133,1.843)
 z=event(t,1.0425,.18)if t<1.1325 else (1.-S(t,1.1325,1.236)*.303)*(1.-S(t,1.388,1.674))
 warm=d.pump(t,1.1325,1.389,1.689)
 if z<.001:return
 x,y=F.real,F.imag
 center=S(t,1.21,1.48)
 u=S(t,1.26,1.63)
 pool(v,x,y,41.+22.*u,55.,GOLD,.368*warm)
 angle=-22.+47.*event(t,1.0425,.18)if t<1.1325 else 25.+47.*center
 peak=27.*(1.-S(t,1.1325,1.236)*.303)*(1.+(c.seed-1.)*S(t,1.133,1.271))
 narrow=1.-S(t,1.318,1.518)
 ink=mix(P,0xffff6a35,center)
 g=peak*narrow
 v.star(x,y,g,ink,1.,angle,1.48-.263*u)
 core=peak*(4./9.-.151*S(t,1.19,1.426))*(1.-S(t,1.291,1.542))
 v.star(x,y,core,C,1.,angle,1.48-.25*S(t,1.139,1.29))
 if t<1.46:
  g=4.56*pump(t,1.229,1.396,1.54)
  v.dot(x,y,g,C)
def spangle(v,t,r):
 bright=1.-S(t,1.388,1.576)
 g=8.333*bright*(1.-.413*S(t,1.369,1.444))
 v.star(.0,.0,g/r,C,1.,25.+47.*S(t,1.21,1.48),1.23)
def exhale(v,t,density=.79):
 if not 1.1325<t<2.941:return oldair(v,t,density)
 c=look
 F,r,_=d.seed(t,c)
 if v.t<167.72:crown.breath(v,t)
 if t<2.071:
  for j in (0,1,2,3):mist(v,t,j,c,F,r)
 for j,info in enumerate(FLECKS):bead(v,t,j,info,c,F,r)
 carry(v,t,F,r,c)
 if c.hand>.0 and t<=1.42 and r>.15:rendering(v,t,c,F,r,d.seed(t,c)[2])
def plain(v,t,c,p,r,h):
 v.flower(p.real,p.imag,1.106*r,C,C,h)
 v.flower(p.real,p.imag,r,R,C,h)
def petal(v,x,y,rad,spin,tip=None):
 if not 167.56<v.t<169.207:return oldbud(v,x,y,rad,spin,tip)
 t=v.t-d.START
 q,r,h=d.seed(t,look)
 crown.held(v,q.real,q.imag,r)
 orb(v,q,r,h,t,look)
 rendering(v,t,look,q,r,h)
class Shade:
 # The old star underneath the flower completes a twinkle and
 # recedes before it can touch the white perimeter of the button.
 def __init__(self,v,f,r,k):
  self.v=v;self.f=f;self.r=r;self.k=k
 def dot(self,x,y,r,col,a):
  gap=abs(complex(x,y)-self.f)-1.106*self.r
  h=S(gap,10.+r,53.+r)
  gain=1.-(1.-h)*self.k
  if gain>.005:self.v.dot(x,y,r*(.575+.425*gain),col,a*gain)
 def star(self,*args):return self.v.star(*args)
def sky(v,t,xshift=0,yshift=0,clr=C,amount=1,avoid=()):
 if 168.124<v.t<169.221 and xshift<0:
  w=S(v.t,168.124,168.248)*(1.-S(v.t,168.813,169.207))
  z,r,h=d.seed(v.t-d.START,look)
  return oldsky(Shade(v,z,r,w),t,xshift,yshift,clr,amount,avoid)
 return oldsky(v,t,xshift,yshift,clr,amount,avoid)
def configure(index,draw=plain):
 global look,rendering
 if not index:
  b.breeze=oldair;voyage.blossom=oldbud;voyage.night=oldsky
  return
 look=d.STUDIES[index]
 rendering=draw;b.breeze=exhale;voyage.blossom=petal;voyage.night=sky
def install():configure(1)
