"""The upper lobe rests against the pad, with its shadow clipped to the
enamel. Draw before the toe, so the silhouette of the paw never disappears."""
from paper import *
from dataclasses import replace
import catpress as toe,rp_lustre as active
import springcrest41 as snap,citrine41 as pin
from floret30 import lenses
from voyage_whale import pathxy
from touchspring30 import covpath
def touch(v,t,p,m,g,offset):
 # Cast the same sweeping lines as the paw; the footprint travels
 # toward its source as palm and flower come into contact.
 h=snap.lower(p)
 h+=offset
 v.curve([tuple(h[0]),*map(tuple,h[1:].reshape(3,6)),(499.,211.),(391.,232.),()],0xff8e1819,a=g)
def glaze(v,m,L,c,A,style,strength,order):
 # A parallel camera sees each quadric on the optical axis.
 # Set only the eye bearing, not the projected drawing centres.
 ortho=m.copy()
 ortho[:,:2,3]=pin.rig.eye[:2]
 return pin.shell(v,ortho,L,c,A,style,strength,order,1.)
def enamel(v,t,q,provider=snap.field):
 m,L,cast=provider(t,q)
 c,A,G=lenses(m)
 rim=snap.rim(t)
 g=G[0]*q.size*q.size
 mid=snap.origin+c[0]*q.size
 x=rim[:,0]-mid[0];u=1.-x*x/g[0,0]
 y=mid[1]+x*g[1,0]/g[0,0]-np.sqrt(np.maximum(.0,u)*(g[1,1]-g[1,0]**2/g[0,0]))
 gap=np.min(np.where(u>=0.,y-rim[:,1],1.e3))
 depth=1.-S(gap,-.74,7.16)
 strength=.58*S(t,98.155,98.41)+.19+.148*event(t,99.74,.84)
 with v.at(440.,396.,q.size):
  shape0=sk.Path()
  for pts in cast:shape0.addPath(pathxy(pts,True))
  v.path(shape0,0xff061630,a=.409*q.fog)
  style=replace(pin.rig.forms[22],light=q.fog*.96,bias=.79)
  glaze(v,m,L,c,A,style,strength,(4,0,3,1,2))
 with v.at():
  v.clipshape(covpath(snap.origin+c[0]*q.size,A[0]*q.size))
  touch(v,t,toe.push(t),m,.125+.151*depth,np.array([1.97,5.61-1.35*depth]))
  touch(v,t,toe.push(t),m,.19*depth,np.array([.57,1.92]))
def wire(q,provider=snap.field):
 earlier=toe.flower
 def arm(v,t):
  if t<98.06 or t>=101.7:return earlier(v,t)
  enamel(v,t,q,provider)
 toe.flower=arm
def install():wire(snap.looks[18])
