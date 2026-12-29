from paper import *
from relay import pool,ray
import foamveil30 as water,nectar30 as f,poppy30 as film
from touchspring30 import edge,covpath
import numpy as np
def live(t,angle,c):
 return f.matrices(t,angle,.0,f.Bend(c.bank,c.twist,c.flex)),f.glow(t)
def draw(v,t,c,p,r,h):
 if t>=3.051 or r<.1:return water.plain(v,t,c,p,r,h)
 u=t-1.42
 shape,light=read(u,h,c)
 offsets,ax,product=f.lenses(shape)
 w=f.weight(u)
 k=w*S(u,.02,.253)*c.hand
 with v.at(p.real,p.imag,r):
  if u>-.031:edge(v,offsets*1.106,ax*1.106,mix(R,C,S(t,1.389,1.449)))
  edge(v,offsets,ax,R)
  if k>.001:
   for i in range(5):
    film.illuminate(v,k,offsets[i],ax[i],shape[i],light,u)
   film.groove(v,u,k,offsets,ax)
   v.path(covpath(offsets[5]+np.array([-.02,-.015]),ax[5]*1.13),0xffba2a22,a=.71*k)
  x,y=offsets[5]
  scale=max(1.,(4.86*(1.-S(t,1.423,1.577)))/(r*.224))
  v.path(covpath(offsets[5],ax[5]*scale),C)
  if t<1.651:
   with v.at(x,y):water.spangle(v,t,r)
  if k>.003:v.dot(x+.061,y+.041,.082,WH,k)
def plan(index,readout=None):
 global read
 read=live if readout is None else readout
 film.palette=film.plans[6]
 water.configure(index,draw)
def install():plan(5)
