"""Draw a small number of deliberate lines on the two measured cotton
surfaces. The cuff boundary, underlying skin and neck are the existing cel.
All coordinates except the old handoff are in material space, not pixels."""
from functools import lru_cache
from pathlib import Path
import numpy as np,hashlib
from scipy.interpolate import CubicSpline
import nautical as suit,whitesail as coat
import shore10_fold as pleat
from handlight import xy,direction,INK,pairwise as A
from paper import S,sat,lerp,shape
root=Path(__file__).resolve().parent
disk=root/'blender'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(1)
def gesture():
 label='RiceCotton01'
 p=disk/(label+'-records.npz')
 assert sha(p)=='499d89cb529f0e8940487918c8ee970b0e4bdad0299ae61f5abb522352dcce49'
 cap=disk/(label+'-cap.npz')
 with np.load(p,allow_pickle=False)as rec,np.load(cap,allow_pickle=False)as a:
  assert sha(cap)==rec['model'].item()
  assert rec['error'][0]<.001
  shell=disk/'CottonAir01-dress.npz'
  assert sha(shell)==a['input'].item()
  for nm in('raw','quiet'):
   k='16'if nm=='quiet'else str(a['model'].item())
   d=disk/('Cambric'+k+'-trial.npz')
   assert sha(d)==a[nm].item()
   with np.load(d,allow_pickle=False)as tr:
    assert tr['source']==a['input']
  f=a['frames']
  y=a['uv'].astype(float)
  uv=y[...,0]+1j*y[...,1];signals=a['signals']
  return CubicSpline(f,uv,axis=0),CubicSpline(f,signals,axis=0)
def cubic(t):
 j=min(13,max(0,int(t)))
 u=t-j;v=u*u;w=v*u
 return (max(0,j-1),j,j+1,min(14,j+2)),(-.5*u+v-.5*w,1.-2.5*v+1.5*w,.5*u+2.*v-1.5*w,.5*w-.5*v)
def cloth(t,s):
 i=0 if s<0 else 1
 loc,amount=gesture()
 mesh=loc(t*60.)[i]
 dist,ratio,fall,wind,reach=amount(t*60.)[i]
 def point(u,v):
  assert -.001<=u<=14.001 and -.001<=v<=14.001,(u,v)
  x,wx=cubic(u);y,wy=cubic(v)
  return sum(wx[d]*sum(wy[j]*mesh[r,c]for j,c in enumerate(y)) for d,r in enumerate(x))
 # The upper sleeve straightens before the short fold at its lip rests.
 taut=S(dist,192.,248.)
 react=.58*S(ratio,.834,.891)+.42*S(reach,133.,166.)
 return point,taut,react,fall,wind
def handoff(sl):
 u=sl.u;n=sl.n;r=sl.r;s=sl.a.s;F=sl.F
 b,j=sl.mount,sl.join;top,bot=sl.top,sl.bottom
 q=F(s*182.5,502.-3.12*r,29.)
 p1=j+u*6.+n*1.4
 y=lerp(F(232.*s,547.,43.),lerp(top,b,.478)+n*(-57.+7.*r),.943*r)
 m=lerp(q,p1,.677)+s*(7.41-3.13*r)
 edge=lerp(j,bot,.467)
 return [(q,m,p1,4.57),(y,lerp(y,p1,.557)+17.*s+7.j,p1,5.44),(j+u*7.,lerp(j,edge,.32)+n*7.32,edge,2.08+2.23*r)]
def pattern(sl):
 s=sl.a.s;t=sl.a.g.t
 P,T,R,H,V=cloth(t,s)
 gust=sat((V-.31)/5.71)
 ease=H/6.
 early=S(t,205.811,206.72-.049*s)
 # Each fold is redrawn on the material. The shorter companion
 # travels above the long crease on one side, below it on the other.
 if s<0:
  fine=(P(2.05+.42*R,3.74-.65*T),P(1.41,7.42-.31*gust),P(.49,9.97+.14*H),.0)
  body=(P(5.51+.68*R+.42*gust,5.61-1.69*T+.069*H),P(4.43+.415*gust,8.15+.115*H),P(.35,12.28+.07*R),5.12+.565*R)
  low=(P(.28,13.02),P(2.06+.38*R,10.57+.62*R),P(5.03+.74*R,11.57+.38*ease),2.86+.51*R)
 else:
  fine=(P(2.48+.23*R,3.86+.25*ease),P(1.99+.31*R,7.11+.081*H),P(.57,10.68+.064*H),3.36+.28*R)
  body=(P(6.2+.987*R,6.27-1.51*T+.044*H),P(5.04+.32*gust,8.61+.066*H),P(.716,11.78+.043*H),5.37)
  low=(P(.36,12.84),P(2.68+.65*T,10.03+.56*R),P(6.17-.4*ease,12.57+.34*ease),.0)
 guides=[tuple(lerp(a,b,early)for a,b in zip(x,y))for x,y in zip(handoff(sl),(fine,body,low))]
 return guides,early,gust,ease
def light(v,sl,lines,gain,wind,fall):
 s=sl.a.s
 p,q,r,ink=lines[1]
 # A single cut of reflected light on the hollow side of the fold.
 e=direction(r-p)*(-s*1j)
 y=lerp(q,r,.29)
 w=6.3+fall*3.8+2.6*(1.-wind)
 peach=0xfff6c5a6
 amount=.392
 v.curve([xy(p),A(lerp(p,q,.711),lerp(r,q,.71),r),
    A(y+e*w,lerp(p,q,.85)+e*(.67*w),p),()],peach,0,amount*gain*sat(ink/2.5))
 a,b,c,ww=lines[2]
 if ww>=.01 and sl.a.s<0:
  pt=sl.join
  v.curve([xy(pt),A(lerp(a,b,.795),lerp(c,b,.614),c),
    A(c-sl.u*(15.+3.*fall)-sl.n*7.,pt+sl.u*11.-sl.n*7.8,pt),()],peach,0,gain*.31*sat(ww/2.))
def draw(v,sl):
 s=sl.a.s;u=sl.u;n=sl.n;r=sl.r
 b,j=sl.mount,sl.join
 top,bot=sl.top,sl.bottom
 d=sl.radius2
 v.path(sl.skin,coat.CLOTH)
 v.path(shape(xy(b),sl.arc,sl.near,sl.fold),INK,3.06)
 lines,weight,gust,fall=pattern(sl)
 with v.at():
  v.clipshape(sl.skin)
  light(v,sl,lines,weight,gust,fall)
  hem=lerp(51.,45.33,r)
  a0=top-u*(hem-9.)+14.*n
  a1=bot-u*(hem+1.)-9.*n
  if weight>.0:
   # A small rim falls on the fabric under the turn of the cuff.
   m=a0-u*(d*1.35+2.4);h=a1-u*(d*1.51+7.4)
   lip=5.13+1.97*fall
   v.curve([xy(a0),A(m,h,a1),A(h-u*(lip+3.12),m-u*(.48*lip),a0),()],0xfff6c6a5,0,.338*weight)
  v.curve([xy(a0),A(a0-u*(d*1.35+2.4),a1-u*(d*1.51+7.4),a1)],INK,2.64)
  for x in lines:
   if x[-1]>.001:coat.pencil(v,*x)
def install():
 if getattr(suit.Sleeve,'_pressed44',False):return
 previous=suit.shirt
 assert previous.__module__=='shore10_fold'
 def fitted(v,f):
  if f.g.t<=205.811:return previous(v,f)
  if pleat.START<f.g.t<pleat.STOP:v=pleat.Receiver(v,f)
  return shirt(v,f)
 suit.shirt=fitted
 class Cap(suit.Sleeve):
  _pressed44=True
  def sleeve(self,v):
   if self.a.g.t<=205.811:return super().sleeve(v)
   draw(v,self)
 suit.Sleeve=Cap

from whitesail import NAVY,CLOTH,skirt,air
def shirt(v,f):

 # The folds do not travel across the waist seam.
 b=f.g.breath
 r=f.stage
 t=f.g.t
 sway=air(t)[1]-.27
 def p(x,y):
  return f(x+2.1*sway*S(y,565.,758.),y-3.1*b*S(y,781.,644.),37.)
 def h(x,y):return xy(p(x,y))
 def path(l):
  return shape(*[tuple(c for j in range(0,len(u),2) for c in h(*u[j:j+2]))for u in l])
 skirt(v,f)
 blouse=path([(-180.,511.),(-92.,511.,86.,521.,173.,514.),
   (163.,584.,156.+4.*r,678.,149.,733.),(147.,780.,160.,797.,145.,816.),
   (133.,833.,112.,828.,103.,832.),(32.,836.,-54.,836.,-143.,832.),
   (-179.,838.,-196.,823.,-190.,801.),(-181.,772.,-180.,741.,-184.,695.),
   (-179.,621.,-197.,533.,-189.,492.),()])
 v.path(blouse,CLOTH);v.path(blouse,INK,3.21)
 with v.at():
  v.clipshape(blouse)
  original=[
   [(-181.,801.),(-141.,749.,-124.,715.,-92.,638.+34.*r),(-121.,738.,-137.,758.,-181.,801.)],
   [(-146.,805.),(-179.,816.,-172.,835.,-138.,836.),(-151.,818.,-169.,837.,-146.,805.)],
   [(-122.,834.),(-89.,805.,-86.,805.,-48.,781.),(-69.,803.,-81.,805.,-97.,826.),(-42.,825.),(-69.,832.,-91.,832.,-122.,834.)],
   [(24.,795.),(54.,788.,80.,758.,92.,728.),(73.,757.,63.,762.,24.,795.)],
   [(39.,824.),(94.,806.,101.,810.,117.,830.),(107.,819.,92.,818.,39.,824.)],
   [(110.,804.),(160.,740.,153.,693.,136.,642.),(146.,709.,147.,728.,110.,804.)],
   [(-54.,823.),(-38.,806.,-24.,792.,-18.,780.),(-21.,795.,-32.,810.,-54.,823.)],
   [(-190.,789.),(-181.,730.,-155.,680.,-154.,614.),(-172.,692.,-191.,733.,-190.,789.)]]
  w=S(t,205.811,206.781)
  _,TL,RL,HL,VL=cloth(t,-1);_,TR,RR,HR,VR=cloth(t,1)
  # The sash stays on a fixed plane. Tension travels down from the
  # armhole, while slack collects just above the skirt's waistband.
  L=3.3*(1.-TL)+HL*.8-2.25*(VL-3.)-2.02*b
  R=3.1*(1.-TR)+HR*.81-1.28*(VR-3.)-2.47*b
  tip=6.5*sway-4.2*b
  w0=6.*sway+3.*b
  guide=[
   [(-175.,794.+.57*L),(-148.,753.+L,-131.+tip,726.,-107.+tip*.58,683.+L),(-132.+tip*.55,740.,-151.,773.,-175.,794.+.57*L)],
   [(-146.+w0,805.),(-169.+w0,819.,-155.+w0,837.,-132.+w0,837.),(-146.+w0,819.,-161.+w0,829.,-146.+w0,805.)],
   [(-114.+tip*.46,835.),(-96.,809.,-88.,809.,-57.+w0,781.+L),(-69.+w0,802.,-89.,810.,-103.,829.),(-58.,826.),(-68.,832.,-91.,832.,-114.+tip*.46,835.)],
   [(46.,787.+R),(62.+tip,774.+R,81.+tip,761.,91.+tip,730.+R),(84.+tip,758.,74.+tip,776.,46.,787.+R)],
   [(49.+w0,825.),(77.+w0,816.,101.,808.+R,116.,831.),(105.,820.+R,84.+w0,821.,49.+w0,825.)],
   [(116.,794.),(152.,750.,149.+.25*R,712.,136.+.31*R,649.+R),(142.+.4*R,691.,149.,746.,116.,794.)],
   [(-55.,814.),(-45.+tip,805.,-34.+tip,795.,-24.+tip,780.+.75*L),(-28.+tip,796.,-42.+tip,808.,-55.,814.)],
   [(-183.,742.),(-176.,706.,-168.+tip*.19,680.,-159.+.24*L,629.+L),(-172.+tip*.19,677.,-181.,704.,-183.,742.)]]
  peach=0xfff6c5a3
  # The contact is a slim, tapered return into the same left crease.
  # It must not end as a round patch on the open white of the shirt.
  if w>0.:
   left=path([(-159.+.24*L,629.+L),(-168.+tip*.19,680.,-176.,706.,-183.,742.),
       (-174.,695.,-156.+tip*.21,661.,-159.+.24*L,629.+L),()])
   v.path(left,peach,0,.416*w)
   hem=[(-196.,788.),(-190.,809.,-169.,828.,-91.,826.),
     (-23.,822.,35.,830.,87.,820.),(122.,814.,151.,817.,156.,792.),
     (175.,846.),(-201.,857.),()]
   v.path(path(hem),peach,0,.35*w)
  for i,(source,target) in enumerate(zip(original,guide,strict=True)):
   pts=[tuple(lerp(a,b,w)for a,b in zip(u,h))for u,h in zip(source,target)]
   fade=(1. if i==6 else .0)
   v.path(path(pts),NAVY,0,1.-w*fade)
