"""The pillow of the index meets the curved silhouette of one petal.
Keep the optical contact attached through both moving drawings."""
from paper import *
import offering as hand
import pollen,floret30 as f
import numpy as np
from dataclasses import replace
from functools import lru_cache
import math
raw=hand.reach
prior=hand.drawflower
style=f.tests[2]
RIM=1.106
last_provider=None
def pad(arm,mat):
 _,edge=arm.digits[0]
 knots=np.vstack((edge[0],np.reshape(edge[1],(3,2))))
 return np.asarray([hand.place(mat,q)for q in knots])
def endpts(p,z):
 a=1.-z
 return a**3*p[0]+3*a*a*z*p[1]+3*a*z*z*p[2]+z**3*p[3]
def contact(p,n):
 # Minimum of n dot the Bezier, not just the middle cusp.
 h=p@n
 a,b,c=np.diff(h)
 d=a+c-2.*b
 disc=(a-b)**2-d*a
 roots=[] if disc<0. else [a/(a-b+sqrt(disc)+1.e-12),a/(a-b-sqrt(disc)+1.e-12)]
 choices=[.0,1.,*[q for q in roots if 0.<q<1.]]
 points=[endpts(p,q)for q in choices]
 i=np.argmin(np.array(points)@n)
 return points[i],choices[i]
def direction(angle):return np.array([cos(radians(angle-18.)),sin(radians(angle-18.))])
def geometry(u,h):
 if last_provider is not None:return last_provider(u,h)
 return f.matrices(u,h,hand.SINK(u),style)
def fingerpoint(arm,mat,n):
 pt,k=contact(pad(arm,mat),n)
 return pt-.5*2.57*(mat[2]/1536.)*n,k
def correction(u,p,d,tr,m):
 x,y,r,h=p
 n=direction(h)
 touch,ratio=fingerpoint(d,tr,n)
 # Let a little ink from the fingertip sit beneath the white outline.
 # The pad remains visible even at half-size on a hand-held screen.
 hug=.778+.253*hand.SINK(u)
 return touch+n*hug-RIM*r*f.support(m,n)-np.asarray([x,y])
@lru_cache(12)
def endpoints(t):
 def here(u):
  tr,tip,p,d=raw(u)
  return correction(u,p,d,tr,geometry(u,p[3]))
 return here(t),(here(t+.0001)-here(t-.0001))*5000.
def away(u,t,width):
 a,b=endpoints(t)
 s=abs(t-u)/width
 if s>=1.:return np.zeros(2)
 return (1.-s)**2*((1.+2.*s)*a+(u-t)*b)
@lru_cache(256)
def reach(u):
 tr,tip,p,d=raw(u)
 if u<=.033 or u>=2.393:return tr,tip,p,d
 x,y,r,h=p
 m=geometry(u,h)
 # First let the flower ride the finger. After release it takes the
 # tangent with it, then gradually comes back to the previous orbit.
 if u<hand.LAND:off=away(u,hand.LAND,.341)
 elif u>hand.CAST:off=away(u,hand.CAST,.336)
 else:off=correction(u,p,d,tr,m)
 x+=off[0];y+=off[1]
 return tr,tip,(x,y,r,h),d
def matrix(a,t):
 return sk.Matrix.MakeAll(float(a[0,0]),float(a[0,1]),float(t[0]),float(a[1,0]),float(a[1,1]),float(t[1]),0.,0.,1.)
def covpath(c,a):
 p=sk.Path();p.addCircle(0.,0.,1.)
 p.transform(matrix(a,c))
 return p
def edge(v,c,axes,col):
 path=covpath(c[0],axes[0])
 for i in range(1,5):
  path.addPath(covpath(c[i],axes[i]))
 v.path(path,col)
def light(u,x,y):
 p=sat(u/2.4)
 L=np.asarray([1412.-54.*p-x,-(588.-177.*p-y),877.])
 L/=np.linalg.norm(L)
 return L
def brush(v,k,c,a,m,L,u):
 # Project one compact crescent on the moonward hill of the enamel.
 d=m[:3,:3]/np.linalg.norm(m[:3,:3],axis=0)
 n=d[:,2]
 facing=n@L
 l=np.asarray([L[0],-L[1]])-np.array([n[0],-n[1]])*.661
 theta=degrees(atan2(l[1],l[0]))
 e=1.+.11*sin(4.2*u)
 with v.at():
  v.c.concat(matrix(a,c))
  with v.at(0.,0.,1.,theta):
   v.curve([(.282,-.958),(.719,-.853,.979,-.455,.994,-.051),
     (.999,.287,.826,.606,.689,.695),(.919,.26,.864,-.548,.282,-.958),()],0xffffab62,a=k*min(.77,max(.16,.328+.592*facing)))
   v.curve([(.957,-.179),(.969,.052,.921,.293,.824,.427),
    (.955,.055,.862,-.008,.957,-.179),()],C,a=k*.69)
def enamel(v,k,c,a,m,L,u):
 # In the sphere's coordinates, directions of the eye and the lamp
 # determine the projected terminator. Use a clean two-colour crescent
 # on the far side and a smaller one by the key on the near side.
 M=m[:3,:3];image=M[:2,:].copy();image[1]*=-1.
 axes=np.linalg.solve(a,image)
 lamp=np.linalg.solve(M,L);lamp=lamp/np.linalg.norm(lamp)
 view=np.linalg.solve(M,[0.,0.,1.]);view/=np.linalg.norm(view)
 proj=axes@lamp
 beta=degrees(atan2(proj[1],proj[0]))
 facing=view@lamp
 load=style.reflect*k
 fall=.32+.61*sat(.93-facing)
 with v.at():
  v.c.concat(matrix(a,c))
  v.disc(0.,0.,1.)
  v.c.rotate(beta)
  # a single terminator arc, with the inside edge only
  t=max(-1.,min(1.,facing))
  r=1.331*t
  v.curve([(0.,-1.),(-r,-1.,-r,1.,0.,1.),(-1.2,1.1),(-1.2,-1.1),()],0xffc92823,a=fall*load)
  # Faint reflection on the rim closest to the moon.
  l=.104+.122*sat(.631+.63*facing)
  v.curve([(.474,-.889),(.474+.48,-.615,1.28,-.04,.833,.578),
    (1.08-l,.015,1.08-l,-.406,.474,-.889),()],0xffffa74d,a=load*(.23+.43*sat(facing)))
  occ=sat(2.8*(facing-.15))
  v.curve([(.864,-.405),(.951,-.309,.972,-.094,.924,-.021),
      (.922,-.182,.902,-.302,.864,-.405),()],C,a=load*occ*.785)
def draw(v,u,t):
 x,y,r,h=t
 if u<=.033 or u>=2.393:return prior(v,u,t)
 m=geometry(u,h)
 c,a,g=f.lenses(m)
 energy=f.air(u)*style.gleam
 L=light(u,x,y)
 k=energy*(.821+.179*hand.SINK(u))
 with v.at(x,y,r):
  edge(v,c*RIM,a*RIM,C)
  edge(v,c,a,R)
  if k>.0001:
   # The position of the key light is tied to the sky, not the
   # silhouette. Shadow tones stay within the print's red plate.
   view=m[:5,:3,2]
   lightness=(view@L)/np.linalg.norm(view,axis=1)
   c0=m[:5,:3,3]
   for i in range(5):
    if style.ease:
     enamel(v,k,c[i],a[i],m[i],L,u)
     continue
    shadow=sat(.79-lightness[i])
    v.path(covpath(c[i],a[i]),0xffbe2827,a=k*shadow*.718)
    brush(v,k,c[i],a[i],m[i],L,u)
   v.path(covpath(c[5]+np.asarray([-.023,-.017]),a[5]*1.112),0xffdb3527,a=energy*.81)
  v.path(covpath(c[5],a[5]),C)
  if k>.0001:
   v.dot(*(c[5]+np.asarray([.069,.069])),.054,WH,k*.952)
def plan(q,model=None):
 global style,last_provider
 style=q
 last_provider=model
 endpoints.cache_clear()
 reach.cache_clear()
 hand.reach=reach;pollen.reach=reach
 hand.drawflower=draw
def install():plan(f.tests[2])
