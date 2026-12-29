"""Unspool the image inside the red viewfinder. The white edge of the
round print is the same edge that defines the opening in the negative."""
from sixframes import *
from brises import wash
from prints import snapshot
from graphics import glints
READY=91.264

# Each petal is drawn from the outline of the barrette at the cut.
PETAL=((14.75,-45.48,27.87,30.22,14.02),(47.82,2.6,27.65,26.4,187.65),
       (14.76,47.66,26.51,27.97,167.8),(-39.24,31.71,26.49,28.24,224.14),
       (-40.91,-25.83,27.18,28.43,308.19))
def core(t):
 x=960.-96.*S(t,93.781,94.656)
 y=523.+47.*S(t,93.729,94.657)
 r=lerp(214.+27.*S(t,91.3,93.426),481.,S(t,93.49,94.68))
 return complex(x,y),r
def sprig(t):
 s=S(t,93.302,94.762)
 b=t-94.788
 p=complex(778.52+4.*b,266.33+1.53*b)+complex(3.5,-23.)*max(.0,b)
 center=complex(960.,523.)*(1.-s)+p*s+complex(-87.,32.)*sin(pi*s)
 spin=keys(t,((91.23,147.,-42.),(92.617,74.,-63.),(94.087,8.,-31.),(94.746,.0,.0)))
 scale=lerp(.834+.061*event(t,92.302,.382)+.054*event(t,93.085,.319),1.,s)
 return center,spin,scale
def pin_path(t):
 # Both the colour change and the lens wipe use this same silhouette.
 path=sk.Path()
 centre,angle,k=sprig(t)
 path.addCircle(*xy(centre),38.*k)
 for x,y,w,h,r in PETAL:
  z=centre+complex(x,y)*turn(angle)*k
  petal=sk.Path()
  petal.addOval(xywh(z.real,z.imag,2.*w*k,2.*h*k))
  M=sk.Matrix()
  M.setRotate(r+angle,z.real,z.imag)
  petal.transform(M)
  path.addPath(petal)
 return path
def germ(v,t):
 centre,_,z=sprig(t)
 v.path(pin_path(t),C)
 v.dot(*xy(centre),19.15*z,R)
def sky(v,t):
 sw=S(t,87.714,88.173)
 sky=S(t,91.086,92.03)
 v.all(mix(R,C,sw) if t<90.9 else mix(C,L,sky))
 if sky<=0:return
 center,r=core(t)
 x,y=xy(center)
 ring=sky*(1.-S(t,93.747,94.729))
 v.dot(x,y,r,R)
 v.dot(x,y,r+13.,C,ring,3.6)
 with v.at(x,y,1.,-16.*(t-91.6)):
  for j in range(42):
   a=j*360./42.
   p=r+34.
   v.line(*pt(0.,0.,p,a),*pt(0.,0.,p+(35.+17.*(j%3==0))*ring,a),C,4,ring)
 glints(v,960.,520.,1835.,936.,22,C,178,1.4*ring)
 if t>91.385:
  with wash(v,S(t,91.385,91.814)):germ(v,t)
def sprockets(v,t,a):
 # Perforations on both sides of the negative. As front edges turn
 # to paper, the dark strips separate at the edges of the photograph.
 h=S(t,91.175,91.584)
 if h>=1:return
 shade=mix(N,C,S(t,91.182,91.566))
 ht=944.*(1.-S(t,91.235,91.588))
 v.sq(.0,.0,4552.,ht,shade)
 for j in [-1,1]:
  z=1.-h
  y=j*(423.-28.*h)
  v.sq(0.,y,4440.,103.*z,N,0.,1.-S(h,.192,.926))
  for k in range(-2,10):
   x=762.*(k-a)
   if abs(x)>2051.:continue
   for p in range(10):
    v.sq(x-342.+p*76.,y,40.,30.*z,C,4.*z,1.-S(h,.516,.92))
def guide(v,t,a):
 # The two marks sit still at the gate.
 opacity=S(t,88.026,88.356)*(1.-S(t,90.914,91.194))
 if opacity<=0:return
 for j in [-1,1]:
  v.line(-1814.,j*501.,1814.,j*501.,N,3.,opacity)
  r=22.+sum(7.*event(t,g-.08,.242) for g in FILM_GATE)
  v.poly([(-r,j*(542.+1.66*r)),(0.,j*541.),(r,j*(542.+1.66*r))],R,0.,opacity)
def image(v,t,i,corner):
 with v.at():
  if corner>0:v.clip(-360.,-360.,720.,720.,corner)
  snapshot(v,i%6)
def light(v,t,i,a):
 # Keep one square fully lit. The neighbouring images are still
 # illuminated long enough to recognise the next one approaching.
 u=abs(i-a)
 m=S(t,87.631,87.987)*(1.-S(t,90.981,91.247))
 d=.437*S(u,.29,1.05)+.202*S(u,.95,1.97)
 if d>0:v.sq(0.,0.,720.,720.,N,0.,m*d)
 r=1.-S(u,.14,.594)
 if r>0:v.sq(0.,0.,737.,737.,C,4.,m*r*.97*S(t,87.965,88.155),5.)
def filmgate(v,t):
 a,s,roll,y=film(t)
 w=S(t,87.678,88.135)
 corner=360.*(1.-S(t,87.602,88.074))
 with v.at(960.,y,s,roll):
  if w<1.:
   m=S(t,87.653,87.984)
   half=360.+1297.*w
   hh=360.+112.*m
   lip=19.*(1.-m)/s
   v.sq(.0,.0,2.*(half+lip),2.*(hh+lip),C,corner+lip)
   v.clip(-half,-hh,2.*half,2.*hh,corner)
  sprockets(v,t,a)
  if t<READY:
   for i in range(-2,9):
    x=762.*(i-a)
    if abs(x)*s>1460.:continue
    with v.at(x,.0):
     image(v,t,i,corner if i==0 else 0.)
     light(v,t,i,a)
     if t<91.229:
      strength=1.-S(t,90.958,91.229)
      v.poly([(-342,376),(-327,383),(-342,391)],R,0.,strength)
      v.line(-308,383,312,383,C,1.76,.49*strength)
  guide(v,t,a)
 if t<87.839:
  from seaphoto import lockup,SNAP
  with wash(v,1.-S(t,87.562,87.839)):lockup(v,SNAP)

def release(v,t):
 from silver import draw
 from prints import print2d
 def mount(v,j,u,**kw):
  if t>91.73:return print2d(v,j,u,**kw)
  f=S(t,91.264,91.662)
  w=720.+84.*f
  h=720.+176.*f
  y=-44.*(1.-f)
  v.sq(0.,y,w,h,C,5.*f)
  v.sq(0.,y,w,h,N,5.*f,f,5.*f)
  with v.at(.0,-44.):snapshot(v,j)
  v.latin(f'{j+1:02d}',-330,381,33,N,'mono',.08,f)
  v.line(-280,381,263,381,N,2,f)
  v.flower(318,380,26*f,R,C,-11)
 if t>=94.625:
  # Both views use precisely the same two prints across the wipe.
  from lastslot import groups
  groups(v)
 for j,p in sorted(plates(t),key=lambda row:row[1][2]):
  if j in (1,3) and t>=94.625:continue
  draw(v,j,*p,0.,True,False,j==2,mount)
def whole(v):
 t=v.t
 sky(v,t)
 if t<91.683:filmgate(v,t)
 if t>=READY:release(v,t)
