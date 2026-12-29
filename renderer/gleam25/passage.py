"""Light passes from one photographic plate to another with the little ferry."""
from paper import *
import straightsea as orig
import seafold as sf
import accordions as gates
from lampboat import Board
from relay import pool,ray,wavelet,tint
from math import exp
DUSK=0xff172b53
VIOLET=0xff334f90
PINE=0xff254679
GILT=0xffffde87

def sky(v,t,j):
 if j:
  c0,c1,c2=0xff101d41,0xff1e3765,0xff627ec3
 else:
  c0,c1,c2=0xff92c5f4,0xffc4e3fb,0xffffdfa0
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeLinear([(0.,-274.),(0.,-12.)],[c0,c1,c2],[.0,.66,1.]))
 v.c.drawRect(sk.Rect.MakeLTRB(-425.,-409.,425.,342.),p)

def ridges(v,t,j):
 # Two headlands on the sunward and lee side from either end of the bay.
 for sign in [1.,-1.]:
  with v.at(0.,-21.,sign,0.,1.):
   b=(1 if sign>0. else 0)^j
   v.c.translate((-1 if b else 1)*6.*(t-192.8),.0)
   v.curve([(65.,2.),(94.,-4.,134.,-27.,163.,-25.),
      (202.,-23.,217.,-58.,281.,-52.),(368.,-59.),(357.,11.),(66.,11.),()],
      (0xff425e9a if j else 0xff8db4e7),a=.85)
   v.curve([(109.,5.),(143.,-3.,188.,-13.,210.,-13.),
       (235.,-13.,255.,-24.,294.,-24.),(353.,-25.),(353.,5.),()],
       0xff233c73 if j else 0xff5d86cf)
   if j:
    a=S(t,192.01,192.493)
    for i,(x,y)in enumerate(((149.,-3.6),(159.,-5.2),(176.,-8.),(221.,-10.6),(231.,-13.),(244.,-14.))):
     v.dot(x,y,1.54 if i%2 else 2.02,P if i%3 else C,(.73+.2*sin(t*4.+i))*a)
def lightbeam(v,t):
 # A sector of the revolving lantern sweeps over the water. The light stays inside the print.
 a=S(t,192.414,192.601)*(1.-S(t,193.012,193.451))
 if a<=.001:return
 with v.at(184.92,-99.58):
  # The optical centre and the ferry mast are 160 degrees apart at t=192.615.
  angle=sf.keys(t,((192.414,175.6,-44.),(192.615,160.3,-99.),(192.863,132.4,-116.),(193.15,100.,-87.),(193.474,81.,-37.)))
  v.c.rotate(angle)
  p=sk.Paint(pm(WH))
  p.setShader(sk.GradientShader.MakeLinear([(0.,0.),(446.,.0)],
     [tint(GILT,.579*a),tint(GILT,.247*a),tint(P,.13*a),tint(P,.0)],[.0,.253,.664,1.]))
  v.c.drawPath(shape((3.,-2.91),(447.,-48.),(447.,48.),(3.,2.91),()),p)
  pool(v,0.,0.,45.,45.,GILT,.59*a)
  v.sq(0.,0.,12.,8.33,C,1.8,a)

def ocean(v,t,j,cx):
 p=sk.Paint(pm(WH))
 colors=([0xff3a5590,0xff233f79,0xff162951] if j else [0xff78afe8,0xff4579dc,0xff3155ab])
 p.setShader(sk.GradientShader.MakeLinear([(0.,-22.),(.0,243.)],colors,[.0,.334,1.]))
 v.c.drawRect(sk.Rect.MakeXYWH(-592.,-22.,1184.,602.),p)
 with v.at():
  v.clip(-421.,-22.,842.,348.)
  q=t-191.076
  # The luminous ribbon narrows towards the horizon.
  pool(v,cx,-18.,145.,222.,P if j else 0xffffe7af,.125 if j else .249)
  v.line(-340.,-21.,340.,-21.,0xff96b2df if j else C,1.88,.72)
  for i in range(29):
   f=(i+.571)/29.;ang=i*2.317
   s=ang*.59+q*(2.21+.57*sin(ang*.75))
   strength=(.5+.497*cos(s))**1.61
   zz=f**1.58
   x=cx+sin(ang)*(73.-41.*f)+cos(s-.94*ang)*9.
   y=-18.+232.*zz+.87*sin(s+.88*ang)
   width=(7.+9.*(.5+.5*cos(2.178*i)))*(1.+.847*strength)
   wavelet(v,x,y,width,3.52+zz*1.76,0xfff9ce70 if j or i%3==1 else 0xfffff8dc,.724*strength)
  for i in range(12):
   m=1.997*i;f=(i+.327)*.083
   y=-11.+231.*f**1.82+2.*sin(m+q*1.833)
   x=(.3-.1*f)*sin(.687*m)*182. + sin(.51*m+q*1.577)*12. + (1. if i%2 else -1.)*(134.+34.*cos(m))
   k=min(1.,.53+.42*cos(m+q*1.67))
   w=9.+19.8*f+7.*cos(m)
   wavelet(v,x,y,w,4.73,0xff080f39 if j else 0xff1c4bac,.43*k)
   wavelet(v,x-3.5,y-2.04,.57*w,2.82,0xff9dceff,.66*k)
  a=S(t,192.46,192.78) if j else .19
  for i in range(9):
   g=sin((t-191.3)*5.2+1.42*i)
   x=(185. if j else -202.)+sin(i*4.31+t*2.34)*(4.+.94*i)
   wavelet(v,x,-16.+i*4.115+.27*g,7.4-.42*i+2.5*g,3.31,GILT,.77*a*(.72+.28*g))
  orig.glint(v,t,cx,j)

def portal(v,t,o,j):
 k=S(t,192.056,192.413) if j else S(t,191.248,191.476)
 u=t-191.076
 with o.portal(v):
  v.all(N if j else L)
  with o.layer(v,202.,k):
   sky(v,t,j)
   if not j:
    sx,sy=-52.+8.1*u,-78.-12.*u
    pool(v,sx,sy,212.,207.,0xffffaf54,.38)
    v.dot(sx,sy,134.,P,.266)
    v.dot(sx,sy,127.,R)
   else:
    x,y=64.-14.*u,-139.-3.*sin(u*2.8)
    pool(v,x,y,183.,175.,0xffffdc82,.141)
    orig.paper_moon(v,x,y,98.,3.*sin(3*u),P,1.165)
    for m,(x,y,w) in enumerate([(-181.,-94.,16.),(-63.,-145.,27.),(2.,-242.,9.),(-136.,-55.,4.),(-147.,-177.,4.),(-82.,-222.,6.)]):
     r=w*(.908+.23*sin(4.72*u-2*m))
     if w>=8.:v.star(x,y,r,C,1.,u*23.,.82)
     else:v.dot(x,y,r,C)
  with o.layer(v,104.,k):
   if not j:
    orig.cloud(v,-201.+32.*u,-171.+2.5*sin(2.*u),183.,C)
    orig.wingtip.flock(v,u)
   ridges(v,t,j)
   with v.at(-203. if not j else 184.,-16.7 if not j else -20.,.46 if not j else -.46,0.,.46):
    orig.coast(v,0.,0.,1.,N if not j else L,C,R)
    if j:
     v.sq(-2.,-173.,37.,31.,N)
     v.sq(-2.,-173.,28.,24.,mix(L,P,S(t,192.42,192.617)))
     v.dot(-2.,-173.,33.*event(t,192.44,.404),P,.22)
     v.star(-2.,-173.,52.*event(t,192.435,.381),P)
  with o.layer(v,0.,k):ocean(v,t,j,-15.+9.*u if not j else 17.-14.*u)
  if j:
   with o.layer(v,104.,k):lightbeam(v,t)

def waterclip(t):
 a,b=gates.left(t),gates.right(t)
 field=sk.Path()
 for win in (a,b):
  if win.size<.002:continue
  r=polygon([gates.xy(w)for w in win.rim(None,-2.92)]);r.close()
  field=sk.Op(field,r,sk.PathOp.kUnion_PathOp)
 h=sf.bridge(t)
 if h>.002:
  p=sf.cutline(a.x,b.x,lambda x:sf.surface(x,t))
  mid=[(x,y+34.6*h*(.39+.61*event(x,a.x,b.x-a.x)**.65))for x,y in p]
  r=polygon(p+mid[::-1]);r.close()
  field=sk.Op(field,r,sk.PathOp.kUnion_PathOp)
 return field

def echo(v,t,brd,x,y,z,theta):
 # Project the real hull and the two rows of lit windows. The keel is the mirror plane;
 # displacement varies with water height, never with a screen-space thumbprint.
 k=S(t,191.318,191.639)
 if k<=.001:return
 with v.at():
  v.clipshape(waterclip(t))
  ang=radians(theta);sn,cs=sin(ang),cos(ang)
  def xy(x0,y0,d):
   u,v=brd.pt(x0,y0,d)
   return x+z*(cs*u-sn*v),y+z*(cs*v+sn*u)
  dark=S(t,192.361,192.742)
  for j,(dy,w,h,shift,col) in enumerate(((4.,83.,8.,-4.,0xff11264d),(9.,67.,5.,3.,0xff687dbc),(13.,58.,4.8,6.,R),(17.,52.,5.8,1.,C),(21.,49.,4.,-4.,0xff162f68))):
   A=xy(shift-w,-dy,11.)[0]
   B=xy(shift+w,-dy,11.)[0]
   if B<=A:continue
   n=18
   tube=[]
   for i in range(n+1):
    f=i/n
    u=A+(B-A)*f
    phase=1.24*(u-x)/24.-(t-192.)*6.35+.37*j
    u+=5.*z*sin(phase+.21*j)
    line=sf.surface(u,t)+z*(dy+1.62*cos(phase)+.75*sin(phase*1.79+j))
    tube.append((u,line,h*z*(.73+.27*cos(phase+1.1*j))*sin(pi*f)**.45))
   v.poly([(a,b+c*.5) for a,b,c in tube]+[(a,b-c*.5)for a,b,c in tube[::-1]],col,0.,k*(.37 if j==2 else .42 if j==0 else .24),True)
  # The visible windows switch on from bow to stern. Their reflected lights have the
  # same phase but a broken, foreshortened shape.
  if dark:
   for r,n,x0,yy,zz in [(0,8,-58.5,-44.,18.),(1,4,-16.2,-66.,14.)]:
    for jj in range(n):
     g0=192.543+.061*(n-jj)-.026*r;lit=S(t,g0,g0+.139)
     if lit<=.01:continue
     sx,sy=xy(x0+jj*(15.1 if not r else 15.5),yy,zz)
     u=sf.surface(sx,t)
     for j in range(3):
      phase=.77*jj+1.69*j-6.176*(t-192.)
      m=sx+(j+.8)*z*1.848*cos(phase+.64*r)
      v0=u+.533*(u-sy)+z*(3.84*j+1.02*cos(phase))
      wavelet(v,m,v0,z*(6.74+2.11*cos(phase)),z*4.6,GILT,.84*lit*(.79+.21*cos(phase+.2*j))*(1.-.18*j))
     pool(v,sx,u+.565*(u-sy),z*13.,16.*z,P,.224*lit)

def moving(v,t):
 x,y,z,yaw,pitch,ang=sf.rock(t)
 if z<.005:return
 sf.ribbon(v,t)
 hull=Board(t,yaw,pitch)
 echo(v,t,hull,x,y,z,ang)
 for j,(dx,dy,w)in enumerate(((-48.,.1,141.),(-102.,7.,103.),(-131.,14.,72.),(-96.,20.,58.))):
  a=dx+sin(t*6.+j)*7.
  v.oval(x+a*z,sf.surface(x+a*z,t)+dy*z,(w+12.*sin(t*7.+j))*z,3.4*z,C,.94-j*.143)
 with v.at():
  pts=sf.cutline(x-161.*z,x+165.*z,lambda u:sf.surface(u,t))
  v.clipshape(polygon([(x-170.*z,y-184.*z),*pts,(x+174.*z,y-184.*z)]))
  with v.at(x,y,z,ang):
   hull.draw(v)
   u,w=hull.pt(24.,-123.,0.)
   a=S(t,192.441,192.61)
   pool(v,u,w,z*14.,z*14.,P,.65*a)
   ray(v,u,w,13.6*event(t,192.449,.353),a,-2.)
 line=sf.cutline(x-63.*z,x+59.*z,lambda w:sf.surface(w,t));v.poly(line,N,3.2*z)
 # A hand-painted bow wave and two tiny drops lift as the ferry crosses the gap.
 speed=event(t,191.37,1.735)**.54
 bow=x+z*73.*cos(radians(yaw))
 with v.at(bow,sf.surface(bow,t),z,ang):
  k=S(t,191.422,191.68)*(.41+.59*speed)
  v.curve([(-57.,1.),(-25.,2.7,-12.,1.,-2.,-3.6-5.*speed),(5.,-9.-6.*speed,11.,-6.-4.*speed,16.,-2.),(10.,-5.,5.,-1.,4.,1.),(-11.,7.,-23.,4.,-57.,1.),()],C,a=k)
  for j in range(3):
   f=(t*2.387+j*.342)%1.
   v.oval(-2.+22.*f,-4.-(12.+5.*j)*4.*f*(1.-f),3.1+1.43*j,3.4+1.11*j,C,speed*sin(f*pi)**2)
def install():
 orig.scene=portal
 sf.bow=moving
