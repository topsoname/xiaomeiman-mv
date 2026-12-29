"""The reverse angle of the girl in the glass. The seventh picture
will be taken from the pier that faces the last postcard.
"""
from lensmount import *
from notice import see
import voyage as vo
def pier(v,u):
 r=S(u,-.05,.504)
 v.all(mix(C,L,S(u,.107,.664)))
 z=out((u-.166)/.662)
 # See the same sun the boat passed under.
 x,y=1381.-203.*(1.-z),366.+194.*(1.-z)
 rad=(447-8*S(u,.82,2.69))*z
 v.dot(x,y,rad,P)
 for start,span in ((204.,28.),(238.,25.)):
  v.arc(x,y,rad+22.,start+8.*z,span*z,P,3.,.726)
 cloud(v,1930.-24.*u+284.*(1.-z),189.,396.,C)
 cloud(v,467.+25.*u,104.-174.*(1.-z),269.,C)
 for j,(x0,y0,m) in enumerate([(694.,187.,68.),(794.,146.,48.)]):
  gull(v,x0+28.*u,y0+.15*u+6.13*sin(3.*u+j),m*S(u,.394,.827),u+.125*j,N,4.12*cos(1.18*u+j))
 with v.at(0,484.*(1.-r)):
  seaside(v,u,r)
def seaside(v,u,r=1.):
  v.poly([(0,753),(91,711),(374,748),(460,733),(825,758),(1058,702),(1549,746),(1944,674),(1944,771),(0,771)],J)
  v.box(0,755,1920,187,U)
  v.box(0,755,1920,8,mix(L,U,.42))
  for j in range(37):
   x1=(u*36.+j*179.+(j%3)*117.)%2118.-97.
   y1=778.+(j*13)%85.
   d=cos(j*1.92+u*3.6)
   v.bar(x1,y1,39.+d*19.,0.,C if j%3 else L,2.+(j%3),.736+d*.254)
  coast(v,94.,780.,.587,N,C,R)
  with v.at(502.+76.*u,831.+4.*sin(u*4.1),.733,2.6*sin(u*3.9-.32)):
   boat(v,0.,0.,1.,C,N,R)
   v.bar(-23.,3.,263.,0.,C,3.5)
  for j in range(3):
   v.bar(354.+76.*u-j*37.,812.+9.*j+4.*sin(4.18*u-1.232*j),45.+25.*sin(u*3.432-j*1.72),0.,C,2.6)
  base=877.
  v.box(0,base,1920,243,N)
  v.line(0,base+11.,1920,base+11.,C,4.)
  for j in range(17):
   xx=j*153.-205.+(1.-r)*77.
   v.line(xx,base+24.,xx+.32*(xx-1177.),1099.,C,2.6,.38)
  v.oval(1384.,918.,1049.,46.,N)
  v.oval(1367.,919.,923.,23.,D)
def kitten(v,u):
 see(v,u)
 v.sq(-224,-212,81,44,C,9)
def alert(v,u):
 k=fly(u,1.234,.409)*(1.-S(u,1.77,2.063))
 if k>.002:heads(v,-224.,-232.,95.,N,-97.,k,7.6)
def sing(v,u):
 v.sing('so',351,292,135,N,'m700',1.29,0,2,how='bloom')
 v.sing('so',506,517,158,N,'m900',1.12,2,6,how='hit',lead=.216)
 v.flower(591,277,46*fly(u,.51,.52),R,C,u*52)
def towards(v,u):
 v.all(C)
 k=camera_path(u)
 if u>-.083:
  pier(v,u)
  with k.hinge(v):
   with v.at(0,-16.):
    kitten(v,u)
    camera_case(v)
    alert(v,u)
 develop(v,u,k)
 if u<.14:
  age=v.t-179.52
  p=sat(age/STEP)
  if u<-.016:vo.trim(v,age,p,961.,526.,360.+18.*(1.-sc(p)),1.-S(u,-.17,-.016))
  vo.finery(v,age,p)
 if u>.06:sing(v,u)
