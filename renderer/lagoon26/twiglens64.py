"""A small study in reversible bend. Each leaf has a fixed base, a
flexible vein of constant length, and its own amount of drag.
The geometry is material space, 100 units from base to tip.
"""
from math import radians,sin,cos
from cmath import rect
from functools import lru_cache
from paper import N,C,S,event,lerp
import conch22_blossom as loom,stitch_bloom as b

def rhythm(f,i):
 t=loom.phase(f/60.)
 at=107.793+.161*abs((20.*i+270.)%360.-180.)/180.
 bud=S(t,at+.035,at+.393)
 reach=bud+.064*event(t,at+.203,.359)
 return 2.1*reach+.617*(21.*sin(2.*(t-b.FOCUS)+i)-24.*(1.-bud)+3.3*event(t,at+.203,.359))

def curl(f,i,strength):
 # The turn of the wheel carries the base; the vein catches up.
 lag=5.65+.91*cos(i*2.1)
 d=2.04*(rhythm(f-lag,i)-rhythm(f,i))
 rise=1.-S(f,6488.,6546.)
 wet=(5.7+4.8*cos(1.63*i))*rise
 return radians(strength*(d-wet))*S(f,6480.16,6486.63)

def point(x,y,q):
 u=x*.01+.5
 if abs(q)<1.e-6:return complex(x,y*.81)
 phi=u*q
 # Integrated unit tangent along the midrib, normal offset for each edge.
 return complex(-50.+100.*sin(phi)/q,100.*(1.-cos(phi))/q)+rect(1.,phi)*(.81j*y)

def differential(x,y,dx,dy,q):
 return rect(1.,(x*.01+.5)*q)*complex(dx*(1.-.0081*q*y),.81*dy)
def ops(a,l,r,d,q):
 p=point(*a,q)
 e=point(*d,q)
 m=p+differential(*a,l[0]-a[0],l[1]-a[1],q)
 n=e+differential(*d,r[0]-d[0],r[1]-d[1],q)
 return (m.real,m.imag,n.real,n.imag,e.real,e.imag)
def xyz(p):return p.real,p.imag
def leaf(q,w,vein=0):
 if not vein:
  a=(-50.,0.);d=(50.,0.)
  return [xyz(point(*a,q)),ops(a,(-24.,-42.),(25.,-22.),d,q),ops(d,(24.,23.),(-28.,41.),a,q),()]
 a=(lerp(-51.,-42.,w),2.);d=(21.+8.*w,0.)
 e=(lerp(-48.,-42.,w),lerp(8.,2.,w))
 return [xyz(point(*a,q)),ops(a,(-31.,-2.),(-14.,-6.),d,q),ops(d,(-3.,-1.),(-26.,3.),e,q),()]
def bend(v,f,i,w,z,r,a,gain):
 q=curl(f,i,gain)
 with v.at(z.real,z.imag,.01*r,a):
  v.curve(leaf(q,w),N)
  v.curve(leaf(q,w,1),C)
