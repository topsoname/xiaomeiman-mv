"""Floating garden. Keep the eight fixed stems and the travelling one in their
blossoms, without changing one pixel on the outside contour of those flowers.
The navy leaves swing from their pedicels. The little red seeds have their
own orbit between the leaves and the blossoms. All distances in wheel space.
Call after conch22_blossom, before the turning flower and its spring.
"""
import conch22_blossom as loom
import stitch_bloom as b
from paper import N,C,R,U,S,lerp,sin,pi,event
from math import radians
from cmath import rect
def entry(f):return S(f,6480.16,6486.63)
import twiglens64 as spring


def span(f,i,z,r,s,k,u):
 # A stem finished 48 units behind the button on a full flower. Even
 # with round ends this can leave a 5.6 unit gap in a turning blossom.
 # Move only the hidden end. The ninth stem must reach the exact arm
 # length of its existing spring as the two-sided flower leans away.
 tack=entry(f)*(1.-S(f,6585.7,6599.6)if i==8 else 1.)
 return lerp(s,max(s,z-.377*r),tack)

def anchored(f,i,z,r,a,s,k,u):
 # Keep the petiole at the innermost tip instead of pivoting the whole
 # leaf on a transverse pin at its centre. Give the red bead a real gap.
 w=entry(f)
 turn=2.1*k+.617*a
 offset=57.
 d=lerp(a,turn,w)
 root=complex(z.real-r*.5,0.)
 z=lerp(z,root+rect(r*.5,radians(d)),w)
 p=complex(lerp(283.,lerp(475.,470.,w),k),-lerp(38.*k,offset*(.185+.815*k)+12.85*sin(pi*min(k,1.)),w))
 return z,d,p

def stalk(v,f,i,z,r,a,stop,k,u,sw,shine,star):
 w=entry(f)
 z,d,p=anchored(f,i,z,r,a,stop,k,u)
 # Upper contact at the base of the blade, hidden under the navy fill.
 arm=rect(r*.01,radians(d))
 root=z-50.*arm
 join=z-(33.+2.35j)*arm
 mid=.425*(root-277.)
 a0=lerp(stop,277.+mid.real,w)
 al=sw*S(u,0.,.211)
 v.line(277.,0.,a0,0.,N,5.,al)
 if w>.000001:
  left=complex(a0)
  dest=lerp(left,join,w)
  n1=lerp(left,root-.217*mid,w)
  n2=lerp(left,root+4.*arm,w)
  v.curve([(a0,0.),(n1.real,n1.imag,n2.real,n2.imag,dest.real,dest.imag)],N,5.,al)
 glint=lerp(star,277.+mid.real+.45,w)
 rad=lerp(shine,min(shine*.57,max(0.,mid.real-7.5)),w)
 # Leave breathing room at the base of the shorter leaf stems.
 # Keep one call per branch for the moving glint's branch index.
 v.star(glint,0.,rad*(1.-w),N)
 if r>.05:spring.bend(v,f,i,w,z,r,d,.78)
 v.dot(p.real,p.imag,10.*u*swallow(i,v.t),R)

def swallow(i,t):
 return 1.-S(t,110.089,110.209)if i==9 else 1.

def garden(v,t,x,r):
 u=t-b.FOCUS
 f=v.t*60.
 with v.at(x,518.,r/500.,7.*u):
  for i in range(18):
   offset=abs((20.*i+270.)%360.-180.)/180.
   at=107.793+.161*offset
   appear=S(t,at,at+.274)
   if appear<.001:continue
   bud=S(t,at+.035,at+.393)
   wave=event(t,at+.203,.359)
   k=bud+.064*wave
   angle=(1.-bud)*(-24. if i%2 else -8.)+3.3*wave
   with v.at(0.,0.,1.,i*20.):
    shy=S(t,110.081,110.331) if i==8 else .0
    edge=lerp(283.,395.,appear)
    limit=lerp(284.,397.,k)-9.*(1.-S(bud,.65,.94))if i%2 else lerp(283.,421.,k)
    stop=min(edge,max(278.,limit))
    star=min(stop-6.,lerp(277.,335.,appear))
    shine=(13.+10.*sin(u*4.+i))*bud*S(bud,.15,.57)
    if i%2==0:
     z=lerp(283.,443.,k)
     radius=(69.+7.*sin(u*3.+i))*k
     stop=span(f,i,z,radius,stop,k,bud)
     v.line(277.,0.,lerp(stop,278.,shy),0.,N,5.,appear*S(bud,.0,.211)*(1.-shy))
     v.star(star-52.*shy,.0,shine*(1.-shy),N)
     if i!=8 or t<b.sunlace.LIFT:
      v.flower(z,.0,radius,R if i%4 else U,C,i*15.+u*37.+angle)
    else:
     z=complex(lerp(284.,397.,k),6.*S(bud,.12,.72))
     stalk(v,f,i,z,159.*k,21.*sin(u*2.+i)+angle,stop,k,bud,appear,shine,star)
    v.dot(lerp(282.,300.,appear),38.*appear,10.*bud,R if i%2 else U)

def install():
 old=loom.sprouts;prior=b.branches
 if getattr(old,'_bud64',False):return
 def sprouts(v,t,x,r):
  if v.t*60.<=6480.16:return old(v,t,x,r)
  if t>=108.368:return b.branches(v,t,x,r)
  return garden(v,t,x,r)
 def branches(v,t,x,r):
  if v.t*60.<=6480.16:return prior(v,t,x,r)
  return garden(v,t,x,r)
 sprouts._bud64=True
 loom.sprouts=sprouts
 b.branches=branches
