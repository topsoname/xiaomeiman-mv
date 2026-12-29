"""The window of red glass opens into a sea vista. One wink is mirrored
on the wave. An approaching cloud changes the light before we see it.
"""
from paper import *
import weather as w, thunderhead as th
from relay import tint,pool,ray
from nightquay import wall
from graphics import cloud,wave
from wx_signal import sky,trail,MILK,WARM
from moonwake import blend
RUDDY=0xffff8d58
MIST=0xffdeedff
DUSK=0xff3457ac
SPARK=0xfffff9de
def sunlight(v,t):
 if t<26.608 or t>=31.873:return previous_sun(v,t)
 x,y,r,theta=w.solar(t)
 a=S(t,26.608,26.952)*(1.-S(t,31.421,31.771))
 # Two small winks. The rim is the last of the reflection on the lamp.
 i=event(t,27.125,.478)+event(t,28.422,.468)
 dark=S(t,29.072,29.753)
 c=lerp(.224,.474,dark)
 g=1.+.032*sin(4.*t)+.157*i
 pool(v,x,y,r*2.05*g,r*2.05*g,WARM,(c+.09*i)*a)
 pool(v,x,y,r*1.44,r*1.44,RUDDY,(.26-.12*dark)*a)
 if 29.046<t<31.756:
  # The last patch of warm sky follows the sun under the shadow.
  # The upper rim is the first place to cool when the cloud arrives.
  blot=S(t,30.166,31.645)
  pool(v,x-r*(.731-.608*blot),y+r*(.52+.315*blot),
    r*(3.16-1.526*blot),r*(2.326-1.522*blot),WARM,
    .285*S(t,29.084,29.478)*(1.-S(t,30.753,31.756)))
 previous_sun(v,t)
 if a<.001:return
 with v.at(x,y,r/200.):
  with v.at():
   v.disc(.0,.0,199.86)
   # Keep the cheek and lid cels intact as the sun glances up.
   p=sk.Paint(pm(WH))
   p.setShader(sk.GradientShader.MakeRadial((.0,.0),200.,[
    tint(RUDDY,0.),tint(RUDDY,.0),tint(RUDDY,a*.287),tint(WARM,a*.412)],
    [.0,.757,.974,1.]))
   v.c.drawCircle(.0,.0,200.,p)
   v.curve([(-200.,-5.),(-199.,-115.,-114.,-207.,19.,-200.),
     (-87.,-180.,-151.,-153.,-200.,-5.),()],P,0.,a*.637)
   v.curve([(-118.,156.),(-14.,220.,134.,202.,195.,38.),
     (173.,193.,-20.,242.,-118.,156.),()],R_ON_SKY,0.,a*.55)
  v.arc(.0,.0,175.,213.,19.,C,5.63,.786*a)
  v.dot(*pt(.0,.0,175.,237.81),3.22,C,.89*a)
  v.arc(0.,0.,186.,23.,28.,P,2.81,a*.546)
  if i>.04:ray(v,*pt(.0,.0,175.,237.81),14.7*i,a*i,5.,1.102)
def streaks(v,x,y,u,alpha):
 # A few islands of light. Their lateral drift follows the water,
 # while the point of origin remains beneath the disk.
 if alpha<.001:return
 pool(v,x,y+3.,305.,163.,P,.418*alpha)
 for i in range(12):
  phase=u*4.24+1.73*i
  f=.5+.5*sin(phase)
  centre=x+42.*sin(.63*i+u*3.9)+20.*sin(i*1.74+u*1.81)
  length=(29.+39.*sin(i+3.6)**2)*(.42+.72*f)
  y0=y+i*10.+4.+3.*cos(i*.97-u*2.93)
  v.bar(centre,y0,length,0.,MILK,3.38+1.*f,(.23+.68*f)*alpha)
  if not i%2:
   v.bar(centre+(.5*length+16.+4.*f)*(1 if i%4 else -1),y0,
     10.+8.*f,0.,C,3.09,(.448+.311*f)*alpha)
 p=event(u,.411,.62)+event(u,1.772,.647)
 if p>.011:ray(v,x-21.-14.*sin(u*2.69),y+31.,15.8*p,alpha*p,11.*u,1.132)
def swell(v,u):
 t=u+26.602
 # Pan upward. The boat and horizon accordingly slide DOWN together.
 pan=S(t,29.089,29.839)
 if t>=29.842:return
 lift=-317.*(1.-S(t,26.659,27.048))-394.*pan
 x=251.+150.*u+39.*pan
 m=lambda h:w.sea_height(h,u,lift)
 y=m(x)
 if y>1236.:return
 tilt=.79*degrees(atan((m(x+53.)-m(x-53.))/106.))+1.11*sin(u*6.73)
 with v.at(x,y+2.,.88,tilt):w.ferry(v,u)
 # Two rolling planes, with one lit crest and a darker nearer sheet.
 mark=[(x0,m(x0)) for x0 in range(-80,2020,18)]
 edge=polygon(mark+[(2016.,1610.),(-90.,1610.)]);edge.close()
 q=S(t,29.135,29.588)
 top=mix(0xff65a7f5,U,q);base=mix(U,0xff254681,q)
 with v.at():
  v.clipshape(edge)
  wall(v,-96.,900.-lift,2090.,1115.-lift,[top,base,0xff365cb5],[0.,.67,1.])
  v.poly(mark,L,9.13,.83-.4*q)
  sx=w.solar(t)[0]
  streaks(v,sx,m(sx),u,S(t,26.741,27.159)*(1.-q))
  for j in range(9):
   xx=(j*391.34)%1827.+27.*sin(u*2.315+j*1.7)
   yy=m(xx)+22.5+(j*39.1)%48.
   if xx>x-176. and xx<x+92.:continue
   f=.5+.5*sin(u*3.14+j*1.21)
   v.bar(xx,yy,16.+37.*f,0.,L,2.74,(.31+.415*f)*(1.-q))
 w.surf(v,x,m,u)
 wave(v,u,1044.+442.*pan+303.*(1.-S(t,26.746,27.126)),43.,1280.,N,4.1,262.)
def overcast(v,t):
 # The leading edge of a cloud shadow runs down-left. The last word
 # remains over warm paper until the type has lifted clear of the frame.
 u=res(t,28.957,29.941)
 q=lerp(u,S(u),.315)
 p=S(t,30.091,31.782)*(1.-S(t,32.548,33.184))
 high=mix(0xff3d69d6,0xff243f81,p)
 middle=mix(0xff4979df,0xff355eb7,p)
 low=mix(0xff88c1f2,0xff709be1,p)
 if q<1.:
  v.all(C)
  sky(v,t,1.,1.)
 if q<.001:return
 if q<1.:
  s=1620.-3708.*q;e=s+1320.
  g=sk.Paint(pm(WH))
  g.setShader(sk.GradientShader.MakeLinear([(.796*s,-.605*s),(.796*e,-.605*e)],
   [tint(MIST,0.),tint(L,.459),tint(J,.87),middle,high],[.0,.24,.518,.83,1.]))
  v.c.drawRect(sk.Rect.MakeLTRB(-5.,-3.,1931.,1353.),g)
 k=S(t,29.489,29.941)
 if k>.001:
  wall(v,-6.,-3.,1931.,1275.,[tint(high,k),tint(middle,k),tint(low,k)],[0.,.57,1.])
LITTLE=shape((-198.,66.),(-271.,66.,-266.,-35.,-196.,-43.),
 (-184.,-118.,-94.,-129.,-53.,-100.),(-1.,-214.,162.,-175.,163.,-58.),
 (270.,-70.,282.,65.,196.,66.),())
def puff(v,t,width,c):
 with v.at(.0,.0,width/500.):
  v.path(LITTLE,c)
  a=S(t,27.2,27.538)*(1.-S(t,29.156,29.665))
  if a<.001:return
  with v.at():
   v.clipshape(LITTLE)
   with v.at(7.4,11.7):
    v.clipshape(LITTLE,True)
    pool(v,-103.,-109.,322.,137.,MILK,.969*a)
  with v.at():
   v.clipshape(LITTLE)
   with v.at(-8.2,-13.1):
    v.clipshape(LITTLE,True)
    pool(v,122.,26.,312.,132.,J,.746*a)
def coastclouds(v,t):
 u=t-26.602
 q=S(t,29.061,29.712)
 p=S(t,29.196,29.849)
 x=1620.-74.*u+468*q+(8.+16.*u)*p
 y=800.+233.*q
 with v.at(x,y,1.,0.,lerp(628./505.,1.,p)):
  puff(v,t,505.+53.*q,mix(L,C,q))
 cloud(v,2006.-46.*u+627.*q,122.,357.,L)
 cloud(v,130.-54.*u,88.+67.*q,493.,L)
 if t>29.031:
  s=S(t,29.043,29.902)
  cloud(v,63.+(u-2.74)*56.,1380.-256.*s,723.,C)
  cloud(v,-718.+128.*(t-29.34),24.,630.,L)
  with v.at(662.+57.*(t-29.34),1396.-457.*s,1.,0.,.758):
   cloud(v,0.,0.,311.,mix(L,U,.27))
  trail(v,1024.+11.*u,1016.,242.,C,.622*s)
  trail(v,64.+15.*u,864.,178.,C,.636*s)
def blue(v,t):
 u=t-26.602
 overcast(v,t)
 sunlight(v,t)
 if t<29.843:swell(v,u)
 coastclouds(v,t)
 life=1.-S(t,29.184,29.374)
 if life>0:
  dy=-181.*(1.-life)
  v.sing('sun',450,394+dy,99,N,'m600',1.26,0,5,how='bloom',a=life)
  v.sing('sun',506,602+dy,206,mix(R,R_ON_SKY,.324),'m900',1.08,5,how='pop',a=life,lead=.166)
  v.star(807,385+dy,39*fly(u,1.67,.39),N,life,14*u)
 f=1-S(t,32.508,32.795)
 if t>=29.87 and f>.001:
  dx=-66*(1-f)
  dy=-.154*w.shift(t)
  v.sing('cloud',351+dx,291+dy,182,C,'m900',1.068,0,2,how='hit',a=f,lead=.171,amplitude=.61)
  v.sing('cloud',405+dx,485+dy,115,C,'m800',1.136,2,4,how='rise',a=f,lead=.16,amplitude=.48)
  v.sing('cloud',454+dx,678+dy,194,mix(P,C,.055),'m900',1.072,4,how='hit',a=f,lead=.171,amplitude=.854)
def install():
 if getattr(w,'_seabreeze',False):return
 global previous_sun
 previous_sun=w.sunlight
 w._seabreeze=True
 w.sunlight=sunlight
 w.swell=swell
 w.blue=blue
