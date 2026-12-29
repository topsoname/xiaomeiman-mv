"""On the white sill, the kitten finds her before she notices it.
Two arcs on the iris share a gaze. Never project a cheek toward the
muzzle as the far eye rolls beyond the outline.
"""
from paper import *
from softstop26 import e as pulse
from dataclasses import replace
import baypose, baylight, sunwatch, windowcat, gait, seawalk26
from relay import pool
from indicate import xy
OLDPROFILE=baypose.profile
def eyelids(k):
 # A standing oval meets a single curved crescent at closure. Draw
 # one silhouette throughout, to avoid two pale lids on the turn.
 p=1.-k
 x=7.85-.53*p; y=.97*p
 u=-8.555+4.87*p; d=8.555-9.28*p
 i=4.344-.677*p
 return shape((-x,y),(-x+2.57*p,-4.722+2.284*p,-i,u,0.,u),
  (i,u,x-2.57*p,-4.722+2.284*p,x,y),(x-2.62*p,4.722-4.635*p,i,d,.0,d),
  (-i,d,-x+2.62*p,4.722-4.635*p,-x,y),())
def peep(v,s,a,g,eyeopen):
 t=v.t
 # Tip the ear - identical bone and lighting to the morning walk.
 e=8.*event((v.t+.21)%2.51,1.19,.233)+g
 m=1.-s
 v.curve([(-47,-3),(-56,-31,-54,-63+e,-50,-68+e),(-44,-70+e,-13,-48,-6,-37),
    (11,-36,31+8.*m,-61-3.*m,39+9.*m,-63-4.*m),
    (46+9.*m,-61-3.*m,47+9.*m,-30,47+3.*m,-14),
    (56,-5,55,1,61-9.*m,9),(60-8.*m,21,49-2.*m,24,42,30),
    (25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],N)
 v.oval(0,-2,109,86,N)
 k=1.-S(s,.202,.587)
 right=S(t,20.341,21.622)
 with v.at():
  v.curve([(-46.,-57.+e),(-40.,-56.+e,-25.,-43.,-22.,-40.),(-30.,-37.,-39.,-31.,-43.,-26.),
      (-46.,-34.,-46.,-46.+e,-46.,-57.+e),()],0xff90a7c7,0.,.356+.215*right)
  v.curve([(18.,-39.),(24.,-45.,36.+9.*m,-56.-4.*m,37.+9.*m,-55.-4.*m),
     (40.+9.*m,-51.,41.+5.*m,-39.,40.+4.*m,-31.),(32.+m*4,-35.,24.,-39.,18.,-39.),()],0xffcec1a9,0.,.478-.207*right)
 # The far pupil follows the same tangent as its eyelid, then both
 # vanish into the turn. The near pupil always clears the lower lid.
 x0=lerp(-23.,27.5,s)
 for far in (0,1):
  extra=k if far else 1.
  if extra<.05:continue
  x=(23.+22.9*sin(min(1.,s/.621)*pi*.5)) if far else x0
  y=-4.86*m-.72
  z=1.+.371*m
  visibility=S(extra,.08,.533)
  shut=S(eyeopen,.135,.971)
  lid=S(shut,.052,.222)*visibility
  with v.at(x,y,z*extra,.0,z):
   aperture=eyelids(shut)
   v.path(aperture,C,0.,visibility)
   if lid>.001:
    v.clipshape(aperture)
    with v.at(.73+1.18*a+.81*s,-.91-.66*m,1.,.0,.521+.479*shut):
     v.oval(.0,.0,9.6-.71*m,10.3+.67*s,N,lid)
     v.dot(-1.36,-2.31,1.68,C,lid)
     v.dot(1.71,2.66,1.14,0xffa2dafa,lid)
     q=pulse(t,18.695,18.979,19.268)+pulse(t,21.051,21.291,21.639)
     if q>.01:
      pool(v,-1.71,-1.72,8.1,8.4,P,.226*q)
      v.star(-1.42,-2.11,4.28*q,0xffffeaad,q,-8.)
  # These are cheek strokes, outside the pupil transform.
  side=1. if far else -1.
  warmth=(.91 if far else .39+.52*k)*extra*visibility
  for j in range(2):
   dx=side*(2.11+j*4.61)*extra
   v.line(x+dx+1.,10.4-.7*m,x+dx-.4,14.51-.86*m,0xffff9669,1.69,warmth)
 h=58.*s
 v.oval(h,6.,11.1+.71*m,8.92,R)
 v.dot(h-.41,4.3,1.41,C,.617)
 if k>.07:
  with v.at(h,11.5,k,.0,1.):
   v.curve([(-8.,3.),(-5.,6.,-1.,4.,.0,.0),(3.,5.,5.,5.,8.,3.)],C,2.39,S(k,.07,.65))
  for j in range(2):
   v.line(-37.,9.+6.*j,-72.+4.*j,3.+18.*j,N,2.81,k)
 v.curve([(37.,15.5-6.*m),(48.,11.5-5.*m,58.,11.8-8.*m,68.+7.*m,13.-9.*m)],N,2.36)
 v.curve([(37.,18.4-3.*m),(44.,17.-m,56.,17.75-2.*m,66.+4.*m,23.-2.*m)],N,2.31)

def smallvisitor(v,t):
 r,phase,face,blink=windowcat.cue(t)
 x=r.origin[0]
 with v.at(1920.,.0,-1.,.0,1.):
  # Contact patch centres remain planted through the pause.
  v.oval(x+22.,1008.,246.,13.3,N,.086)
  for p in r.paws:
   a=S(p.lift,27.,.0)
   v.oval(p.contact[0]+5.1,1004.4,42.7-5.7*a,5.7+3.2*a,N,.265*a)
   if a>.02:v.oval(p.contact[0]+4.2,1002.8,29.7-3.6*a,5.75,N,.201*a*a*a)
  gait.draw(v,r,phase,N,R,blink,face=lambda v,b:peep(v,*face,b))
  seawalk26.loose(v,r,phase,.953)

@lru_cache(1)
def morning(t):
 global shine
 k=S(t,17.01,17.468)*(1.-S(t,23.186,23.719))
 shine=k
 try:im=OLDPROFILE(t)
 finally:shine=.0
 if k<=0.:return im
 hit=pulse(t,17.527,18.207,18.688)+.471*pulse(t,20.932,21.386,22.233)
 surface=sk.Surface(im.width(),im.height())
 c=surface.getCanvas();c.clear(sk.ColorTRANSPARENT)
 c.drawImage(im,.0,.0)
 v=Paper(c,t,1.)
 # Warm light falls from screen right. Her profile is reversed on the
 # balcony, so the glints are on the near left in texture space.
 with v.at(711.46,231.61):
  for j,(x,y,r) in enumerate(((-.51,-40.62,-91.),(40.,-12.,-16.3),(24.,34.,55.8),(-24.6,34.1,126.),(-40.9,-11.9,196.))):
   with v.at(x,y,1.,90.+r):
    h=(.58-.41*cos(radians(r-24.)))
    # Follow the occluded lower rim of each folded lobe.
    v.curve([(-13.,-16.),(-5.,-26.,12.,-25.,18.,-11.),(10.,-21.,-1.,-22.,-13.,-16.),()],0xffffc283,0.,k*(.74+.26*hit)*h)
    v.curve([(2.,18.),(15.,14.,19.,7.,21.,1.),(21.,13.,13.,18.,3.,22.),()],0xffcd241f,0.,(.61-.291*h)*k)
  v.arc(.0,.0,15.13,9.,162.,0xffffc987,2.18,.89*k)
  pool(v,-7.,-7.,17.,17.,0xffffbe63,.594*hit)
  v.dot(-3.01,-4.8,5.4,WH,k*(.72+.28*hit))
 return surface.makeImageSnapshot().makeRasterImage()
# Paint the reflection on the iris as part of its drawing order.
# This runs inside the eyelid clip, under the three existing catchlights.
shine=0.
iris=baylight.oval
def under_glass(c,x,y,rx,ry,ang,col):
 iris(c,x,y,rx,ry,ang,col)
 if shine<=0. or col!=baylight.INK or not 13.9<rx<17.7 or not 34.<ry<42.:return
 v=Paper(c,.0,1.)
 with v.at(x,y,1.,ang):
  v.oval(.0,.0,rx*1.937,ry*1.927,0xff25456a,.34*shine)
  v.curve([(-12.,7.),(-7.,18.,8.,17.,12.6,4.),(11.,21.,6.,32.,.0,32.),(-6.,32.,-12.,19.,-12.,7.)],0xff668ab7,0.,.439*shine)
  v.curve([(-11.,14.),(-6.,24.,4.,25.,11.,14.),(4.,28.,-7.,27.,-11.,14.)],0xffffd892,0.,.568*shine)
def install():
 if getattr(sunwatch,'_rose',False):return
 sunwatch._rose=True
 sunwatch.visitor=smallvisitor
 baypose.profile=morning
 baylight.oval=under_glass
