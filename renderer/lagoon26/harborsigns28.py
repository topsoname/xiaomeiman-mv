"""Prints on opposite sides of the bridge. Keep the water and sky from
the original shot. Aim the light towards the little launch, once only."""
from passage import *
from mariner28 import Beacon,base
import passage
def ocean(v,t,j,cx):
 p=sk.Paint(pm(WH))
 colors=([0xff3a5590,0xff233f79,0xff162951] if j else [0xff78afe8,0xff4579dc,0xff3155ab])
 p.setShader(sk.GradientShader.MakeLinear([(0.,-22.),(.0,243.)],colors,[.0,.334,1.]))
 v.c.drawRect(sk.Rect.MakeXYWH(-592.,-22.,1184.,602.),p)
 with v.at():
  v.clip(-421.,-22.,842.,348.)
  q=t-191.076
  # The luminous ribbon narrows towards the horizon.
  pool(v,cx,-18.,145.,222.,P if j else 0xffffe7af,.125 if j else .249)
  v.line(-340.,-21.,340.,-21.,0xff96b2df if j else C,1.88,.72)
  for i in range(29):
   f=(i+.571)/29.;ang=i*2.317
   s=ang*.59+q*(2.21+.57*sin(ang*.75))
   strength=(.5+.497*cos(s))**1.61
   zz=f**1.58
   x=cx+sin(ang)*(73.-41.*f)+cos(s-.94*ang)*9.
   y=-18.+232.*zz+.87*sin(s+.88*ang)
   width=(7.+9.*(.5+.5*cos(2.178*i)))*(1.+.847*strength)
   wavelet(v,x,y,width,3.52+zz*1.76,0xfff9ce70 if j or i%3==1 else 0xfffff8dc,.724*strength)
  for i in range(12):
   m=1.997*i;f=(i+.327)*.083
   y=-11.+231.*f**1.82+2.*sin(m+q*1.833)
   x=(.3-.1*f)*sin(.687*m)*182. + sin(.51*m+q*1.577)*12. + (1. if i%2 else -1.)*(134.+34.*cos(m))
   k=min(1.,.53+.42*cos(m+q*1.67))
   w=9.+19.8*f+7.*cos(m)
   wavelet(v,x,y,w,4.73,0xff080f39 if j else 0xff1c4bac,.43*k)
   wavelet(v,x-3.5,y-2.04,.57*w,2.82,0xff9dceff,.66*k)
  l=Beacon('right'if j else'left',t)
  a=(S(t,192.431,192.632)*(.279+.733*l.onwater) if j else (.081+.487*l.onwater))
  for i in range(9):
   g=sin((t-191.3)*5.2+1.42*i)
   x=(185. if j else -202.)+sin(i*4.31+t*2.34)*(4.+.94*i)
   wavelet(v,x,-16.+i*4.115+.27*g,7.4-.42*i+2.5*g,3.31,GILT,.77*a*(.72+.28*g))
  orig.glint(v,t,cx,j)

def lightbeam(v,t):
 # A sector of the revolving lantern sweeps over the water. The light stays inside the print.
 a=S(t,192.414,192.601)*(1.-S(t,193.012,193.451))
 if a<=.001:return
 lighthouse=Beacon('right',t)
 # Reflect the circular aperture around its right-hand edge. Track a
 # highlight on the moving face, not the outside of the light room.
 dx,dy=lighthouse.pivot
 x=184.-.46*dx*.572
 y=-20.-173.*.46+.46*dy
 with v.at(x,y):
  # The optical centre and the ferry mast are 160 degrees apart at t=192.615.
  angle=sf.keys(t,((192.414,175.6,-44.),(192.615,160.3,-99.),(192.863,132.4,-116.),(193.15,100.,-87.),(193.474,81.,-37.)))
  v.c.rotate(angle)
  p=sk.Paint(pm(WH))
  p.setShader(sk.GradientShader.MakeLinear([(0.,0.),(446.,.0)],
     [tint(GILT,.579*a),tint(GILT,.247*a),tint(P,.13*a),tint(P,.0)],[.0,.253,.664,1.]))
  v.c.drawPath(shape((3.,-2.91),(447.,-48.),(447.,48.),(3.,2.91),()),p)
  pool(v,0.,0.,45.,45.,GILT,.59*a)
  v.oval(.0,.0,10.8,7.31,C,.765*a)


def portal(v,t,o,j):
 k=S(t,192.056,192.413) if j else S(t,191.248,191.476)
 u=t-191.076
 with o.portal(v):
  v.all(N if j else L)
  with o.layer(v,202.,k):
   sky(v,t,j)
   if not j:
    sx,sy=-52.+8.1*u,-78.-12.*u
    pool(v,sx,sy,212.,207.,0xffffaf54,.38)
    v.dot(sx,sy,134.,P,.266)
    v.dot(sx,sy,127.,R)
   else:
    x,y=64.-14.*u,-139.-3.*sin(u*2.8)
    pool(v,x,y,183.,175.,0xffffdc82,.141)
    orig.paper_moon(v,x,y,98.,3.*sin(3*u),P,1.165)
    for m,(x,y,w) in enumerate([(-181.,-94.,16.),(-63.,-145.,27.),(2.,-242.,9.),(-136.,-55.,4.),(-147.,-177.,4.),(-82.,-222.,6.)]):
     r=w*(.908+.23*sin(4.72*u-2*m))
     if w>=8.:v.star(x,y,r,C,1.,u*23.,.82)
     else:v.dot(x,y,r,C)
  with o.layer(v,104.,k):
   if not j:
    orig.cloud(v,-201.+32.*u,-171.+2.5*sin(2.*u),183.,C)
    orig.wingtip.flock(v,u)
   ridges(v,t,j)
   with v.at(-203. if not j else 184.,-16.7 if not j else -20.,.46 if not j else -.46,0.,.46):
    lighthouse=Beacon('right' if j else 'left',t)
    with v.at(0.,-173.):
     base(v,lighthouse,0xff516ca9 if j else N)
     lighthouse.tower(v)
     lighthouse.glint(v,.82 if not j else .729)
  with o.layer(v,0.,k):ocean(v,t,j,-15.+9.*u if not j else 17.-14.*u)
  if j:
   with o.layer(v,104.,k):lightbeam(v,t)

def install():
 orig.scene=portal
 passage.portal=portal
