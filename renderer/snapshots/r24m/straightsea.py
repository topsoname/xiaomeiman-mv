"""Matched prints of the same water. A window in the white foreground
leaves room for the lit disc, cut headland, and glitter beyond the boat."""
from accordions import *
from graphics import cloud,coast
import wingtip
from night import paper_moon
NAVY=0xFF203968
def glint(v,t,cx,j):
 # Six broken waves sample the same down-light.
 for k,(a,y,w)in enumerate([(-18,4,78),(28,13,96),(-13,24,64),(3,33,45),
                            (-36,47,36),(13,64,82),(-24,83,39),(25,134,70),
                            (-14,155,41),(26,176,26),(-28,193,51),(14,223,18)]):
  p=t*(4.04+.14*k)+k*2.615
  x=cx+a+9.5*cos(p)
  u=y-22.+1.6*sin(p*1.49)
  w*=1.+.246*sin(p*.73)
  c=(C if not j or k%3==1 else P)
  g=.2+.6*(.5+.5*sin(p))**1.9
  v.oval(x,u,w*.90,3.6+.85*cos(p*1.7),c,min(.98,g+.19))
  if k in (2,6,8,10):v.star(x+(-1)**k*.31*w,u,18.*g**1.74,C,1.,0.,.64)
 for m,(x,y,w)in enumerate(((-209.,7.,32.),(169.,45.,51.),(-146.,63.,34.),
                            (-116.,137.,61.),(133.,213.,34.),(-136.,189.,29.),
                            (211.,86.,30.),(84.,181.,32.))):
  wave=t*3.9+.76*m
  v.oval(x+16.*sin(wave),y+3.*cos(wave),w,2.63,C,.56+.24*cos(wave))
def sea(v,t,j,b=0.):
 v.box(-590.,-22.,1170.,600.,NAVY if j else U)
 glint(v,t,b,j)
def scene(v,t,o,j):
 k=S(t,192.056,192.413) if j else S(t,191.248,191.476)
 u=t-191.076
 z=o.size
 with o.portal(v):
  v.all(N if j else L)
  with o.layer(v,202.,k):
   if not j:
    v.dot(-52.+8.1*u,-78.-12.*u,127.,R)
   else:
    paper_moon(v,64.-14.*u,-139.-3.*sin(u*2.8),98.,3.*sin(3*u),P,1.165)
    for m,(x,y,w) in enumerate([(-181.,-94.,16.),(-63.,-145.,27.),(2.,-242.,9.),(-136.,-55.,4.),
                     (-147.,-177.,4.),(-82.,-222.,6.)]):
     r=w*(.908+.23*sin(4.72*u-2*m))
     if w>=8.:v.star(x,y,r,C,1.,u*23.,.82)
     else:v.dot(x,y,r,C)
  with o.layer(v,104.,k):
   if not j:
    cloud(v,-201.+32.*u,-171.+2.5*sin(2.*u),183.,C)
    wingtip.flock(v,u)
   with v.at(-203. if not j else 184.,-16.7 if not j else -20.,.46 if not j else -.46,0.,.46):
    coast(v,0.,0.,1.,N if not j else L,C,R)
    if j:
     v.sq(-2.,-173.,37.,31.,N)
     v.sq(-2.,-173.,28.,24.,mix(L,P,S(t,192.42,192.617)))
     v.dot(-2.,-173.,33.*event(t,192.44,.404),P,.22)
     v.star(-2.,-173.,52.*event(t,192.435,.381),P)
  with o.layer(v,0.,k):
   sea(v,t,j,(-15.+9.*u if not j else 17.-14.*u))
def views(v,t):
 x=left(t)
 y=right(t)
 x.frame(v,t,0)
 if x.inside:
  if x.oblique>.001:scene(v,t,x,0)
 else:portrait(v,t,x)
 if y.size>.002:
  y.frame(v,t,1)
  scene(v,t,y,1)
