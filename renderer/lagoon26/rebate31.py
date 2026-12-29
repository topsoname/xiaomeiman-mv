"""Joinery common to the shop proof and the film. Coordinates: u from hinge,
vertical +y down the door, +z out into the room. 9 shoulders per leaf."""
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
@dataclass(frozen=True)
class Section:
 depth:float=11.58
 head:float=5.8
 toe:float=34.5
 reveal:float=6.6
 tide:float=.75
 moon:float=.57
 gap:float=.66
 slot:float=.69
 edge:float=.80
 glass:float=1.
 def shift(self,**kw):return Section(**{**self.__dict__,**kw})
P=Section()
rows=[P.shift(tide=.0,moon=.0,glass=.0,edge=.28,gap=.1,slot=.08),
      P,
      P.shift(depth=6.82,head=3.73,toe=36.,tide=.45,moon=.32,edge=.55,slot=.45,glass=.78),
      P.shift(head=7.8,toe=40.2,tide=.92,moon=.89,slot=.83,edge=.75,gap=.79,glass=.85),
      P.shift(head=4.9,toe=32.,tide=.38,moon=.44,gap=.81,slot=.28,glass=.45),
      P.shift(depth=10.1,head=4.12,toe=39.,reveal=5.1,tide=.69,moon=.57,edge=.84,gap=.53,slot=.68,glass=.79),
      P.shift(depth=9.75,head=6.97,toe=34.,tide=.47,moon=.79,edge=.86,gap=.39,slot=.75,glass=.52),
      P.shift(depth=10.8,head=5.7,toe=40.,tide=.97,moon=.75,edge=.69,gap=.54,slot=.61,glass=.82),
      P.shift(depth=10.9,head=5.69,toe=36.7,reveal=5.6,tide=.8,moon=.51,edge=.83,gap=.45,slot=.69,glass=.72),
      P.shift(depth=11.12,head=5.22,toe=33.23,reveal=4.87,tide=.74,moon=.45,edge=.74,gap=.56,slot=.48,glass=.56),
      P.shift(depth=10.87,head=4.51,toe=36.14,reveal=5.9,tide=.68,moon=.69,edge=.66,gap=.36,slot=.7,glass=.56),
      P.shift(depth=10.98,head=5.28,toe=33.99,reveal=5.4,tide=.64,moon=.41,edge=.89,gap=.55,slot=.52,glass=.5),
      P.shift(depth=11.27,head=5.44,toe=34.25,reveal=5.69,tide=.81,moon=.61,edge=.78,gap=.61,slot=.65,glass=.83),
      P.shift(depth=11.34,head=5.5,toe=35.01,reveal=5.51,tide=.87,moon=.34,edge=.77,gap=.59,slot=.47,glass=.71)]
F=13.1
LEFT=31.
RIGHT=257.
PITCH=64.
TRANSOM=-279.72
END=TRANSOM+PITCH*9
@lru_cache(80)
def blade(q):
 # Closed louvres. The lower edge is tucked behind the next blade.
 # Lips and the fine fillet of the bevel are separate planes, not strokes.
 d=q.depth
 h=q.head
 dt=.43*h
 def z(k):return d*(1.-1.65*(k-dt)/(65.-dt))
 contour=[(-1.4,z(-1.4)-3.2),(.82,d-.48),(h,d),(h+2.2,z(h+2.2)),
          (q.toe,z(q.toe)),(62.7,z(62.7)),(65.24,z(65.24)-1.22),
          (65.34,-d+.72),(62.3,-d),(61.3-h,-d+.36),(64.-q.toe,-z(q.toe)),
          (1.6,-z(62.4)),(-1.36,-z(64.7)+.61)]
 # Left and right ends are fitted into the two stiles. Only their spans
 # inside the mortise are ever photographed.
 a=np.array([[u,y,z] for u in (LEFT-.12,RIGHT+.12) for y,z in contour],float)
 assert max(abs(a[:,2]))<F-.21
 n=len(contour);faces=[(j,(j+1)%n,n+(j+1)%n,n+j)for j in range(n)]
 faces+=[tuple(reversed(range(n))),tuple(range(n,2*n))]
 return a,faces
def points(q):
 a,_=blade(q)
 return a[None]+np.array([[.0,TRANSOM+j*PITCH,.0]for j in range(9)])[:,None,:]
def joinery(q):
 # The wall of the cut, the thin edge and two broad inclined surfaces.
 h=q.reveal
 def rim(u,top,far,end,z):
  return [(u,top,z),(far,top,z),(far,end,z),(u,end,z)]
 d=1.84
 return np.array([rim(LEFT-h,TRANSOM-h,RIGHT+h,END+h,F),rim(LEFT-h+d,TRANSOM-h+d,RIGHT+h-d,END+h-d,F),
  rim(LEFT,TRANSOM,RIGHT,END,F-1.18),rim(LEFT,TRANSOM,RIGHT,END,-F+1.18),
  rim(LEFT-h+d,TRANSOM-h+d,RIGHT+h-d,END+h-d,-F),rim(LEFT-h,TRANSOM-h,RIGHT+h,END+h,-F)])
def profile(q):
 shape=joinery(q)
 return shape.reshape(-1,3),[(4*j+k,4*j+(k+1)%4,4*j+(k+1)%4+4,4*j+k+4)for j in range(5)for k in range(4)]
def board_key():
 start=np.array([351.25,-200.1])
 def bezier(row):
  A,B,C,D=row
  return [(1.-u)**3*A+3.*u*(1.-u)**2*B+3.*u*u*(1.-u)*C+u**3*D for u in np.linspace(0.,1.,23)]
 p=bezier(np.array([start,[343.25,-136.],[332.25,-121.],[281.25,-114.]]))
 cut=np.array(p+[np.array([x,-228.-y]) for x,y in reversed(p[:-1])])
 return cut
# Brass: y is the local upright, +z towards the audience.
def button_path(elev):
 # Corners are bevelled in cross-section, including a small recessed stalk.
 return [(11.8,.1),(13.4,2.48),(12.22,3.57),(6.1,3.97),(6.1,elev-6.4),
       (11.21,elev-6.1),(12.19,elev-5.04),(12.5,elev-2.51),(11.14,elev-.89),(9.34,elev)]
def button(elev,arm=1,slices=24):
 profile=button_path(elev)
 r=np.array([p[0] for p in profile])[:,None]
 z=np.array([p[1] for p in profile])[:,None]
 b=np.arange(slices).reshape(1,-1)*2.*np.pi/slices
 return np.stack([305.+r*np.cos(b),73.+r*np.sin(b),arm*(F+z)+0.*b],axis=-1)
def knob(q,arm):
 v=button(peg(q),arm)
 n=v.shape[1];m=v.shape[0]
 faces=[tuple([j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i]) for j in range(m-1)for i in range(n)]
 faces+= [tuple(reversed(range(n))),tuple(range((m-1)*n,m*n))]
 return v.reshape(-1,3),faces
def peg(q):
 return 11.1+14.59*(q.moon-.28)+2.27*q.tide
