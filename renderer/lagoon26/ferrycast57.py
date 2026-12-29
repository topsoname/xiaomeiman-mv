"""Camera and geometry for the two-print crossing.
Each projection is calibrated back onto the inked deck and lantern glass."""
from pathlib import Path
import numpy as np
import lampboat as launch
import shoal6_cut as cut
from mariner28 import Beacon
from math import *
import hashlib
root=Path(__file__).parent
dock=root/'blender'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
origin=np.array([960.,540.])
focal=2260.
critical=cut.HIT
def unproject(xy,z):
    # Blender camera points down -Z.
    p=(xy-origin)*np.array([1.,-1.])*(z[...,None]/focal)
    return np.concatenate([p,-z[...,None]],axis=-1)
def frames(t):
    o=cut.g.right(t)
    L=o.O+104.*o.normal
    lamp=Beacon('right',t)
    local=np.array([184.-.46*.615*lamp.pivot[0],-20.-173.*.46+.46*lamp.pivot[1]])
    pos=origin+focal*(L[:2]+local)/L[2]
    x,y,z,yaw,tilt,roll=cut.sf.rock(t)
    b=launch.Board(t,yaw,tilt)
    s,c=sin(radians(roll)),cos(radians(roll))
    turn=np.array([[c,-s],[s,c]])
    keys=[(24.,-123.,0.)]+[a[2]for a in cut.cabinlights()]
    def place(points):
        pk=np.array(points)@np.array(b.A).T
        q=b.D-pk[:,2]
        p=(pk[:,:2]*(b.D/q[:,None]))@turn.T*z+[x,y]
        # The ship travels out of the sheet and back into a diorama.
        # Retain the entrance pupil of the drawn camera at each depth.
        depth=(2138.+192.*(1.-z))*(q/b.D)
        return p,unproject(p,depth)
    ink,points=place(keys)
    actual=np.array([b.pt(*p) for p in keys])@turn.T*z+[x,y]
    assert np.max(abs(ink-actual))<1.e-8
    return pos,L[2],local,actual,points,place,b
def geometry(t,b):
    faces=[];ink=[];names=[];V=[]
    def face(ids,c):
        faces.append(ids);ink.append(c)
    def tube(series,cols):
        rings=[]
        for layer in series:
            rings.append(list(range(len(V),len(V)+len(layer))))
            V.extend(layer)
        face(rings[0],cols[0])
        for j,(a,h)in enumerate(zip(rings,rings[1:])):
            for k in range(len(a)):face([a[k-1],h[k-1],h[k],a[k]],cols[j+1])
        face(rings[-1][::-1],cols[-1])
    def walls(x0,x1,y0,y1,d):
        tube([[(x1,y,d),(x1,y,-d),(x0,y,-d),(x0,y,d)]for y in (y0,y1)],[1,0])
    tube([launch.ring(*a)[::2]for a in ((1.,-32.,97.,23.,.77,-4.),(.75,-23.,92.,21.8,.81,-3.),
         (.36,-17.,88.,20.,.83,-2.3),(-2.,-.46,77.,17.,.80,-.5),(-3.,4.,74.,16.,.81,-.5))],[0,0,2,0,1])
    tube([launch.ring(-48.,y,10.,8.,1.)[::4]for y in (-94.5,-88.,-55.)],[1,1,2])
    walls(-69.,58.,-56.,-31.,18.)
    walls(-31.,44.,-78.,-56.,14.)
    windows=[]
    for r,j,(x,y,z)in cut.cabinlights():
        k=len(V);windows.append(k)
        V.extend([(x+dx,y+dy,z+.098)for dx,dy in [(-5.3,-5.8),(5.3,-5.8),(5.3,5.8),(-5.3,5.8)]])
        face(list(range(k,k+4)),1)
    tube([launch.ring(24.,y,1.59,1.59,1.)[::7]for y in (-123.,-78.)],[3,1])
    flag=launch.waveflag(t)
    k=len(V)
    V.extend([(x,y-120.,z)for x,y,z in flag])
    V.append((flag[13][0],flag[13][1]-112.,flag[13][2]))
    V.extend([(x,y-104.,z)for x,y,z in flag[::-1]])
    face(list(range(k,len(V))),2)
    return np.array(V),np.array([len(a)for a in faces]),np.concatenate(faces),np.array(ink),windows
def solve(t):
    p,w,local,u,points,place,b=frames(t)
    v,m,faces,color,index=geometry(t,b)
    q,W=place(v)
    glass=unproject(p,w)
    return p,w,local,u,points,glass,W,q
