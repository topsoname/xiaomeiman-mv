"""Her far hand comes up underneath the kitten. The palm takes its
weight against the little round hip before the two faces come together.
Four tips curl around the side while the thumb stays behind it.
"""
from nestline import *
from nestpose import point,xyz
from stagebody import bend
import claspink as ci
import handfold as hf

PALM=local(170.,1188.,316.)
JOINT=local(117.,1310.,220.)
ARM=(local(293.,840.,-74.),local(187.,1510.,54.),local(186.,1187.,366.))
# The knuckles are at the flank. Each fingertip follows it in depth.
F=hf.native([p for r in [
 ((148.,1208.,219.),(112.,1164.,214.),(114.,1121.,176.),(140.,1084.,147.)),
 ((169.,1168.,308.),(234.,1134.,350.),(275.,1121.,375.),(309.,1117.,387.)),
 ((187.,1197.,318.),(257.,1163.,369.),(296.,1146.,384.),(330.,1142.,389.)),
 ((196.,1229.,324.),(261.,1193.,370.),(295.,1175.,387.),(324.,1166.,392.)),
 ((214.,1251.,309.),(263.,1219.,359.),(283.,1204.,377.),(306.,1191.,389.))]
 for p in r]).reshape((5,4,3))
class Cup:
 def __init__(self,q,dx=14.,dy=-53.,theta=7.):
  self.q=q
  self.m=0;self.s=s=1.205
  t=q.t
  # The support moves with the hip. For the visible pulse only the angle
  # changes. The roots keep their lengths as the fingers curl.
  a=S(t,205.698,206.172)
  drift=1.-a
  r=theta-3.46*drift+1.3*event(t,206.312,.285)-.78*q.squeeze
  from softair import HEART
  h=HEART(t)*(1.-S(t,204.12,205.032))
  self.fold=k=1.-S(t,203.842,204.954)
  p=q.rib(local(465.-7.*h,976.-24.*h,216.+5.*h))
  # Forearm opens first underneath the clasp, unseen behind its passenger.
  carry=q.body(PALM+vec(dx,dy,0.))
  via=local(177.,1341.,281.)
  down=S(t,203.977,205.093)
  support=lerp3(via,carry,S(t,204.963,205.381))
  self.center=lerp3(support,p,k)+vec(-17.*sin(pi*down),19.*sin(pi*down)**2,-21.*sin(pi*down))
  r=r*(1.-k)+k*(2.3-2.14*h)-3.6*event(t,204.417,.488)
  basis=Rxyz(3.*drift-2.38*q.squeeze,-4.7*drift,r)
  self.map=z=Bone(PALM,q.body.r@basis,self.center)
  self.digits=D=z(F)
  for i in range(1,5):
   row=F[i]
   hold=q.t-.017*i
   up=2.66*event(hold,206.103,.418)+1.53*event(hold,207.131,.369)-1.9*drift
   for j,d in enumerate(np.diff(row,axis=0)):
    D[i,j+1]=D[i,j]+z.r@Rxyz(.1*up,up*(.32,.74,1.)[j],-up*.13)@d
  self.points=project(D)@np.array((1.,1.j))/s
  self.w=W=z(JOINT)
  self.o=A=q.rib(ARM[0])+vec(.0,-12.*a,7.*drift)
  u,b,E,w,self.err=bend(*ARM,A,W,vec(-.247,1.,-.19))
  self.e=E
  self.elbow=point(E)/s
  self.wrist=point(w)/s
  self.ds=ds=[ci.Digit(self,j)for j in range(5)]
  # The manus is already turning away from us, so use the distal
  # direction of the wrist, not a nearly head-on view of the forearm.
  u=unit(point(self.center)-point(w))
  ur=unit(u+.285*unit(point(w)-point(E)))
  W0=self.wrist
  W1=W0-ur*52.6j
  W2=W0+ur*51.j
  e=self.elbow
  g=unit(W0-e)
  el=e-67.j*g
  er=e+64.j*g
  a,b,c,d=ds[1].hi
  z,y,x,j=ds[4].lo
  start=ci.arc(el+77.*g,W1-31.*ur,W1)
  path=[xy(el),start,ci.arc(W1+76.*ur,b-unit(b-a)*81.,b),*ds[1].hiPath[1:],*ds[1].end]
  self.splits=[]
  for i in range(1,4):
   line=ci.Line(ds[i],ds[i+1])
   self.splits.append(line)
   path.extend([line.drop,line.rise,*ds[i+1].end])
  path.extend([*ds[4].lowPath[:2],ci.arc(y-54.*unit(y-z),W2+36.*ur,W2),
               ci.arc(W2-54.*ur,er+76.*g,er),ci.arc(er-55.*g,el-51.*g,el),()])
  self.contour=shape(*path)
 def path(self):
  p=sk.Path(self.contour)
  p.transform(sk.Matrix.Scale(self.s,self.s))
  return p
 def paint(self,v):
  with v.at(.0,.0,self.s):
   p=self.contour
   v.path(p,ci.SKIN)
   with v.at():
    v.clipshape(p)
    for line in self.splits:line.draw(v)
    for d in self.ds[1:]:d.nail(v)
   v.path(p,DARK,4.5)
