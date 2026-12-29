"""Two lightly cupped hands. Measure in each wrist's own frame."""
from graphics import *
from acting_curves import Curve
from math import radians

def vec(x,y,z):return np.array([x,y,z],float)
def norm(a):return a/(1e-12+np.linalg.norm(a))
def project(p):
 a=np.array((424.,268.))
 return (p[...,:2]-a)/(1.-p[...,2:]/3559.)+a
def sine(a):return sin(radians(a))
def cosine(a):return cos(radians(a))
def basis(tilt,yaw,bank):
 # Locally +x is the cat. The lens is on our +z axis.
 u=vec(sine(tilt),-cosine(tilt),0.)
 x=vec(cosine(tilt),sine(tilt),0.)
 z=vec(0.,0.,1.)
 v=cosine(bank)*u+sine(bank)*z
 w=-sine(yaw)*x+cosine(yaw)*(cosine(bank)*z-sine(bank)*u)
 n=cosine(yaw)*x+sine(yaw)*(cosine(bank)*z-sine(bank)*u)
 return v,w,n
def hand(tilt=3.,yaw=-24.,bank=12.,grasp=.0,left=True,offset=.0,tilts=(0.,0.,0.,0.),thumbadd=.0):
 v,w,n=basis(tilt,yaw,bank)
 o=vec(181. if left else 233.,498. if left else 503.,0.)
 if not left:o[0]-=6.
 o[0]+=offset
 fingers=[]
 def finger(i,l,h,x,r,yaw,ang):
  base=o+v*h+w*x+n*r
  ph=cosine(yaw)*v+sine(yaw)*w
  directions=np.array([cosine(a)*ph+sine(a)*n for a in ang])
  return np.vstack((base,base+np.cumsum(np.array(l)[:,None]*directions,0)))
 p=((67.,41.,34.),(71.,47.,37.),(68.,45.,36.),(51.,32.,29.))
 for j,(h,x,r,fan,angles,grip) in enumerate(((156.,-53.,5.,-5.5,(25.,46.,62.),(6.,14.,11.)),
                      (165.,-16.,-4.,-1.,(35.,62.,75.),(11.,15.,14.)),
                      (154.,20.,-2.,2.,(39.,63.,77.),(13.,17.,11.)),
                      (138.,52.,4.,6.,(34.,56.,67.),(10.,18.,16.)))):
  k=np.array(angles)+np.array(grip)*(grasp+tilts[j])
  fingers.append(finger(j,p[j],h,x,r,fan,k))
 thumb=o+v*16.-w*39.+n*(4. if left else -4.)
 base=thumb+norm(n*53.-w*34.+v*29.)*63.
 inner=base+norm(v*39.+n*19.+w*11.)*47.
 tip=inner+norm(v*(21.-thumbadd)+n*21.+w*15.)*37.
 T=np.stack((thumb,base,inner,tip))
 return o,v,w,n,np.array(fingers),T

SKIN=0xfffdf3e4
INK=0xff152646
def vec2(a,b):return np.array([a,b],float)
def perp(a):return np.array([a[1],-a[0]])
def cubic(a,b,c):return (*a,*b,*c)
def inkfinger(p,i):
 # Taper on the hard side, softer pad on the return side.
 A,B,C0,D0=p
 dx,dy,dz=np.diff(p,axis=0)
 x,y,z=map(norm,(dx,dy,dz))
 u,w,j=map(perp,(x,y,z))
 if i==-1:b,h,t,r=27.,22.,18.,14.4
 else:
  q=[1.,1.,.94,.874][i]
  b,h,t,r=(19.1*q,15.67*q,13.15*q,10.43*q)
 L=norm(u+w);M=norm(w+j)
 a=A+u*b
 d=B+h*L*(1+.126*(1-x@y))
 e=C0+t*M*(1+.101*(1-y@z))
 k=D0+j*.82*r+z*.44*r
 l=D0-.80*j*r+.32*z*r
 c=C0-t*M*.96
 f=B-h*L*.88
 b=A-b*u
 top=[tuple(a),
      cubic(a+.46*dx-u*4.,d-.47*dx,d-.231*dx),
      cubic(d-.07*dx,d+.106*dy,d+.296*dy),
      cubic(d+.412*dy-w*1.25,e-.424*dy,e-.25*dy),
      cubic(e-.086*dy,e+.098*dz,e+.31*dz),
      cubic(e+.51*dz+j*.95,k-.17*dz+j*r*.23,k)]
 bottom=[tuple(k),cubic(k+1.12*r*z-.37*j*r,l+1.03*r*z+.42*j*r,l),
      cubic(l-.22*dz-j*.22*r,c+.47*dz-j*.83,c+.24*dz),
      cubic(c+.075*dz,c-.046*dy,c-.27*dy),
      cubic(c-.54*dy-w*1.94,f+.55*dy-w*1.53,f+.23*dy),
      cubic(f+.065*dy,f-.077*dx,f-.236*dx),
      cubic(f-.49*dx-u*2.71,b+.41*dx,b)]
 return top,bottom
def palm(m,left):
 O,v,w,n,F,T=m
 p=project(F)
 t=project(T)
 a,b=inkfinger(p[0],0)
 g,h=inkfinger(t,-1)
 A=p[0,0]
 B=p[3,0]
 root=vec2(135.99,496.) if left else vec2(186.93,505.)
 wrist=vec2(233.57,496.) if left else vec2(279.23,505.)
 start=root+(-6 if left else -.4,14.)
 end=wrist+(-7.5 if left else -2.,14.)
 joint=np.array(a[1][-2:])
 # Follow the arched knuckle line, then turn inward gently onto the index.
 heel=A+(-32.,10.)
 palm=np.array((heel[0]-3.,heel[1]+15.))
 curve=norm(joint-heel)
 anchor=heel+curve*13.
 limit=norm(p[0,1]-p[0,0])
 body=[tuple(start),tuple(root),cubic(root+((10.,-32.) if left else (-.5,-30.)),
        palm+(0.,51.),palm),cubic(palm+(0.,-13.),heel+5*curve,anchor),
       cubic(anchor+curve*12,joint-21*limit,joint)]
 # Anchor the web directly between the nearest finger and the far thumb.
 bot=np.array(inkfinger(p[3],3)[1][-2][-2:])
 br=np.array(g[3][-2:])
 iside=norm(t[2]-t[1])
 direction=norm(p[3,0]-p[3,1])
 join=bot+direction*12.
 web=vec2(join[0]-5.,br[1]+16.)
 edge=np.array(h[3][-2:]);s=norm(t[1]-t[2])
 side=(15.5,-31.) if left else (5.,-40.)
 return shape(*(body+a[2:]+b[1:]+[tuple(B+(14.,-39.)),tuple(bot),
     cubic(bot+direction*13.,web+(-11.,-21.),web),
     cubic(web+(4.,4.),br-10*iside,br)]+g[4:]+h[1:4]+[
     cubic(edge+24*s,wrist+side,wrist),tuple(end),()]))
def joint(v,ops,i):
 # The interior creases grow out of the knuckles. Let the far end taper.
 x=np.array(ops[0])
 y=np.array(ops[1][-2:])
 w=perp(norm(y-x))
 t=lerp(x,y,(.21,.12,-.033)[i-1])
 m=lerp(x,y,.03+.14*i)
 stem=lerp(x,y,.85)
 v.curve([tuple(t),cubic(lerp(t,y,.43)+w*1.1,stem+w*2.17,y+w*2.16),
        tuple(y-w*2.16),cubic(stem-w*2.16,m-w*2.75,t),()],INK)
 v.curve([tuple(y)]+ops[2:],INK,4.27)
def outline(path):
 # The five fingers are cupped in the same direction. Only the outline
 # connected to the wrist gets a contour. Ink the separations by hand so a
 # pinhole between two foreshortened bones never swells into a black bead.
 for verb,pts in path:
  if verb==sk.Path.kMove_Verb:
   result=sk.Path()
   result.moveTo(pts[0])
  elif verb==sk.Path.kLine_Verb:result.lineTo(pts[-1])
  elif verb==sk.Path.kQuad_Verb:result.quadTo(*pts[1:])
  elif verb==sk.Path.kCubic_Verb:result.cubicTo(*pts[1:])
  elif verb==sk.Path.kClose_Verb:
   result.close()
   if result.getBounds().bottom()>=509.:return result
 raise ValueError("Wrist is detached")
def tracery(v,m,left,debug=False):
 p=project(m[-2]);t=project(m[-1])
 hand=palm(m,left)
 curves=[]
 for i,q in enumerate(p):
  a,b=inkfinger(q,i)
  curves.append((a,b))
  if not i:continue
  # The two side surfaces disappear into the back of the hand.
  x=q[0]
  d=np.array(a[1][-2:])
  vec=d-x
  drift=13 if i==3 else 7
  aa=lerp(x,d,.07)+perp(norm(vec))*drift
  a[0]=tuple(aa)
  a[1]=cubic(aa+norm(vec)*20.,d-norm(q[1]-q[0])*16.,d)
  bot=np.array(b[-2][-2:])
  e=norm(q[0]-q[1])
  b[-1]=cubic(bot+e*9.,q[0]+vec2(5,4),q[0]+vec2(-4,4.))
  c=shape(*(a+b[1:]+[()]))
  hand=sk.Op(hand,c,sk.PathOp.kUnion_PathOp)
 hand=outline(hand)
 v.path(hand,SKIN)
 for i,(l,r) in enumerate(curves):
  if i>0:v.curve(l+r[1:]+[()],SKIN)
  if i>=1:
   joint(v,l,i)
  if i<3:v.curve(r[:-3],INK,4.21)
  if i==3:
   v.curve(r[:-1],INK,4.22)
   x,y=r[-2][-2:]
   v.curve([(x+1.65,y-1),(x-14.,y+12.,x-18.,y+18.,x-32.,y+24.),
            (x-17.,y+12.,x-10.,y+4.,x-1.,y-2.),()],INK)
 a=np.array(curves[3][1][-2][-2:])+(-14.,23.)
 v.curve([tuple(a),cubic(a+(-4.,24.),a+(5.,71.),a+(-15.,106.)),
        cubic(a+(-2.,66.),a+(-9.,31.),a)],INK)
 v.path(hand,INK,5.40)
 if debug:
  for q in p:v.poly(q,R,1.8)
 return hand

def remove(c):
 p=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear)
 # The blue and scarlet streamers are on the fixed cel and do not
 # belong to this travelling holdout.
 for f in [[(90,496),(89,153),(294,156),(336,262),(333,275),(319,294),
           (313,306),(314,329),(301,362),(292,391),(266,436),
           (253,458),(251,496)],
           [(78,505),(73,150),(332,193),(332,295),(316,322),(313,357),
           (312,383),(306,402),(293,415),(285,439),(282,451),
           (290,472),(291,505)]]:
  if f[0][0]==78:f=[(1254-x,y) for x,y in f]
  c.drawPath(shape(*f,()),p)

# She nearly cups him on the second laugh. Her little fingers close a
# little later. He settles into her hair and both hands float away.
approach=Curve(98.16,.02,98.483,.51,98.738,.44,98.9,.57,99.141,.98,
               99.329,.91,99.617,.48,99.89,.57,100.04,.86,
               100.34,.66,100.76,.18,101.114,.38,101.619,.04)
cup=Curve(98.15,-.05,98.605,.155,98.896,.01,99.24,.294,99.568,.059,
          99.784,.137,100.088,.37,100.481,.235,100.93,.0,101.22,.167,101.63,.066)
def pose(t,left):
 u=t-(0.058 if not left else 0)
 m=approach(u)
 g=cup(u)
 tilt=(-3.65+5.88*m) if left else (-13.4+5.56*m)
 bank=(18.5-4.11*m) if left else (11.4+5.4*m)
 yaw=-14.95+2.9*m if left else -7.2-6.6*m
 ctrl=[cup(u-.049*i)-g+k for i,k in enumerate((-.12,.062,.009,-.027))]
 return hand(tilt,yaw,bank,g,left,0.,ctrl,-2*m)
def pair(v):
 for left in [True,False]:
  with v.at(0. if left else 1254.,0.,1. if left else -1.,0.,1.):
   v.clip(0,115,416,384 if left else 393)
   tracery(v,pose(v.t,left),left)
