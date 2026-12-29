"""A one second exposure. Six gold/ivory lights, one for each pickup.
Freeze the sky on exactly 60 photographs and sweep once along the rim.
"""
from night import *
import stardrift as sky
STOP=150.625
LEAVE=151.625
FIRST=round(STOP*FPS+.001)
def barrel(t):
 # A fixed shutter index and a rotating wheel of minute graduations.
 f=res(t,147.903,STOP)
 return -69.*(1.-f)**2
def minute(v,x,y,r,u):
 if u<=0.:return
 with v.at():
  if u<1.:
   ang=360.*u
   wedge=sk.Path()
   wedge.moveTo(x,y)
   wedge.arcTo(xywh(x,y,2*(r+24.),2*(r+24.)),-90.,ang,False)
   wedge.close()
   v.clipshape(wedge)
  v.disc(x,y,r-4.35,True)
  v.dot(x,y,r+4.35,P)
 if u<1.:
  a=1.-S(u,.992,1.)
  v.dot(x,y-r,4.35,P,a)
  v.dot(*pt(x,y,r,-90.+360.*u),4.35,P,a)
def dialface(v,t):
 cx,cy,r=sky.centre(t)
 f=S(t,147.831,148.313)
 a=barrel(t)
 from moonpendant import SIX,marker
 sx=r-43.
 if f<=0:return
 with v.at(cx,cy):
  for i in range(60):
   a0=-90.+i*6.
   u=min(i,60.-i)/30.
   tick=S(t-.23*u,147.838,148.257)
   if tick<=0.:continue
   long=i%5==0
   extent=42.*tick if long else 16.*tick
   start=pt(0,0,sx,a+a0)
   end=pt(0,0,sx-extent,a+a0)
   if 148.385<t<SIX and 64.<a+a0<119.:
    centre=complex(cx,cy)
    tick*=marker(t,centre+complex(*start),centre+complex(*end))
   v.line(*start,*end,C,4.9 if long else 2.15,.9*tick)
  for j in range(4):
   theta=-90.+90.*j
   onset=147.866+.157*min(j,4-j)
   assist=S(t,onset,onset+.347)
   if assist<=0.:continue
   for sign in [1,-1]:
    v.arc(0,0,r-8.,theta,sign*36.*assist,SB,3.3,.9*assist)
    v.arc(0,0,r+12.,theta,sign*24.8*assist,C,1.98,.91*assist)
   if j and (j!=2 or t>=SIX):
    x,y=pt(0,0,r,theta)
    v.star(x,y,19.3*fly(t,onset+.034,.233,1.2),P,1,theta+16*(1.-assist),1.09)
    v.star(x,y,5.2*assist,C,1,theta)
  # First to last illuminated position span a full second at 60 fps.
  if t>=(FIRST-.5)/FPS:
   u=sat((t*FPS-FIRST+1.)/60.)
   minute(v,0.,0.,r+30.,u)
   x,y=pt(0,0,r+30.,-90.+360.*u)
   v.dot(x,y,5.57,C,1.-S(u,.972,.999))
def meteor(v,t,j,k=1):
 # Pair 1 crosses the top corners, then 2 near eye level and 3 below.
 # Keep the bright heads outside the twelve small sectors of the dial.
 i=j//2
 side=(-1,1)[j%2]
 clock=Q['dsecond'][1][j]
 f=t-clock
 if f<-.47:return
 if k==0:
  y=188.+i*317.
  x=960.+side*638.
  size=64.-i*7
  w=290.
  tilt=31.
 elif k==1:
  x=960.+side*(618.,687.,618.)[i]
  y=(174.,504.,820.)[i]
  size=(52.,74.,41.)[i]
  w=(219.,232.,286.)[i]
  tilt=(37.,26.,17.)[i]
 else:
  x=960.+side*(672.,643.,664.)[i]
  y=(197.,544.,889.)[i]
  size=(49.,66.,44.)[i]
  w=(242.,288.,259.)[i]
  tilt=(34.,32.,30.)[i]
 ink=C if side<0 else P
 # The fast drop is rounded into a long drift, with a sharp core on the note.
 progress=sat((f+.418)/.646)
 d=1.-(1.-progress)**2.48
 h=S(t,clock-.241,STOP)
 span=(1.-d)*583.+102.*(1.-h)
 th=radians(tilt)
 xx=x+side*cos(th)*span
 yy=y-sin(th)*span
 r=size*(.58+.42*d+.193*event(f,-.154,.307))
 twist=(11.+19.*h+14.*d-32.*i)*side
 ang=(tilt if side<0 else 180.-tilt)
 if -200.<xx<2120.:
  with v.at(xx,yy,1,ang):
   offset=1. if side<0 else -1.
   vel=.51+.49*d
   wing=w*vel
   height=offset*(6.7 if k==0 else 13.)
   v.curve([(-wing,height),(-wing*.44,2.,-r*.4,-7.,0.,-r*.111),
                  (-.11*r,4.),(-.52*r,0.,-wing*.38,4.,-wing,height),()],ink,0,.78)
   v.curve([(-wing*.88,offset*21.),(-wing*.56,offset*19.,-wing*.28,offset*12.,-r*.66,offset*14.)],ink,1.89)
  v.star(xx,yy,r,ink,1.,twist,1.17)
  if side>0:v.dot(xx,yy,.151*r,C)
def letters(v):
 v.sing('dsecond',960,330,87,C,'m600',1.37,0,2,how='rise')
 v.sing('dsecond',960,474,114,C,'m900',1.21,2,6,how='track')
 v.sing('dsecond',960,677,166,P,'m900',1.06,6,8,how='pulse',lead=.215)
def hold(v,k=1):
 v.all(D)
 t=min(STOP,v.t)
 sky.field(v)
 if t>147.81:
  for j in range(6):meteor(v,t,j,k)
 if t>147.83:
  dialface(v,v.t)
 sky.narrow(v)
 if t>148.32:letters(v)
