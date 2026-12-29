"""Hand-drawn contact animation. Times share the cloud and cloth geometry."""
from graphics import *

def ink(v,p,fill=C,edge=N,w=7):
 path=shape(*p);v.path(path,fill);v.path(path,edge,w)
def grip_pose(u):
 import cottoncloud as sugar
 from acting_curves import Curve as K
 # 36.32 catch, 37.08 pinch, 37.41 sugar springs free.
 clock=K(-.26,-.251,.08,.096,.23,.328,.406,.534,.54,.658,.67,.686,
          .803,.713,.934,.839,1.156,1.12,1.314,1.293,1.421,1.465,1.59,1.757,2.,2.)
 t=clock(u)
 m=S(u,1.437,1.825)
 x,y,z,r=sugar.grip_pose(u-1.825)
 n=S(u,1.394,1.825)
 k=S(u,1.269,1.806)
 gaze=K(-.27,0.,.113,.72,.427,-.1,.69,-.89,.963,-.72,1.185,1.13,1.362,.0,1.527,-.72,1.825,.0)
 cx=lerp(1370+14*gaze(u),x,n)
 cy=lerp(491+7*sin(4.*u)+18.*event(u,.334,.23)-28*event(u,.526,.468)+11.*event(u,1.02,.31),y,n)-79*event(u,1.386,.424)
 scale=lerp(1.085,z,k)
 angle=lerp(3.-8*ease(u/1.825)+5.7*gaze(u),r,n)
 return t,m,cx,cy,scale,angle
def sprig(u):
 import cottoncloud as sugar
 t,m,cx,cy,k,a=grip_pose(u)
 r=sugar.rot(a-19*S(t,.73,1.27))
 x,y=(cx,cy)+(r@[-4.,18.])*k
 prev=fly(t,1.11,.31)
 p=u+35.92
 c=S(p,37.231,37.821)
 goal=sugar.screen(p,sugar.PIN)
 z=lerp(complex(x,y),goal,c)+c*(1.-c)*(142.-775.j)
 k=21*k*prev*(1.-S(c,.02,.27))
 rad=(26.+36.*S(c,.31,.975))*S(c,.012,.228)
 return z.real,z.imag,k,rad,a-19*S(t,.73,1.27)+32*t,c
def bloom(v,u):
 if u<1.056 or u>2.16:return
 x,y,k,r,a,q=sprig(u)
 v.star(x,y,k,R,1,a)
 if r<.01:return
 spin=-98+98*q
 with v.at(x,y,r/63,spin):
  v.curve([(-33,14),(-54,21,-71,8,-62,-13),
           (-55,-30,-34,-36,-16,-21),(-31,-49,-7,-69,13,-62),
           (31,-55,31,-39,20,-23),(38,-43,61,-34,63.7,-16),
           (66,2,49,13,31,10),(52,21,50,44,35,51.5),
           (18,60,1,49,-2,31),(-6,56,-27,66,-40,58),
           (-55,48,-52,28,-33,14),()],R)
  with v.at(0,0,1,-40):v.oval(0,0,29.8,24.3,C)
def catch(u):
 # Match a point on the stick to her first knuckle. The tuft can
 # change inclination without sliding up and down through the grip.
 import cottoncloud as sugar
 t,m,x,y,k,a=grip_pose(u)
 h=S(u+35.92,37.49,37.714)
 if h>0.:
  target=sugar.grip_pose(u-1.825)
  x,y,k,a=[lerp(i,j,h)for i,j in zip((x,y,k,a),target)]
  m=lerp(m,1.,h)
 j=sugar.ANGLE(u+35.92)
 c=complex(x,y)+sugar.FIBER*sugar.turn(a)*k*(1.-sugar.turn(j))
 return t,m,c.real,c.imag,k,a+j
def cotton(v,u,pin=True):
 import sugargrip as hand
 import cottoncloud as sugar
 t,m,cx,cy,scale,angle=catch(u)
 f=hand.pose(t)
 # The subject moves under the corners of the viewfinder. Let them close
 # only after the grip and release them before the ribbon of sugar opens.
 hold=S(u,-.034,.196)*(1.-S(u,.918,1.253))
 if hold>0:
  rad=418-68*S(u,.561,1.203)
  with v.at(1370.,491.,1.085,3.-8*ease(u/1.825)):
   corners(v,0,0,rad*2+61,rad*2-131,N,49,5,.63*hold)
 if u<.28:
  from weather import path
  cx,cy,scale,angle,sy=path(35.92+u)
 else:sy=scale
 with v.at(cx,cy,scale,angle,sy):
  if 1.176<u<1.666:
   # A single broken arc of sparklers opens with the sugar.
   for j in range(14):
    a=j*360/14-2.6+u*3
    q=res(u,1.176+(j%3)*.037,1.547+(j%4)*.038)
    b=sin(q*pi)
    if 190<a<342:b*=S(u,1.319,1.392)
    if b<=.0001 or 56<a<82:continue
    length=39+32*(.5+.5*sin(77*j))
    reach=214+132*out(q)
    if j%4:v.line(*pt(0,0,reach,a),*pt(0,0,reach+b*length,a),R,7.2*b)
    else:v.star(*pt(0,0,reach+9,a),18*b,C,1,j+109*q)
  with v.at(*f.origin):hand.fore(v,f)
  sugar.stick(v,t,m)
  sugar.body(v,t,m)
  with v.at(*f.origin):hand.finger(v,f)
  for j,a in enumerate((f.j,f.i)):
   h=event(u,.366+j*.021,.272)*.68+event(u,.972-j*.04,.31)
   x1,y1=a[-1]+f.origin
   if not h:continue
   for i in (-1,0,1):
    ang=180*j+24*i+8*(1-2*j)
    dist=92+13*abs(i)
    v.line(*pt(x1,y1,dist,ang),*pt(x1,y1,dist+h*(79-26*abs(i)),ang),R,8,h)
 if pin:bloom(v,u)

def surface_map(t,fold=0,boat=None):
 # Material coordinates (f,k) of every corner, embroidery and letter are fixed.
 # For the second chorus they are folded toward the mast. The flying corner
 # delays its turn, so the contact travels across the fabric instead of popping.
 phase=7-5*sat(t/1.575)
 d=radians(-phase);c=cos(d);s=sin(d)
 def coord(f,k):
  x=f*1410-705
  dx=63*sin(f*5+t*3.2)*k+68*sin(k*4+2*t)*(.28+.72*k)
  y=295*k+85*sin(6.23*f+3.1*t+.71*k)+24*cos(f*4+t*2)
  x+=dx
  X,Y=956+x*c-y*s,559+x*s+y*c
  # A puff lifts the corner over the right ear before it brushes the left.
  Y-=51*event(t,1.525,.394)*S(f,.62,.94)*S(k,-.02,.97)
  if not boat:return X,Y
  u=.5+.5*k
  w=23*sin(4*boat[4])
  # Two quadratic seams meet at the pinned tip.
  def cub(a,b,c,d,t):
   h=1-t
   return a*h**3+3*b*h*h*t+3*c*h*t*t+d*t*t*t
  xL=cub(-12,-75,-253,-401+w,u)
  yL=cub(-509,-406,-139,-87,u)
  xB=cub(-401+w,-183+w,-145,-12,f)
  yB=cub(-87,-86,-156,-90,f)
  dx=lerp(xL,-12,f)+u*u*(xB-lerp(-401+w,-12,f))
  dy=lerp(yL,lerp(-509,-90,u),f)+u*u*(yB-lerp(-87,-90,f))
  bx,by,z,rot,_=boat
  theta=radians(rot)
  destX=bx+z*(dx*cos(theta)-dy*sin(theta))
  destY=by+z*(dx*sin(theta)+dy*cos(theta))
  delay=.17*(1-f)+.063*(1-u)
  g=S(fold,delay,1)
  h=sin(pi*g)
  over=13*event(t,1.885,.194)*S(f,.71,.96)*S(k,.4,.94)
  return lerp(X,destX,g)+h*98*sin(f*5+pi*k*.46),lerp(Y,destY,g)-h*(126+70*f+45*sin(8*f+t))-over
 return coord

def embroidered(t,fold,boat,coord=None):
 # Lower corner is folded inward around the clew. Keep its flower visible
 # through the turn and continue along the seam to the mast.
 if coord is None:coord=surface_map(t,fold,boat)
 x,y=coord(.93,.67)
 if not boat:return x,y,33,77*t
 bx,by,z,rot,u=boat
 ang=radians(rot)
 X=bx+z*(-104*cos(ang)+196*sin(ang))
 Y=by+z*(-104*sin(ang)-196*cos(ang))
 tuck=S(fold,.29,1.)
 # Five identical petals. A multiple of 72 degrees keeps spin continuous.
 curl=event(fold,.204,.796)**.94
 return (lerp(x,X,tuck)-15*curl,lerp(y,Y,tuck)-96*curl,lerp(33,43*z,tuck)*(1-.142*curl),
         lerp(77*t,144+14*u+rot,tuck))
def wavecloth(v,t,fold=0,boat=None,letters=False):
 coord=surface_map(t,fold,boat)
 xs=[i/56 for i in range(57)]
 ys=[i/16 for i in range(-16,17)]
 poly=[coord(f,-1) for f in xs]+[coord(1,k) for k in ys]+[coord(f,1) for f in xs[::-1]]+[coord(0,k) for k in ys[::-1]]
 v.poly(poly,C)
 # The three seams are stitched into the fabric, including at the turning edge.
 v.push()
 v.clipshape(polygon(poly))
 v.poly([coord(f,.86) for f in xs],L,7,1-fold)
 v.poly([coord(f,-.86) for f in xs],L,7,1-fold)
 if fold:
  v.poly([coord(.49+.46*cos(k*1.25),k) for k in ys],L,4,sin(fold*pi))
 if letters or fold<.35:
  for i in range(4):
   j=i*.224+.164
   x,y=coord(j,0)
   a,b=coord(j-.04,0);h,g=coord(j+.04,0)
   start=1.439+.061*i
   leave=S(t,start,start+.161)
   if leave>.999:continue
   with v.at(x,y,1-.16*leave,degrees(atan2(g-b,h-a)),1-.82*leave):
    v.sing('dsheet',0,0,198,N if i<2 else R,'m900',1,i,i+1,how='flip',lead=.237,a=1-leave)
 if boat and fold>.72:
  with v.at(*boat[:4]):
   v.curve([(-43,-370),(-72,-291,-134,-177,-218,-123)],L,6,S(fold,.72,1))
 x,y,rad,spin=embroidered(t,fold,boat,coord)
 v.flower(x,y,rad,R,C,spin)
 v.flower(*coord(.065,-.69),31*(1-S(fold,.09,.617)),R,C,-32*t)
 v.end()
