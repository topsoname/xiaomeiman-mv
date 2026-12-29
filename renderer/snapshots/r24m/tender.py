"""The harbour picture has one room for a passenger."""
from graphics import *
import pounce as cat
import kerchief,catline,pinwheel
from indicate import xy
from voyage_whale import bez

def harbor(v,t,gold=True):
 v.all(L)
 v.dot(94.,-113.,105.,P if gold else R)
 cloud(v,-136.+9.*t,-134.,144.,C)
 cloud(v,166.+3.*t,-49.,128.,C)
 flock(v,t)
 v.box(-224.,45.,448.,150.,U)
 v.box(-224.,45.,448.,6.,J)
 v.bar(71.,49.,170.,0.,C,2.28,.95)
 beacon(v)
 for j in range(18):
  c=sin(t*(3.+.37*(j%3))+j*1.89)
  y=90.+(j*37)%97
  x=(j*177)%542-269.+19.*cos(j+t*1.64)
  length=20.+42.*(.5+.5*c)+40.*(j%4==3)
  v.bar(x,y,length,0.,C if j%4 else J,2.+j%3,.651+.27*c)

def flock(v,t):
 for j,(x,y,z) in enumerate([(124.,-180.,32.),(155.,-201.,21.)]):
  gull(v,x+81.*t,y-64.*t+sin(1.84*t+j)*4.,z,t+.47*j,N)
def beacon(v):
 with v.at():
  v.clip(-216.,-82.,75.,128.)
  coast(v,-192.,53.,.429,N,C,R)
 v.poly([(-216.,45.),(-192.,42.),(-169.,47.),(-210.,53.),(-216.,53.)],N)
def ship(v,q):
 t=q.t
 with v.at(*xy(q.boat.p),1,q.boat.angle):
  # The deck and all four pads are expressed in this rocking frame.
  v.curve([(-129.,32.),(137.,32.),(126.,46.,114.,63.,94.,65.),
           (-105.,65.),(-117.,59.,-125.,42.,-129.,32.),()],C)
  v.box(-94.,4.,187.,31.,C)
  v.sq(.0,3.25,206.,6.5,N,3.25)
  v.sq(.0,8.,196.,2.5,J)
  for j in range(7):
   v.sq(-73.5+24.5*j,21.6,15.,15.2,N,2.6)
  v.box(-124.,36.,249.,6.,R)
  v.sq(-3.,55.,216.,3.,N)
  for j in (-1.,1.):
   v.oval(j*94.,47.,7.4,6.1,N)
def surface(v,q):
 for j in range(5):
  z=sin(q.t*5.+.513*j)
  a,b=xy(q.boat.deck(10.-j*45.,64.))
  v.bar(a,b+5.+5.5*z,23.+41.*(.5+.5*z),0.,C,3.1,.96)
def spray(v,q):
 for lag,scale in ((cat.OFF,.63),(cat.LAND,1.)):
  w=q.t-lag
  for j in range(6):
   side=1. if j%2 else -1.
   u=res(w,.032+((j+1)%3)*.027,.324+j*.032)
   if 0<u<1:
    x=side*(112.+u*(34.+8.*(j%3)))
    y=53.-(1.-(2.*u-1.)**2)*(33.+29.*(j%3))*scale+5.*u
    a,b=xy(q.boat.deck(x,y))
    with v.at(a,b,scale,side*29.):
     v.oval(.0,.0,(5.6+1.7*(j%3))*sin(pi*u),(8.+3.1*(j%3))*sin(pi*u),C)
class Trim(Paper):
 def __init__(self,v,w):
  super().__init__(v.c,v.t,v.k)
  self.w=w
 def oval(self,*args):pass
 def line(self,*args):pass
 def dot(self,*args):pass
 def path(self,p,c,sw=0,a=1):
  if sw>=1.48:super().path(p,C,sw+self.w*2.)
def outline(v,q,w):

 with v.at():
  v.clipshape(shape(*[xy(q.boat.deck(x,y)) for x,y in [(-390.,-547.),(390.,-547.),(390.,0),(-390.,0)]],()))
  with v.at(.57,-.61):
   catline.body(Trim(v,w),q)

def expose(v,t,gold=True):
 q=cat.action(t)
 v.sq(.0,.0,480.,540.,C,3.5)
 v.sq(.0,.0,480.,540.,N,3.5,1.,3.15)
 with v.at():
  v.clip(-216.,-246.,432.,432.)
  harbor(v,t,gold)
  spray(v,q)
  ship(v,q)
  surface(v,q)
 outline(v,q,2.08*q.s)
 catline.body(v,q)
def develop(v,card,t,gold=True):
 with card.plane(v):expose(v,t,gold)
def live(v,t,card):
 develop(v,card,t)
 pinwheel.draw(v,t,card)
