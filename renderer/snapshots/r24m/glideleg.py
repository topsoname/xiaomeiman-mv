"""A weightless kick for the girl in the night sky.
Everything is projected into the native coordinates of the drawing. The hip
keeps its depth. The two pleats hide the upper thighs during the downbeat.
"""
from paper import *
import handstar as hs
from footwork import World,studio,vec,Rxyz,NAVY,MILK,BONE,profile,cardinal,calf
from types import SimpleNamespace as Pose
from acting_curves import Curve as K
WINDOW=(607.,399.,1114.,866.)
BASIS=np.eye(3)[:,[2,0,1]]
CAM=(767.,532.,4730.)
def proj(xyz,cam=CAM):
 x,y,f=cam
 return (xyz[...,:2]-(x,y))/(1-xyz[...,2:]/f)+(x,y)

# Real music time. A strong beat during the approach, another through
# the fingers and a little drifting rebound into the next camera.
HIP=K(145.12,36.4,145.55,40.2,146.05,36.1,146.49,41.8,
      146.831,38.2,147.225,36.3,147.622,42.2,148.127,37.,148.416,38.)
STROKE=K(145.16,.76,145.532,-.42,145.832,.79,146.241,-.83,146.63,.67,
         147.047,-.63,147.438,1.,147.742,-.91,148.172,.5,148.36,.37)
def posture(t):
 a=HIP(t)
 late=.5+sin((t-145.32)*3.6)*.5
 # Far thigh tracks behind the near knee. Its calf bends early and
 # the opposite ankle points through at the end of the kick.
 float_out=2.23*max(0.,STROKE(t-.142))**2
 upper=-28.9+6.6*STROKE(t-.092)+1.03*(a-38.)-float_out
 lower=11.5-8.3*STROKE(t-.16)+.52*(a-38.)+float_out
 return (779.,632.,1.,1.,80.,353.,307.7,.961,4.5+3.*late,
         a+.31,upper-a-.31,-21.-4.43*STROKE(t-.193),6.8+5.*late,3.3,
         a,lower-a,-43.+5.5*STROKE(t-.273),7.4-1.2*late,-3.3)
def legs(t):
 X=posture(t)
 x,y,dx,dy,dz,a,b,size,turn=X[:9]
 result=[]
 for i,s in enumerate((-1,1)):
  incline,fold,point,tilt,spread=X[9+5*i:14+5*i]
  org=vec(x+s*dx,y+s*dy,s*dz)
  U=BASIS@Rxyz(incline,0.,spread)
  A=U@Rxyz(0.,turn,0.)
  knee=org+U@vec(0,a)
  B=A@Rxyz(fold,0.,0.)
  tip=knee+B@vec(0,b)
  C=B@Rxyz(point,tilt,-3.*s)
  result.append(Pose(A=A*a/366.,B=B*b/305.,C=C*size,root=org,joint=knee,terminal=tip,s=s))
 return result
# A rounded toe and a short heel with the welt painted on the
# visible side of the last. Only the lateral view is used here.
LAST=np.array([
 (-48,.7,37.,43.),(-46,12.,21.,53.),(-41,22.,7.,61.),
 (-36,26.,4.,63.),(-28,30.,9.,64.),(-17,32.,13.,64.),
 (0,31.,17.,64.),(18,31.,21.,64.5),(31,32.,23.,67.),
 (41,33.5,25.,71.),(48,34.4,24.,74.),(51,34.8,13.,75.),
 (61,35.8,7.,78.),(73,37.,9.,80.),(91,39.,16.,82.),
 (107,39.,22.,82.),(124,37.,28.,80.),(138,31.,32.,75.),
 (147,23.,35.,69.),(153,15.,39.,64.),(156.,6.,44.,58.),(157.,1.,49.,54.)])
def points(l,z,y,x):
 return np.stack(np.broadcast_arrays(x,y,z),axis=-1)@l.C.T+l.terminal

def skin(rows,A,axis,ex,turn=45):
 def flat(q):return np.sign(q)*np.abs(q)**ex
 z,r,a,b=profile(rows,5).T
 a,b,r,z=(k[:,None] for k in (a,b,r,z))
 t=np.linspace(-pi,pi,turn+1)[None,:]
 return np.stack(np.broadcast_arrays(r*flat(np.sin(t)),(a+b)*.5-(b-a)*.5*flat(np.cos(t)),z),-1)@axis.T+A
def boot(w,l,g):
 A=l.terminal;B=l.B;C=l.C
 # cuff
 w.form(A,B,(1,0,2),profile([(-76,17,18,0,0),(-73,26,26.4,0,-1),
          (-69,28.5,28.2,0,-1),(-63,28,27.8,0,-.1),(-55,26.,26.,0,-.8),
          (-41,25.,26.,0,-.6),(-35,28.,27.1,0,-.4),(-30,27.,25.8,0,-.1),
          (-24,25.,25.6,0,0),(-18,27.6,28.,0,0),(-12,24.,26.,0,-.4),
          (5,23.,24.7,0,-1.2),(11,22.,23.,0,-1.2),(22.,14.8,14.,0,-1.)]),BONE,g+1,3.1)
 socktop=[(-39.,3.,9.,18.),(-36.,12.,4.,32.),(-28.,18.,-9.,40.),
       (-17.,21.,-14.,44.),(-5.,24.,-16.,46.),(8.,24.5,-20.,45.),
       (21.,26.,-15.,47.),(35.,26.,-7.,48.),(53.,27.,4.,54.),
       (70.,27.,9.,54.),(83.,18.,20.,44.),(103.,9.,32.,44.)]
 w.fabric(skin(socktop,A,C,.89),BONE,g+1,3.)
 # Dark sole and upper with integrated heel.
 w.fabric(skin(LAST,A,C,.7),NAVY,g+2,2.8)
 w.fabric(skin([(-46,15.,41.,52.),(-43,22.,41.,63.),(-37,26.,44.,71.),
     (-26,29.,46.,75.),(-2.,30.,51.,76.),(6.,29.7,51.,75.6),
     (9.,29.,52.,74.),(11.,28.,54.,65.)],A,C,.44),NAVY,g+2,2.7)
def seam(l,v,row,wd,col):
 q=cardinal(np.array(row),5)
 if q.shape[1]==3: z,y,x=q.T
 else:z,y=q.T;x=np.interp(z,LAST[:,0],LAST[:,1])+.7
 tip=proj(points(l,z,y,x))
 t=np.gradient(tip,axis=0)
 h=np.linspace(.0,1.,len(tip))
 size=wd*np.sin(h*pi)**.55*.5
 twist=np.stack((-t[:,1],t[:,0]),1)*(size/np.linalg.norm(t,axis=1))[:,None]
 v.poly([tuple(t) for t in np.vstack((tip+twist,(tip-twist)[::-1]))],col,0,1.,True)
def garnish(l,v):
 seam(l,v,[(-46,20.,17.),(-41.,44.,22.),(-32.,56.,23.),(-4.,60.,24.),
           (25.,61.,26.),(54.,68.,28.),(96.,75.,30.),(129.,70.,29.),
           (144.,66.,20.),(155.,53.,7.)],2.28,MILK)
 seam(l,v,[(-41.,20.,20.),(-36.,37.,22.),(-33.,46.,23.),(-19.,54.,26.)],1.66,MILK)
 seam(l,v,[(55.,14.,29.),(55.,23.,34.),(58.,29.,36.),(63.,32.,37.)],1.65,MILK)
 seam(l,v,[(61.,33.),(65.,29.),(68.,21.),(74.,12.)],2.11,MILK)
 seam(l,v,[(82.,37.),(86.,34.),(89.,27.),(94.,20.)],2.21,MILK)
 seam(l,v,[(95.,41.),(103.,42.),(119.,41.),(137.,37.)],1.8,MILK)
 def bent(a,b):
  return proj(points(l,a,b,37.+.056*(a-60.)))
 def box(x0,y0,width,depth,rad):
  a=np.zeros((28,2))
  for j,(i,k) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
   t=np.linspace(j*pi/2.,(j+1)*pi/2.,7)
   a[j*7:j*7+7]=(i*(width*.5-rad),k*(depth*.5-rad))+rad*np.stack([np.cos(t),np.sin(t)],axis=1)
  a+=np.array([x0,y0])
  d=bent(a[:,0],a[:,1]+.221*(a[:,0]-70.))
  v.poly(list(map(tuple,d)),MILK,0,1.,True)
  b=a.mean(axis=0)+(a-a.mean(axis=0))*[.84,.48]
  dd=bent(b[:,0],b[:,1]+.221*(b[:,0]-70.))
  v.poly(list(map(tuple,dd)),NAVY,0,1.,True)
 box(70.8,38.,23.8,7.1,2.94)
 for j in range(2):
  a=np.linspace(-.88 if j==0 else -.4,1.66,29)
  x=np.stack((27.*np.cos(a),(-33.+16.*j)+5*np.cos(a*2.+j),27.*np.sin(a)),1)
  t=proj(x@l.B.T+l.terminal)
  q=np.stack((np.zeros_like(a),-3.6*np.sin(np.linspace(0,pi,29)),np.zeros_like(a)),1)
  R=proj((x+q)@l.B.T+l.terminal)
  v.poly([tuple(x) for x in np.vstack((t,R[::-1]))],NAVY,0,1.,True)
def lower(v):
 v.curve([(837.,890.),(847.,898.,890.,901.,910.,886.),
          (932.,876.,946.,849.,968.,821.),
          (996.,782.,1010.,776.,1025.,758.),
          (1036.,745.,1038.,737.,1058.,732.),
          (1071.,727.,1072.,713.,1075.,693.),
          (1059.,649.,999.,703.,980.,732.),
          (937.,804.,848.,855.,837.,890.),()],NAVY)
@lru_cache(None)
def cutoff():
 return shape((884.,865.),(906.,819.,944.,823.,955.,791.),
  (974.,738.,986.,723.,1010.,713.),(1048.,704.,1033.,744.,1057.,756.),
  (1086.,746.,1170.,657.,1190.,620.),(1218.,417.),
  (1678.,420.),(1700.,1299.),(913.,1218.),())
# A clean navy edge. Split the thickness on the silhouette of a free
# limb and lay it on the nearest side at internal occlusion boundaries.
INK=r"""#version 330
out vec4 ink;
uniform sampler2D colorTex;
uniform sampler2D formTex;
uniform float density;
uniform float border;
const vec4 indigo=vec4(21.,37.,69.,255.)/255.;
const vec2 u[12]=vec2[](
 vec2(1.,0.),vec2(.8660254,.5),vec2(.5,.8660254),
 vec2(0.,1.),vec2(-.5,.8660254),vec2(-.8660254,.5),
 vec2(-1.,0.),vec2(-.8660254,-.5),vec2(-.5,-.8660254),
 vec2(0.,-1.),vec2(.5,-.8660254),vec2(.8660254,-.5));
void main(){
 ivec2 p=ivec2(gl_FragCoord.xy);
 vec4 a=texelFetch(formTex,p,0);
 vec4 c=texelFetch(colorTex,p,0);
 float r=border*density;
 float m=0.;
 if(a.w<.5){
  for(int i=0;i<12;i++) {
   vec4 b=texelFetch(formTex,p+ivec2(round(r*u[i])),0);
   m+=b.w;
  }
  ink=indigo*smoothstep(.0,3.1,m);
  return;
 }
 float h=0.;
 float inner=0.;
 for(int i=0;i<12;i++) {
  vec4 b=texelFetch(formTex,p+ivec2(round(r*u[i])),0);
  m+=1.-b.w;
  vec4 d=texelFetch(formTex,p+ivec2(round(density*a.z*u[i])),0);
  if(d.w>.5 && abs(a.y-d.y)>1.5 && a.x>=d.x-42.) h+=1.;
  if(b.w>.5 && abs(a.y-b.y)>.5 && abs(a.y-b.y)<1.5) h+=1.;
  if(b.w>.5 && a.x-b.x>68.) inner+=1.;
 }
 float opacity=max(max(smoothstep(0.,3.2,m),smoothstep(0.,2.7,h)),smoothstep(.0,2.1,inner));
 ink=mix(c,indigo,opacity);
}"""
def paint(v,pose):
 w=World(None)
 for i,l in enumerate(pose):calf(w,l,i*4+2);boot(w,l,i*4+2)
 img=studio().image(w,1.91,WINDOW,CAM,INK)
 v.c.drawImageRect(img,rect4(*WINDOW),sampler('best'))
 for l in pose:garnish(l,v)
def drape(v):
 with v.at():
  v.clipshape(cutoff(),True)
  v.clipshape(hs.armhole(v.t),True)
  v.art('swim',0,0,1024.,0,0,quality='best')
 hs.trace(v,hs.Stroke(v.t))
def figure(v):
 lower(v)
 paint(v,legs(v.t))
 drape(v)
