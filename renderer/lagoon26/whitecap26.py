"""Same flight, a changing sky. Narrow wakes go up on the change of
tail direction; spend the last of their glints on the three notes of spray.
"""
from paper import *
import bluecalf26 as sugar, skyport as port,littlebreath as air,kitewake as drift
from skyport import bay,window,change,vapour,shore
from relay import pool,ray,tint
from softstop26 import e
from nightquay import wall
from indicate import xy
BAY=0xff609fef
SCALE=0xff2b4caa
HONEY=0xffffdc9e
def aerial(v,t,x,y,r):
 h=S(t,39.295,39.971)*(1.-S(t,42.526,43.426))
 if h<.001:return
 k=change(t)
 with v.at(x,y,r/544.):
  # Three values of blue belong to the same sky as the following sea
  # wall. The brightest one stays behind the moving string.
  v.disc(.0,.0,544.-27.9*544./r)
  wall(v,-566.,-546.,572.,553.,
      [tint(0xff3465be,h*.814),tint(BAY,.213*h),tint(0xffabe0fd,.623*h)],
      [.0,.546,1.])
  pool(v,-246.+171.*k,-359.,401.,411.,L,.193*h)
  v.arc(.0,.0,509.,161.,92.,C,1.92,h*.478)
  v.arc(.0,.0,509.,256.,8.3,C,1.92,h*.521)
  v.arc(.0,.0,509.,39.,64.,L,2.27,h*.532)
def tufts(v,t,data,j):
 x,y,width,c=data
 if width<1.:return
 with v.at(x,y,width/500.):
  n=7.63*sin(2.16*(t-39.46)-j*3.1)
  outline=shape((-197.,68.),(-263.,70.,-267.,-21.,-203.,-31.),
    (-198.,-76.,-157.,-99.,-131.,-95.),(-121.,-131.,-79.,-130.,-57.,-111.),
    (-6.,-211.+n,142.,-183.+n,158.,-73.),(203.,-78.,225.,-44.,225.,-18.),
    (285.,-8.,259.,69.,203.,68.),())
  v.path(outline,c)
  with v.at():
   v.clipshape(outline)
   wall(v,-291.,-164.,292.,71.,[tint(C,.806),tint(L,.176),tint(0xff699acc,.28)],[.0,.62,1.])
   v.curve([(-252.,26.),(-230.,-2.,-173.,-9.,-140.,21.),(-104.,-61.,-32.,-58.,21.,-21.),
      (58.,-84.,152.,-72.,174.,-13.),(191.,-29.,250.,-23.,284.,3.),
      (294.,156.),(-274.,156.),()],WH,.0,.201)
   with v.at(1.,13.):
    v.clipshape(outline,True)
    v.all(C,.78)
  v.line(-231.,67.,237.,67.,c,3.05,.576)

def setting(v,t):
 u=t-43.081
 if t>42.524:
  v.all(bay.color(u))
  aerial(v,t,*window(t))
  shore(v,t)
 else:
  x,y,r=window(t)
  f=S(t,39.263,39.797)
  v.all(mix(C,L,S(t,41.546,42.342)))
  v.dot(x,y,r,L)
  if f>0.:
   with v.at():
    v.dot(x,y,r-27.*f,mix(L,U,f))
    v.disc(x,y,r-25.88*f)
    aerial(v,t,x,y,r)
    shore(v,t)
 # The thread disappears behind the near cloud as it falls loose.
 upper,lower=vapour(t)
 tufts(v,t,upper,0)

def foreground(v,t):
 if t<43.143:tufts(v,t,vapour(t)[1],1)

def trains(t,w):
 r0,cy=w.xy; h=w.scale
 x,y,r=window(t)
 # A loose chain with constant ordering. The two clusters have
 # different diameters and pass below the fluke, never through the type.
 for i,s in enumerate((39.721,40.183,40.762,41.180,41.722,42.316)):
  for j in range(3):
   u=t-s-(.0,.133,.274)[j]
   if not .0<u<1.227:continue
   q=1.226-.037*j
   dy=(-9.,42.,-37.)[j]
   size=(12.38,18.8,7.11)[j]
   along=322.+289.*u+13.*sin(2.76*u+i*.94)
   lift=196.+dy-148.*u-21.*u*u+12.*cos(2.98*u+i*.975)
   p=r0+h*along;z=cy+h*lift
   radius=size*h*(.86+.31*u)
   k=S(u,.0,.292)*(1.-S(u,q-.463,q))*(1.-S(t,42.491,42.905))
   k*=S(r-hypot(p-x,z-y),58.,147.)
   if k<.004:continue
   yield i,j,p,z,radius*(.292+.708*k),k
def bubbles(v,t,w):
 for i,j,p,z,r,a in trains(t,w):
  if j==2:
   v.dot(p,z,.926*r,C,a*.749)
   continue
  v.dot(p,z,r,WH,.142*a)
  v.dot(p,z,r,0xffdfeeff,.816*a,max(.83,.166*r))
  v.arc(p,z,.82*r,196.,65.,C,.213*r,.891*a)
  v.dot(p-.38*r,z-.79*r,.221*r,C,a)
  v.arc(p,z,.775*r,26.,54.,0xff82c2ed,.128*r,.896*a)
def install():
 if getattr(port,'_saltair',False):return
 port._saltair=True
 sugar.install()
 port.setting=setting
 port.foreground=foreground
 air.foam=bubbles
