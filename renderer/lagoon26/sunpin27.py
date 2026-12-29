"""Orthographic projection of the raised lip of the five petals.
The registration of the hub stays on lark27's trajectory; the last
sixty milliseconds before the actual photograph are unaltered.
"""
from pathlib import Path
import numpy as np
from paper import *
import json,hashlib
from indicate import xy,turn
import lark27 as flight,petalcatch as cat,flutter6_sky as sky
from flutter6_hand import wedge
from relay import pool
from breezy import breath
FIRST=4221
START=70.408
LAST=71.241
DENSITY=.912
buffer=(Path(__file__).resolve().parent/'blender'/'Porcelain01-rays.json').read_bytes()
assert hashlib.sha256(buffer).hexdigest()=='7cb38df46a06b0c26c9c9e14efccab0f40e41eb45a50c9f87a06f7c9a6ae60f0'
data=json.loads(buffer)
edge=np.array(data['outline'])*100.
plate=[data['data'][str(i)]for i in range(FIRST,4278)]
M,L,G,H=[np.array([r[k] for r in plate],float) for k in ('M','sun','lamp','air')]
flat=edge[:,0]-1j*edge[:,1]
def get(table,j,f):
 return table[j]*(1.-f)+table[j+1]*f
def shapeat(t):
 z,r,a,b=flight.gate(t)
 j=int(t*60.-FIRST)
 f=t*60.-FIRST-j
 m=get(M,j,f)
 real=get(L,j,f)
 gleam=get(G,j,f)
 air=get(H,j,f)
 m=m[0]-1j*m[1]
 # A subframe opens in the exact plane of the reflected illustration.
 flatbed=turn(a)*np.array((1.,-1j*b,.0))
 q=S(t,START,70.443)*(1.-S(t,71.154,LAST))
 m=lerp(flatbed,m,q)
 ink=flat.real*m[0]-flat.imag*m[1]+edge[:,2]*m[2]*air
 column=m[0]*real[0]+m[1]*real[1]
 return z,r,a,b,ink,m,column,gleam,air,real
def boundary(q):
 path=polygon([xy(p)for p in q])
 path.close()
 return path
def flightprint(v):
 t=v.t
 z,r,a,b,ink,m,column,gleam,air,sun=shapeat(t)
 edge=boundary(ink)
 dir=column/max(.001,abs(column))
 g=breath(t,70.499,70.623,70.864)
 if g>.001:sky.glow(v,*xy(z),124.,0xffffcd71,.43*g)
 power=air*DENSITY
 with v.at(*xy(z),r):
  if power>.001:
   ledge=-m[2]*4.45*air
   v.path(boundary(ink+ledge),0xffba3026,a=.773*power)
   v.path(boundary(ink+ledge*.47),0xffd83521,a=power)
  v.path(edge,R)
  if power>.001:
   with v.at():
    v.clipshape(edge)
    p=sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeLinear([xy(dir*(-65.)),xy(dir*68.)],
           [op(0xffac2825,.44*power),op(R,.0),op(0xffff9946,.421*power)],
           [.0,.452,1.]))
    v.c.drawPaint(p)
  # Continuity of the warm rim on the painted side of each petal.
  dv=turn(-a)*(2.7+4.5j)
  old=m[0]*dv.real-m[1]*dv.imag
  offset=lerp(old,-dir*(2.68+1.47*sun[2]),air)
  wedge(v,edge,*xy(offset),0xffffac5e,.684-.125*air)
  wedge(v,edge,*xy(-.96*offset),0xffbd2730,.45+.101*air)
  if power>.001:
   with v.at():
    v.clipshape(edge)
    for i,(value,shine,x,y,z0) in enumerate(gleam):
     density=sat((shine-.006)*20.)*power*(.25+.75*value)
     if density<.003:continue
     hot=100.*(m[0]*x+m[1]*y+m[2]*z0)
     # A moving band of amber, strongest on the two lobes near the key.
     tip=ink[(i*32+16)%len(ink)]
     d=S((dir.conjugate()*tip).real/max(1.,abs(tip)),-.335,.665)
     density*=.314+.686*d
     with v.at(*xy(hot),1.,degrees(atan2(hot.imag,hot.real))+86.):
      pool(v,.0,.0,24.,14.,0xffffb365,.361*density)
      if d>.003:
       v.curve([(-7.9,2.96),(-5.65,-1.13,.75,-4.16,6.8,-.92),
              (1.43,-1.24,-.57,.77,-4.29,2.72),(-6.17,3.83,-7.11,3.28,-7.9,2.96),()],
               0xffffe4a2,a=.851*density*d)
  # The projected ivory disc is deliberately matt; keep its existing
  # direction of reflected light at both ends of the camera move.
  mat=sk.Matrix.MakeAll(m[0].real,-m[1].real,.0,m[0].imag,-m[1].imag,.0,.0,.0,1.)
  v.c.concat(mat)
  v.dot(.87,2.12,16.12,0xffcc3033,.54)
  if power>.001:
   v.arc(.0,.0,16.31,-4.,165.,0xffc42d26,2.46,.584*power)
   v.arc(.0,.0,14.82,145.,116.,0xffffd48b,2.7,.712*power)
  v.dot(.0,.0,15.08,C)
  sx,sy=lerp(-4.,sun[0]*8.,air),lerp(-5.,-sun[1]*8.,air)
  v.dot(sx,sy,4.58,WH,.93)
def floret(v):
 if START<v.t<LAST:return flightprint(v)
 return original(v)
def released(v,t):
 if START<t<70.50:return flightprint(v)
 return raw(v,t)
def install():
 global original,raw
 if getattr(flight,'_sunpin27',False):return
 flight._sunpin27=True
 original=sky.floret
 raw=flight.cast
 sky.floret=cat.floret=floret
 flight.cast=released
