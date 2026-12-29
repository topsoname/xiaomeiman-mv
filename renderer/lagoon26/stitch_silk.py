"""The measuring tapes close to form the rim of a single embroidery hoop."""
from paper import *
from indicate import xy,turn
from sunlace import fade
import spool
import stitch_palm as paw
import haberdashery as h
from stitch_stage import mount
A=119.82
B=120.552
def cat(v,u,dip=0.):
 z=complex(h.X(u),h.Y(u))+dip*1j
 with v.at():
  v.disc(*xy(h.HOOP),h.RADIUS+.05)
  v.c.translate(.0,dip)
  h.bust(v,u)
 with v.at(.0,dip):h.mitten.outline(v,paw.arm(u))
 with v.at(*xy(z),h.SIZE):
  g=h.expression(u)
  c=h.cloth(g,u)
  h.tails(v,c);h.collar(v,c,.0j);h.knot(v,c)
  face=h.Head(g);face.show(v,8.23,False)
  for a,b,d,w in h.tips(face):h.stroke(v,a,b,d,w)
from stitch_silver import layer,mask,smooth_run
def center2(t):
 q=res(t,120.078,120.532)
 p=.42*S(q,.0,1.)+.58*smooth_run(q,.294)
 z=lerp(960.+537.j,h.HOOP,p)-9.7j*sin(pi*p)
 radius=lerp(411.,h.RADIUS,p)-8.5*sin(pi*p)
 return z,radius,p
def field(v,t,z,r,p):
 u=t-spool.START
 stop=S(t,120.082,120.254)
 tape=S(t,120.084,120.294)
 cloth=S(t,120.112,120.39)
 with v.at(*xy(z)):
  if cloth<=.0:v.dot(.0,.0,r,L)
  elif cloth>=1.:v.dot(.0,.0,r,P)
  if cloth>.0:
   with v.at():
    v.disc(.0,.0,r)
    if cloth<1.:
     a=lerp(696.,-712.,.36*res(t,120.142,120.329)+.64*cloth)
     layer(v,.0j,turn(159.2),[(a-184.,L),(a-72.,mix(L,C,.446)),(a+9.,mix(L,C,.72)),(a+134.,P)])
    k=204.*(1.-cloth)
    v.poly([(-422.+k,-488.),(-278.+k,-488.),(98.+k,491.),(-42.+k,491.)],C,.0,.25*cloth)
    v.poly([(-137.+k,-488.),(-67.+k,-488.),(309.+k,491.),(241.+k,491.)],C,.0,.25*cloth)
  for mid,side in ((180.,-1.),(.0,1.)):
   measure=u-(.282 if side>0 else .13)
   mid+=side*(1.8-.9*ease(res(t,spool.START,spool.ZERO))+2.9*event(measure,.03,2.21))*(1.-stop)
   radius=lerp(371.,r+4.5,stop)
   # The tape ends leave a clear gap for the shoes before the last turn.
   length=54.+12.*S(t,120.082,120.211)+24.*S(t,120.204,120.269)
   w=27.*(1.-tape)
   ink=lerp(2.6,9.,stop)
   ink_color=mix(N,h.INK,stop)
   if 2.*w>ink:
    v.arc(.0,.0,radius,mid-length,length*2.,C,2.*w)
    for edge in (radius-w,radius+w):
     v.arc(.0,.0,edge,mid-length,length*2.,ink_color,ink)
   else:v.arc(.0,.0,radius,mid-length,length*2.,ink_color,2.*w+ink)
   for sign in (-1.,1.):
    pos=pt(.0,.0,radius,mid+length*sign)
    if 2.*w>ink:v.arc(*pos,w,mid+length*sign-(180. if sign<0. else 0.),180.,ink_color,ink)
    v.dot(*pos,10.*(1.-tape),R)
    v.dot(*pos,4.*(1.-tape),C)
   if tape<.999:
    for j in range(-20,21):
     ang=mid+j*(length-5.2)/20.
     size=[34,12,16,16,12][j%5]*(1.-tape)
     out=radius+w-1.
     v.line(*pt(.0,.0,out-size,ang),*pt(.0,.0,out,ang),N,3.75 if j%5==0 else 2.15,1.-tape)
  for j in range(69):
   phi=j*360./69
   lag=.137*(1.-cos(radians(phi+37.)))
   open_=S(t,120.147+.43*lag,120.372+.556*lag)
   if open_>.0:v.arc(.0,.0,r+24.,phi,2.56*open_,R,4.43,open_)
def divide(v,t,z,old):
 cloth=S(t,120.112,120.39)
 a=lerp(696.,-712.,.36*res(t,120.112,120.39)+.64*cloth)
 mask(v,z,turn(159.2),a+(18. if not old else -18.),154.,not old)
def exit2(v,t,z,shadows):
 w=1.-S(t,120.052,120.173)
 if w>.0001:
  with fade(v,w):spool.words(v)
 age=1.-S(t,120.129,120.237)
 if age>.0001:
  with fade(v,age):
   with v.at(*xy(z),1.-.105*S(t,120.085,120.253)):
    v.c.translate(-960.,-537.)
    if shadows:spool.shade(v)
    spool.girl(v)
   if t>120.115:divide(v,t,z,True)
def enter2(v,t,z,r):
 alpha=S(t,120.232,120.336)
 u=t-h.ZERO
 if alpha>.0001:
  dip=32.*(1.-S(t,120.184,120.522))
  with fade(v,alpha):
   with v.at(*xy(z),r/h.RADIUS):
    v.c.translate(*xy(-h.HOOP))
    cat(v,u,dip)
   if t<120.37:divide(v,t,z,False)
 h.jewels(v,u)
def carry(v):
 t=v.t;u=t-h.ZERO
 v.all(C)
 spool.strand(v,t)
 z,r,p=center2(t)
 if t<120.078:
  v.dot(960.,537.,411.,C)
  with fade(v,1.):spool.plate(v,t-spool.START,res(t,spool.START,spool.ZERO))
 elif t<120.539:field(v,t,z,r,p)
 else:h.hoop(v,u)
 exit2(v,t,z,t>=120.078)
 if t<120.543:enter2(v,t,z,r)
 else:paw.portrait(v,u)
 spool.flower(v,t)
 h.labels(v,u)
def install():mount('silk',A,B,carry)
