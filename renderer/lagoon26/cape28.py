"""Paper colours from the projected keeper's tower. The optical axis stays
on the existing registration. No static cel, raster warp or camera shake.
"""
from paper import *
from relay import pool,ray,tint,wavelet
from math import acos
import json,hashlib
raw=(Path(__file__).parent/'blender'/'Starboard01-rays.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6ab26c6497c62feec64afb6938be15bda8ca288c210c017ec7bda3c98447a883'
control=json.loads(raw)
profile=control['profile']
data={}
for name,track in control.pop('plates').items():
 first=min(map(int,track.keys()))
 data[name]=(first,np.array([track[str(first+j)]for j in range(len(track))]))
del raw,track
def sample(s,t):
 base,frames=data[s]
 n=min(len(frames)-2.00000001,max(1.,t*60.-base))
 i=floor(n);k=n-i
 a,b,c,d=frames[i-1:i+3]
 return b+.5*k*((c-a)+k*((2.*a-5.*b+4.*c-d)+k*(3.*(b-c)+d-a)))
def sky(m,d):return (m,d) if m<d else (d,m)
class Lantern:
 def __init__(self,scene,t):
  self.t=t
  self.wide=scene=='shore'
  self.night=scene=='moon'
  m=sample(scene,t)
  self.source,self.axis,self.direction,self.sea,self.sun=m[12:].reshape(5,3)
  self.m=m[:12].reshape(3,4)
  self.yaw=atan2(self.direction[0],-self.direction[1])
  self.a=atan2(self.axis[0],-self.axis[1])
  self.aim=cos(self.a-self.yaw)
  self.spin=sin(self.a-self.yaw)
  self.toward=max(0.,float(self.axis@self.direction))
  self.flash=self.toward**7.5
  self.onwater=max(0.,float(self.axis@self.sea))**9
  self.lit=1 if self.m[0,:3]@self.sun>.0 else -1
  self.sky=0xff8fb8ec if self.night else 0xffd2e5f7
  self.iron=0xff294078 if self.night else 0xff405785
  self.carmine=0xffbc3844 if self.night else 0xffd93c34
  self.edge=0xffff9365 if self.night else 0xffff965c
  self.eve=0xffecf4ff if self.night else C
  self.sill=0xff416198 if self.night else N
  self.paint=0xfff9f4ec if self.night else C
  (a,b,c,d),(e,f,g,h),(i,j,k,l)=self.m.tolist()
  def proj(x,y,z):
   w=1./(i*x+j*y+k*z+l)
   return (a*x+b*y+c*z+d)*w,(e*x+f*y+g*z+h)*w
  self.p=proj
  self.pivot=proj(*self.source)
 def ring(self,r,z,u):return self.p(r*sin(u),-r*cos(u),z)
 def face(self,r,z,a):return self.ring(r,z,self.yaw+a)
 def arc(self,r,z,start=-pi*.5,stop=pi*.5,n=14):
  return [self.face(r,z,start+(stop-start)*(i/n))for i in range(n+1)]
 def band(self,v,r1,r2,z1,z2,c,lo=-1.570796,hi=1.570796,a=1.,n=16):
  v.poly(self.arc(r1,z1,lo,hi,n)+self.arc(r2,z2,hi,lo,n),c,a=a)
 def strip(self,v,name,color,a=1.):
  self.band(v,*profile[name],color,a=a)
 def stroke(self,v,r,z,start,stop,c,w,alpha=1.):
  v.poly(self.arc(r,z,start,stop,10),c,w,alpha)
 def op(self,d,e):
  return sky(self.lit*d,self.lit*e)
 def opening(self,v,z,angle,r,w,h,lit):
  def silhouette(width,height,radius,base):
   pts=[]
   for a,b in ((-1.,-1.),(1.,-1.),(1.,1.),(-1.,1.)):
    rr=radius
    x=rr*sin(angle)+a*width*.5*cos(angle)
    y=-rr*cos(angle)+a*width*.5*sin(angle)
    pts.append(self.p(x,y,base+b*.5*height))
   return pts
  v.poly(silhouette(w,h,r,z),D)
  v.poly(silhouette(w+2.37,2.08,r+.41,z+h*.5),self.iron)
  u=z+(.14*h if z<44. else .31)
  spot=self.ring(r+.85,u,angle)
  fill=mix(0xff5779a6,0xffffce77,lit)
  if self.night:pool(v,*spot,15.,23.,P,lit*.263)
  v.poly(silhouette(w-4.49,h-4.12 if z>44. else .487*h,r+.53,u),fill)
  if z>44.:
   v.poly(silhouette(w-4.68,1.53,r+.8,u-1.18),0xff2e467a if not self.night else 0xffdd7d42,a=.84)
   if not self.night:v.poly(silhouette(w-4.61,2.29,r+.89,u+1.34),L,a=.896)
  elif not self.wide:
   v.dot(*self.ring(r+.81,z-4.08,angle+.112),1.12,P,.923)
 def gallery(self,v,front):
  side=.0 if front else pi
  r=35.
  # Far posts and the back rail are behind the iron lantern room.
  k=D if front else mix(D,self.iron,.75)
  for j in range(12):
   a=tau*(j+.5)/12.
   if (cos(a-self.yaw)>0.)!=front:continue
   v.line(*self.ring(r,159.,a),*self.ring(r,171.84,a),mix(D,self.iron,.71*S(-cos(a-self.yaw),0.,.236)),2.11)
  self.stroke(v,r,171.84,-pi*.5+side,pi*.5+side,k,2.36)
  if front:
   self.stroke(v,r,171.85,*self.op(.292,1.32),self.sky,1.05,.74)
 def tail(self,v):
  # A recessed doorway and a single keeper's lamp, aligned on the same
  # meridian even as the viewer moves along the line.
  # One coverage edge around all layers, including the red stripe.
  # Without the common matte, the pale undercoat showed a row of white
  # pinholes on the cold side at UHD.
  outline=polygon(self.arc(33.19,14.2)+self.arc(21.6,156.,pi*.5,-pi*.5))
  outline.close()
  v.c.saveLayer(rect4(-39.,6.,78.,164.),None)
  v.box(-39.,8.,78.,157.,self.paint)
  edge=-.69 if self.night else -.619
  shade=self.op(-1.571,edge)
  def shadow(r,s,u,z,c,reach,a):
   top=self.face(s,z,self.lit*reach)
   btm=self.face(r,u,self.lit*reach)
   v.poly([btm,top,(-40.*self.lit,top[1]),(-40.*self.lit,btm[1])],c,a=a)
  shadow(33.19,21.6,10.,160.,self.sky,edge,.918)
  shadow(33.19,21.6,10.,160.,self.iron,-1.108,.92)
  for threshold,rad,c,k in [(126.517,24.02,self.sky,.679),(138.42,23.,self.iron,.691)]:
   edge0=self.arc(rad,threshold)
   v.poly([(-40.,edge0[0][1])]+edge0+[(40.,edge0[-1][1]),(40.,10.),(-40.,10.)],c,a=k)
  r1,r2,z1,z2=profile['Stripe']
  lo=self.arc(r1,z1);hi=self.arc(r2,z2,pi*.5,-pi*.5)
  v.poly([(-40.,lo[0][1]),*lo,(40.,lo[-1][1]),(40.,hi[0][1]),*hi,(-40.,hi[-1][1])],R)
  a,b=self.op(-pi*.5,edge)
  lower=self.arc(r1,z1,a,b);upper=self.arc(r2,z2,b,a)
  left=-40.*self.lit
  if self.lit<0:lower.reverse();upper.reverse()
  v.poly([(left,lower[0][1]),*lower,*upper,(left,upper[-1][1])],self.carmine,a=.899)
  self.band(v,*profile['Stripe'],self.edge,*self.op(.762,1.083),.846,3)
  self.stroke(v,26.48,95.85,*self.op(-.031,.844),0xffffb38b,1.34,.677)
  outline.toggleInverseFillType()
  v.c.drawPath(outline,sk.Paint(BlendMode=sk.BlendMode.kClear,AntiAlias=True))
  v.c.restore()
  self.opening(v,118.43,.123,24.89,9.8,15.3,.9 if self.night else .0)
  self.opening(v,27.6,.18,32.1,13.4,24.,.803 if self.night else .04)
  self.strip(v,'Doorstep',D)
  self.stroke(v,34.,15.69,*self.op(-.36,1.366),self.iron,1.79,.941)
  self.strip(v,'Weatherboard',N)
  self.band(v,27.21,27.67,151.5,154.,self.iron,*self.op(.196,1.57))
 def lens(self,v,awake=1.):
  # Indigo glass and the rotating face of the condenser. The rear half
  # vanishes behind the pillar. The pane picks up the small reflection.
  self.band(v,23.46,23.46,157.,194.,D)
  self.strip(v,'Lantern glaze',self.iron)
  self.band(v,23.19,23.19,162.01,189.831,0xff638bba,*self.op(.396,1.378),.89)
  h=self.aim
  k=S(h,-.194,.303)
  fill=0xffffd792 if self.night else 0xffffe5ad
  edge=mix(0xff7b98bd,fill,max(.0,h)*.774)
  self.band(v,23.22,23.22,163.13,188.061,edge,-.877,.877,.764)
  diff=self.a-self.yaw
  if k>.001:
   width=.417
   a=atan2(sin(diff),cos(diff))
   lo=max(-pi*.5,a-width);hi=min(pi*.5,a+width)
   if hi>lo:
    self.band(v,23.53,23.53,163.38,186.6,fill,lo,hi,k)
    self.band(v,23.68,23.68,165.38,184.246,C,lo,hi,k*.83)
   x,y=self.pivot
   if h>.19:
    v.oval(x,y,13.04*h,13.04,P,.763*k)
    v.oval(x,y,9.83*h,9.83,C,.983*k)
  for j in range(6):
   a=tau*(j+.5)/6.
   if cos(a-self.yaw)<.0:continue
   v.line(*self.ring(23.2,160.1,a),*self.ring(23.2,190.85,a),D,2.37,S(cos(a-self.yaw),.014,.233))
  self.stroke(v,23.24,189.43,-1.53,1.53,D,3.03)
  self.stroke(v,23.24,161.6,-1.53,1.53,D,3.02)
  a=awake*(.29+.71*self.flash)
  mid=self.ring(22.996,175.28,self.yaw+atan2(self.spin,1.138))
  pool(v,*mid,35.2,31.97,P,.424*a)
  # A transmitted glimmer from the fixed burner, visible between passes.
  ambient=(.537 if self.night else .245)*(1.-S(h,-.19,.262))
  pool(v,*mid,16.,17.,0xffffdc86,ambient*.851)
  pool(v,*mid,8.04,9.,0xfffff0b3,ambient*.893)
 def hat(self,v):
  self.strip(v,'Eave',D)
  self.band(v,32.46,2.41,194.,221.75,R)
  self.band(v,32.46,2.41,194.,221.75,self.carmine,*self.op(-1.571,-.583))
  self.band(v,32.46,2.41,194.,221.75,self.edge,*self.op(.625,1.038),.845)
  self.stroke(v,32.17,194.36,*self.op(-.179,1.371),0xffffbf8c,1.21,.921)
  x,y=self.p(0.,0.,236.)
  v.line(*self.p(0.,0.,220.4),x,y,D,3.43)
  v.dot(x,y,5.08,R)
  v.dot(x+1.34*self.lit,y-1.34,1.65,0xffffcf9c,.972)
 def tower(self,v):
  self.tail(v)
  self.gallery(v,False)
  self.strip(v,'Gallery',N)
  self.strip(v,'Copper lip',self.iron)
  self.lens(v)
  self.hat(v)
  self.gallery(v,True)
  self.stroke(v,38.,156.,*self.op(-.046,1.402),self.sky,1.44,.825)
  self.stroke(v,38.,158.93,*self.op(.292,1.572),0xfff8af65,1.12,.844)
