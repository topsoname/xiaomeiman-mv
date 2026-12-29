"""An afternoon and its reprise at the little jetty. Carry one ferry past both.
Keep each gradient on the printed sea or the shot it belongs to."""
from paper import *
import morningbay as bay, voyage, lightskipper, wharf
from relay import pool,ray,wavelet,tint
from nightquay import wall
from os import environ
from math import sqrt
VERSION=int(environ.get('PIER','2'))
PEACH=0xffffb565
SHORE=0xffffd089
def power():return (.0,.594,1.,1.226)[VERSION]
def day(t):return power()*S(t,54.72,55.542)*(1.-S(t,59.25,59.696))
def night(t):return power()*S(t,162.933,163.523)*(1.-S(t,165.65,166.29))
def daylight(v,u,pan):
 a=day(v.t)
 if a<.001:return
 y=409.+87.*(1.-pan)
 x=918.+27.*(1.-pan)
 my=y-lerp(34.,25.,pan)-82.*bay.rising(u)
 r=lerp(103.,158.,pan)+631.*S(v.t,59.306,59.896)
 with v.at():
  v.disc(x,my,r-.15,True)
  wall(v,296.,-96.,1550.,y+6.,[tint(0xff62adee,.68*a),tint(0xffa6daff,.169*a),
           tint(0xffffebc6,.802*a),tint(0xffffbd86,.81*a)],[0.,.514,.904,1.])
  pool(v,x,my,1.58*r,1.58*r,PEACH,.48*a)
  v.dot(x,my,r+8.,C,a*.516)
  v.dot(x,my,r+19.,C,a*.154)
  pool(v,x,y,166.,68.,C,.379*a)
def shallows(v,u,d):
 a=day(v.t)
 if a<.002:return
 with v.at():
  v.clip(375.,409.,1214.,525.)
  wall(v,375.,409.,1589.,941.,[tint(0xffb9dcff,.481*a),tint(0xff5ea4f4,.232*a),
       tint(0xff244183,.662*a)],[0.,.261,1.])
  pool(v,918.,415.,191.,395.,SHORE,.182*a)
  pool(v,918.,412.,84.,94.,0xffffdf8c,.437*a)
  for i in range(19):
   c=i*2.531+3.216*u
   k=.52+.475*cos(c)
   f=i/20.
   x=918.-76.*f+(38.+41.*f)*sin(4.29*i)+10.4*cos(c+.75)
   y=413.+239.*f**1.584+1.47*sin(c)
   if abs(x-(674.+29.*u))<71. and y>543.:continue
   wavelet(v,x,y,27.+18.*k,4.11+k*2.5,SHORE,k*k*.91*a)
def day_ferry(v,q):
 # The wake continues into the photographic crop. No cabin light yet.
 lightskipper.draw(v,.175+.469*q.u,day=True)

def moonsky(v,x,y,r,t):
 a=night(v.t)
 if a<.001:return
 h=lerp(660.-45.*(.57*sat(t/3.13)+.43*sc(t/3.13)),826.,1.-S(v.t,162.789,163.343))
 h+=199.*S(v.t,165.71,166.357)
 with v.at():
  # Darkness around the text and subject is preserved. A band of twilight on the horizon.
  wall(v,-288.,h-733.,2260.,h+27.,[tint(0xff213568,.061*a),tint(0xff3756a1,.24*a),tint(0xff486fae,.614*a),
    tint(0xff7891da,.914*a)],[0.,.56,.823,1.])
  pool(v,x,y,r*3.,r*3.,0xff75c7ff,.181*a)
  pool(v,x,y,r*1.683,r*1.683,0xffffe29c,.259*a)
  pool(v,x,y,r*1.37,r*1.37,C,.164*a)
  with v.at(.0,h):
   v.curve([(-227.,-122.),(102.,-112.,190.,-63.,233.,-72.),
    (378.,-94.,481.,-48.,616.,-26.),(746.,-1.,785.,-9.,803.,21.),(-245.,27.),()],0xff294886,a=.772*a)
   v.curve([(1173.,12.),(1260.,0.,1319.,-37.,1399.,-31.),
    (1461.,-26.,1628.,-118.,1795.,-97.),(2100.,-111.),(2230.,27.),(1173.,27.),()],0xff294581,a=.661*a)
def nightocean(v,u,h,sx,drift,shelter):
 a=night(v.t)
 if a<.002:return
 with v.at():
  v.clip(-356.,h+1.,2690.,557.)
  wall(v,-350.,h+1.,2221.,h+562.,[tint(0xff7599e2,.36*a),tint(0xff436ab5,.154*a),tint(0xff101f48,.451*a)],[.0,.289,1.])
  pool(v,sx,h+22.,307.,513.,0xffa8e3ff,.143*a)
  pool(v,sx,h+15.,146.,324.,0xfffff2be,.118*a)
  for i in range(35):
   f=(i+.61)/36.;z=f**1.23
   p=(4.87-.78*z)*u+i*1.739
   amp=(.5+.482*cos(p))**2
   y=h+8.+442.*z+2.6*sin(.663*p)
   x=sx+sin(i*4.17+.42)*(51.+82.*f)+16.*sin(.76*p)-drift*.45*z
   k=shelter(x,y,18.) if shelter else 1.
   wavelet(v,x,y,(22.+33.*amp)*(.75+.445*f),3.66+5.12*amp,0xffffedb2 if i%4 else C,.872*amp*k*a)
  for i in range(6):
   wavelet(v,sx+cos(2.49*i+u*3.49)*(24.+9.*i),h+3.+i*5.57,29.,3.,C,a*.531)
def dory(v,u,h):
 x=785.-50.*u;y=h+10.-3.*sin(2.95*u)
 with v.at(x,y,-.343,0.,.343):
  lightskipper.draw(v,u+.702)
def beam(v,u,f,h):
 a=night(v.t)
 if a<.001:return
 x=173.-21.*f
 y=h-42.-173.*.416
 k=cos(2.07*u-.45)
 z=event(u,1.117,1.418)
 pool(v,x,y,37.,37.,SHORE,a*(.36+.28*z))
 c=1.-abs(k)
 ray(v,x,y,12.+c*8.,a*(.431+c*.398),-22.*c)
 with v.at():
  v.clip(-100.,h+3.,557.,175.)
  for i in range(11):
   p=3.41*u+i*4.931
   x0=x+(6.+2.*i)*sin(p+.63)
   yy=h+6.38*i+7.+.318*i*i+1.3*cos(p+.811)
   wavelet(v,x0,yy,9.3+3.*cos(p),3.19,P,a*(.38+.15*cos(p))*(1.-.41*i/11.))
def install():
 if getattr(bay,'_printed',False):return
 bay._printed=True
 original=bay.sky;blue=bay.front
 def sky(v,u,pan):
  daylight(v,u,pan)
  return original(v,u,pan)
 def ripples(v,u,d):
  blue(v,u,d);shallows(v,u,d)
 bay.sky=sky;bay.front=ripples
 bay.ferry=day_ferry
 full=voyage.moon;water=voyage.pool;port=voyage.mirror_lights
 def disk(v,x,y,r,t,*ar,**kw):
  if v.t>162.88 and v.t<166.31:moonsky(v,x,y,r,t)
  return full(v,x,y,r,t,*ar,**kw)
 def tide(v,t,sea_y,sx=945,swell=0,drift=0,shelter=None,end=1490):
  water(v,t,sea_y,sx,swell,drift,shelter,end)
  nightocean(v,t,sea_y,sx,drift,shelter)
 def glow(v,u,f,h):
  port(v,u,f,h);beam(v,u,f,h)
 voyage.moon=disk
 voyage.pool=tide
 voyage.mirror_lights=glow
 voyage.ferry_moon=dory
