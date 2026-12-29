"""Curved geometry for the ankle, heel, vamp, stocking and two knee planes.
The direction of each strap follows the foot instead of facing the lens.
"""
from celstage import *
def cardinal(nodes,steps=5,tension=.44):
 a=np.asarray(nodes,float)
 v=np.empty_like(a)
 v[1:-1]=tension*(a[2:]-a[:-2])
 v[0]=a[1]-a[0];v[-1]=a[-1]-a[-2]
 u=np.arange(steps)/steps
 k=u.reshape(-1,*([1]*(a.ndim-1)))
 left=a[:-1,None]
 right=a[1:,None]
 result=left+(right-left)*k*k*(3.-2.*k)+k*(1.-k)*((1.-k)*v[:-1,None]-k*v[1:,None])
 return np.concatenate([result.reshape(-1,*a.shape[1:]),a[-1:]])
def profile(rows,steps=5):return cardinal(np.array(rows),steps)
def opened(P,z):return (P[:,0,None]*X+P[:,1,None]*Y+P[:,2,None]*Z)+z
def sock(w,l,g):
 foot=l.terminal
 # A gathered ribbed sock, with the overlapping lip drawn a second time.
 k=l.s
 w.form(foot,l.B,(1,0,2),profile([
 (-80,17,17,0,-1),(-75,27,28,0,-2),(-68,29,31,0,-2),
 (-57,28,29,0,-1),(-44,25,27,0,-1),(-34,27,27,1,1),(-28,28,27.5,0,0),
 (-19,24,25,-.2,0),(-14,24.8,25.9,-.8,.2),(-8,24,25,0,0),
 (4,22,24,0,1),(19,18,20,0,3),(27,12,13,0,5)]),MILK,g,3.1)
 a=np.linspace(-1.16,1.23,33)
 for yy,rx,rz,i in [(-40,25.8,25.8,1),(-21,25.3,26.6,-1)]:
  q=np.stack((rx*np.sin(a),yy+5.9*np.cos(a*1.72+.4*k*i),rz*np.cos(a)+.83),1)
  w.line(foot+q@l.B.T,np.sin(np.linspace(.04,3.10,len(a)))*3.7,NAVY,g)
def smoothpipe(w,points,width,c,group,m=9):
 # Circular profile along a seam, stable at glancing angles.
 V=np.asarray(points)
 T=np.gradient(V,axis=0);T/=np.maximum(1.e-7,np.linalg.norm(T,axis=1)[:,None])
 b=np.cross(T,X if abs(np.mean(T[:,0]))<.53 else Z)
 b/=np.maximum(1.e-7,np.linalg.norm(b,axis=1)[:,None])
 n=np.cross(T,b)
 a=np.linspace(0,tau,m+1)[None,:,None]
 r=np.broadcast_to(width,(len(T),))[:,None,None]*.5
 q=V[:,None]+(b[:,None]*np.cos(a)+n[:,None]*np.sin(a))*r
 w.fabric(q,c,group,0.)
# Built on the same last as the front. The view from the seat is low
# enough to see the heel separate from the outsole and the arch between.
def counter(w,R,A,k,g,turning=False):
 # Rear to toe. Last width, depth of the welt below the ankle and offset.
 plan=profile([(-47.8,.05,51.,0.),(-46.,12.,51.9,0.),(-40.,21.,52.1,0.),
  (-27.,28.,52.1,0.),(-16.,30.5,52.2,0.),(2.,30.8,52.8,0.),
  (22.,29.6,55.,-1.),(46.,32.6,60.,.15),(65.,35.5,64.,1.),
  (84.,38.,66.2,.95),(99.,39.1,66.9,-.75),(116.,37.1,67.2,-1.6),
  (133.,30.6,67.1,-3.),(145.,18.4,66.5,-4.3),(149.,7.2,66.3,-5.),
  (149.8,.05,66.1,-5.)],6)
 def loop(base):
  back=base[::-1].copy()
  back[:,1]*=-1.
  return np.concatenate([base,back,base[:1]])
 def out(curve,level,scale):
  z,r,y,x=curve.T
  return np.stack((k*x+scale*r,y+level,z),axis=1)@R.T+A
 def layers(base,levels,c,pen=1.66):
  V=np.stack([out(loop(base),h,scale) for h,scale in levels])
  w.fabric(V,c,g,pen)
 def cover(base,h,scale,c):
  V=np.stack([out(base,h,r) for r in (-scale,scale)])
  w.fabric(V,c,g,1.66)
 layers(plan,[(-3.,.89),(0.,1.),(6.,1.01),(9.7,.957)],NAVY)
 cover(plan,9.7,.957,0xff101c38)
 cover(plan,-3.,.89,NAVY)
 if turning:
  # Single muted forepart and heel. The sole only shows up mid-turn.
  sole=plan[39:-1]
  e=np.linspace(0.,1.,len(sole))
  f=sole.copy()
  f[:,1]*=.752+.074*np.sin(e*pi)
  f[:,1]*=np.sqrt(1.-np.maximum(0.,1.-e*4.54)**2)
  f[:,0]=60.+(sole[:,0]-60.)*.89
  cover(f,10.7,1.,0xff1d3256)
 ring=out(loop(plan),.85,1.017)
 smoothpipe(w,ring,2.72,MILK,g,8)
 heel=plan[:31].copy()
 heel[:,0]=heel[:,0]*.965+1.15
 heel[:,1]*=.944
 heel[:,2]=60.
 layers(heel,[(-3.,.994),(14.2,.952),(16.6,.885)],0xff0f1b39)
 cover(heel,16.6,.885,0xff2b416c)
 lip=out(loop(heel),12.,.964)
 smoothpipe(w,lip,1.8,0xff566f95,g,7)
 seam=cardinal([(0,0,-34),(0,1,-38.6),(0,14,-44.8),(0,29,-46.45),(0,51.72,-47.9)],6)
 smoothpipe(w,seam@R.T+A,2.72,MILK,g,8)
def slipper(w,l,g,back=False,turning=False):
 R=l.C;A=l.terminal;k=l.s
 # Z, half width, top, sole, medial shift. A shaped aperture goes around
 # the ankle, with a very shallow cutaway at the arch.
 keys=profile([(-46,1,36,47,0),(-44,18,14,67,0),(-38,25,-2,73,0),
    (-27,29,-4,74,0),(-12,31.4,7,73,0),(6,31,9,63,-1),
    (20,31,10,64,0),(42,33,3,68,1),(61,35,4,75,1),
    (85,38,16,78,1),(106,39.8,25,78,-.5),(121,37,31,77,-1.4),
    (136,30,36,76,-3),(146,16,42,71,-4.5),(149,.1,54,58,-5)],4)
 def shoePoint(z,a,depth=0.):
  f=lambda c:np.interp(z,keys[:,0],keys[:,c])
  def exponent(x):return np.sign(x)*abs(x)**.665
  S=exponent(np.sin(a));C=exponent(np.cos(a))
  x=f(4)*k+(f(1)+depth)*S
  y=(f(2)+f(3))*.5-((f(3)-f(2))*.5+depth)*C
  return np.stack(np.broadcast_arrays(x,y,z),axis=-1)@R.T+A
 a=np.linspace(-pi,pi,53)[None,:]
 z=keys[:,0,None]
 if turning:
  # Keep the welt outside the leather, including the rounded toe cap.
  keys[:,1]*=np.interp(keys[:,0],[-46,0,65,104,134,149],[.937,.961,.967,.975,.943,.84])
 if back or turning:keys[:,3]=np.interp(keys[:,0],[-46.,-20.,-6.,16.,56.,96.,121.,140.,149.],[50.,55.,55.,58.,66.,69.,68.,68.,68.])
 grid=shoePoint(z,a)
 w.fabric(grid,NAVY,g,3.)
 # White sock in the opening. Cream surface on a three-quarter turn.
 w.form(A,R,(2,0,1),profile([(-23,4,3,0,3),(-19,19,16,0,3),
    (0,25,25,0,1),(19,23.3,21,0,4),(37,22,14,0,9),(50,11,7,0,13)]),MILK,g-1,2.8)
 if back or turning:
  counter(w,R,A,k,g,turning)
  if back:return
 # A dark shaped sole, cream welting and a slim vamp seam.
 if not turning:
  zedge=np.linspace(-43,145,51)[:,None]
  w.fabric(shoePoint(zedge,np.linspace(2.07,tau-2.07,25)[None,:],.95),SOLES,g,1.5)
  for side in (-1,1):
   q=shoePoint(np.linspace(9,144,47),2.05*side,1.16)
   smoothpipe(w,q,1.8,MILK,g,6)
 arc=cardinal([(58,-.84),(85,-.91),(112,-.9),(130,-.71),(139,-.32),
               (141.,0),(139,.32),(130,.71),(112,.9),(85,.91),(58,.84)],6)
 smoothpipe(w,shoePoint(arc[:,0],arc[:,1],1.01),2.04,MILK,g,6)
 for z0 in (52.,76.):
  a=np.linspace(-1.33,1.33,38)[None,:]
  q=shoePoint(z0+np.linspace(-7.,6.,4)[:,None]+1.4*np.cos(a),a,2.6)
  w.fabric(q,NAVY,g,2.2)
  smoothpipe(w,q[-1],1.98,MILK,g,7)
 # A small buckle. Its far side disappears as the camera goes around.
 pts=cardinal([(47,1.07),(48,1.28),(52,1.33),(60,1.29),(63,1.11),(61,.91),(52,.88),(47,1.07)],5)
 smoothpipe(w,shoePoint(pts[:,0],pts[:,1]*k,3.6),2.7,MILK,g,6)
def calf(w,l,g):
 # A single loft from hip to ankle. Around the knee rotate the section
 # gradually onto the lower leg. This keeps both profile curves continuous.
 k=l.s
 profileA=np.array([
 (0,65,69,0,0,0), (94,63,68,1.,1.,0), (207,58,60,1,0,0),
 (284,51,50,2,1,0),(316,46,46,1,2,0),
 (340,42.5,43,0,1,.14),(363,40,42.5,0,1,.47),(381,38,38,.3,2,.79),
 (406,38,38,-.4,-1,1),(448,42,48,-1.65,-8,1),(486,40,46,-1.,-8,1),
 (532,34,38,-.3,-7,1),(598,21,21,.5,-2,1),(641,16,17,.2,-1,1),(669,15,16,0,-1,1)])
 a=np.linspace(0,tau,41)
 rows=[]
 for y,rx,rz,c,d,u in profileA:
  m=(1-u)*l.A+u*l.B
  side=safeunit(m[:,0])
  forward=safeunit(np.cross(side,m[:,1]))
  p=l.joint+m[:,1]*(y-366)
  rows.append(p+(np.sin(a)*rx+k*c)[:,None]*side+(np.cos(a)*rz+d)[:,None]*forward)
 V=cardinal(rows,5)
 w.fabric(V,BONE,g,3.8)
def shoes(w):
 for i,l in enumerate(w.s.legs):
  g=2+4*i
  calf(w,l,g);sock(w,l,g+1);slipper(w,l,g+2,turning=True)
def folds(w):
 a=np.linspace(-pi,pi,13*22+1)[None,:]
 f=np.linspace(0,1,45)[:,None]
 w.fabric(w.s.cloth,NAVY,12,3.3,np.stack(np.broadcast_arrays(a*13/tau,f),-1),1)
 # The inside of the hem is the darkest of the blue planes.
 h=np.linspace(.735,1.,7)[:,None]
 V=w.s.skirt(a,h)
 V[...,[0,2]]=WA[[0,2]]+(V[...,[0,2]]-WA[[0,2]])*np.linspace(.852,.993,len(h))[:,None,None]
 V[...,1]+=4.4
 w.fabric(V,SOLES,12,2.7)
def lower(s):
 w=World(s)
 shoes(w)
 folds(w)
 return w
