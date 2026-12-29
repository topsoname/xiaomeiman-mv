"""The sailor collar has two distinct surfaces. The V and the red silk
belong to the front. The square flap is only visible on a three-quarter
or full rear view. Both pivot with the shoulders.
"""
from gesture3d import *
from knotwork import scarf as neckerchief
from functools import lru_cache
@lru_cache(None)
def bodice():
 return profile([(-310,46,45,0,-1),(-300,75,55,0,-1),(-278,124,70,0,-6),
  (-257,146,75,0,-4),(-232,145,85,0,3),(-198,133,99,0,9),(-176,126,103,0,14),
  (-143,119,99,0,12),(-113,110,94,0,9),(-92,105,86,0,8),
  (-76,102,89,0,6),(-54,111,90,0,5),(-43,112,88,0,4),(-28,100,81,0,3),(-17,86,71,0,2)],4)
def bodypoint(s,a,y,amount=0.):
 b=bodice()
 get=lambda j:np.interp(y,b[:,0],b[:,j])
 k=smooth(y,-220,-25)
 ripple=k*(2.8*np.sin(a*8.+.02*y+s.t*4)+1.7*np.sin(a*13-.009*y))+amount
 X0=(get(1)+ripple)*np.sin(a)
 Z0=(get(2)+ripple)*np.cos(a)+get(4)
 V=np.stack(np.broadcast_arrays(X0,y,Z0),axis=-1)
 return WA+lerp3(V@s.chest.T,V@s.hip.T,.88*k)
def pleats(w):
 s=w.s
 p=bodice()
 a=np.linspace(-pi,pi,83)[None,:]
 y=p[:,0,None]
 w.fabric(bodypoint(s,a,y),BONE,40,3.9)
 # Short tapered graphic creases, not a field of light gradients.
 for a,b,ya,yb,width,curve in [
  (-1.37,-.86,-165,-64,.047,.05),(-1.2,-.78,-41,-87,.071,.07),
  (-.53,-.04,-53,-151,.035,-.10),(-1.1,-.98,-44,-113,.066,-.1),
  (-.45,-.87,-29,-62,.048,-.02),(.39,.88,-28,-98,.053,.06),
  (.81,.97,-56,-118,.044,.043),(.94,1.27,-39,-97,.061,-.08),
  (1.24,1.82,-184,-140,.041,.05),(2.5,2.08,-29,-110,.038,.05),
  (3.14,2.74,-30,-83,.062,-.016),(-2.53,-2.14,-42,-123,.044,.032),(-1.97,-2.27,-53,-84,.054,.07)]:
  u=np.linspace(0,1,27)[:,None]
  pos=a+(b-a)*u+(curve+.012*sin(s.t*5+a))*np.sin(pi*u)
  span=width*(1.-u)*(.48+np.sin(u*pi))
  ang=pos+span*np.array([-1,1])
  w.fabric(bodypoint(s,ang,lerp(ya,yb,u),.85),NAVY,40,0.)
 # Ribbed waistband. Match the point where the pleats begin.
 y=np.linspace(-33,15,10)[:,None]
 a=np.linspace(-pi,pi,81)[None,:]
 V=np.stack(np.broadcast_arrays((101.+.003*(y+36)**2)*np.sin(a),y-2+4*np.cos(a),(87.+.061*y)*np.cos(a)),-1)
 V+=WA
 w.fabric(V,NAVY,41,2.6)
 a=np.linspace(-1.55,.93,41)
 w.line(np.stack((102*np.sin(a),-22+3*np.sin(a+.24),87*np.cos(a)),axis=-1)+WA,
        1.67*np.sin(np.linspace(0,pi,len(a))),MILK,41)
 # Bare throat and neck opening.
 neckline(w)
 # A low curved white inset. The throat flows into the open collar.
 f=np.linspace(-1,1,41)[:,None]
 b=np.linspace(0,1,14)[None,:]
 y=-249+8*f+10*f*f+b*46
 gate=.53*f*(1.-.48*b)
 panel=bodypoint(s,gate,y,3.6)
 w.fabric(panel,MILK,44,2.65)
 for i in (-1,1):
  u=np.linspace(.01,1,16)
  cut=bodypoint(s,i*(.175+u*.49),-262+6*np.sin(3.8*u)-16*u,1.41)
  w.line(cut,1.9*np.sin(u*pi),NAVY,40)
def neckline(w):
 s=w.s
 b=profile([(-102,33,39),(-67,37,44),(-42,35,43),(-22,34.3,42),
   (-3,37.1,43),(11,44,48),(27,57,54),(57,51,46)],7)
 u=np.linspace(-pi,pi,73)[None,:]
 y=b[:,0,None]
 d=np.sin(u)
 front=np.cos(u)
 q=smooth(y,16,-69)
 root=(s.skull+s.face@vec(0,83,1)-s.throat)@s.chest
 bend=(root-vec(0,-74,-2))*.45+vec(0,0,15)
 hi=.72
 v=np.stack(np.broadcast_arrays(b[:,1,None]*d,y,b[:,2,None]*front),-1)+hi*q[...,None]*bend
 phi=delta(s.head-s.torso)
 h=np.deg2rad(q*.51*phi)
 co=np.cos(h);sn=np.sin(h)
 x,dep=v[...,0].copy(),v[...,2].copy()
 v[...,0]=co*x+sn*dep
 v[...,2]=-sn*x+co*dep
 p=s.throat+v@s.chest.T
 # A small cast shadow hugs the jaw and the lower edge of the bob.
 stroke=p-s.skull
 fall=1.-S(abs(delta(s.head)),25,95)
 a=stroke[...,0]
 lit=stroke[...,1]-(127.+19.*fall)+.22*abs(a+4.)+.03*stroke[...,2]
 tint=(1.-smooth(lit,-1.8,2.6))*.78
 shade=lerp3(rgb(BONE),rgb(0xfff6d4bc),tint)
 w.fabric(p,shade,40,3.06)
def sleeves(w):
 s=w.s
 for i,l in enumerate(s.arms):
  k=l.s
  origin=l.root
  g=45+i
  # The cap leans toward the neck. The cuff has a real hollow underside.
  keys=profile([(-62,0,0,k*13,-3),(-59,30,27,k*12,0),(-45,51,51,k*7,0),
        (-25,59,59,k*6,0),(0,64,66,k*5,0),(37,61,64,k*3,0),
        (79,61,61,k*2,0),(103,62,61,k*1,0),(118,63,61,k*1,0),
        (126,63,61,k,0),(128,62.5,60,k,0)],5)
  a=np.linspace(0,tau,49)[None,:]
  v=keys[:,0,None]
  t=v/128.
  wave=t**3*(2.5*np.cos(a*4+5*s.t)+3.8*np.sin(a*2+3.7*s.t))
  V=np.stack(np.broadcast_arrays((keys[:,1,None]+wave)*np.sin(a)+keys[:,3,None],v+4.2*t*np.sin(a+.6),keys[:,2,None]*np.cos(a)+keys[:,4,None]),-1)
  # The sleeve hangs away from the arm under its own weight.
  slack=vec(-6.5*k,0.,-4.93)
  V+=t[...,None]**2*slack
  world=V@l.A.T+origin
  w.fabric(world,BONE,g,3.4)
  # Slightly shadowed interior and piping just before the seam.
  last=V[-1:]
  def ring(r,h):
   return last*vec(r,1.,r)+vec(0.,h,0.)
  def ply(p,q,col):w.fabric(np.concatenate([p,q])@l.A.T+origin,col,g,2.35)
  inner=ring(.933,.16)
  ply(last,inner,MILK)
  ply(inner,ring(.889,-2.),NAVY)
  ply(ring(.889,-2.),ring(.45,-24.),0xff99afcf)
  q=V[33]*vec(1.014,1.,1.014)
  smoothpipe(w,q@l.A.T+origin,2.79,NAVY,g)
  # A triangular tuck sits above the trim.
  for turn,fold in [(-k*.69,.19*k),(-k*1.23,-.28*k),(k*2.79,k*.53)]:
   d=np.linspace(0,1,24)[:,None]
   f=turn+fold*d+.067*np.sin(d*2.93)+.071*(1-d)*np.array([-1.,1.])
   y=86-61*d
   R1=np.interp(y,keys[:,0],keys[:,1])
   R2=np.interp(y,keys[:,0],keys[:,2])
   X0=(R1+1.75)*np.sin(f)+np.interp(y,keys[:,0],keys[:,3])
   Z0=(R2+1.33)*np.cos(f)
   tuck=np.stack(np.broadcast_arrays(X0,y,Z0),-1)+(y[...,None]/128.)**2*slack
   w.fabric(tuck@l.A.T+origin,NAVY,g,0.)
def collar(w):
 s=w.s
 R=s.chest
 wind=7+6.1*sin(3.6*s.t-.23)+s.fling*37
 # The navy square, in back.
 # The same notches on both patterns, including each side of the braid.
 hem=np.unique(np.r_[np.linspace(0.,1.,31),.702,.750,.814,.871])
 u=np.r_[-hem[:0:-1],hem][None,:]
 m=np.linspace(0,1,48)[:,None]
 X0=129*u+m*(8*u-12*s.fling)
 Y0=-283+168*m+3.*np.cos(pi*u)*m+6*u*u
 Z0=-89.-18*np.sin(m*pi)-m**2*wind+6*u*u+6.*np.sin(4*u+.5)*m
 flap=np.stack(np.broadcast_arrays(X0,Y0,Z0),-1)@R.T+WA
 lab=np.maximum(abs(u),m)
 w.fabric(flap,NAVY,47,3.1,np.stack(np.broadcast_arrays(u,lab),-1),5)
 for k in (-1,1):
  # Each half circles the neck and descends from the same shoulder seam
  # into the knot. Shape the two hems independently in three dimensions.
  inner=cardinal([(0,-283,-89),(0,-311,-46),(56,-314,-13),(72,-306,35),
         (61,-278,84),(41,-253,101),(19,-226,115),(.05,-200,125)],7)
  outer=cardinal([(129,-277,-83),(138,-293,-51),(143,-294,0),(142,-271,51),
         (125,-240,90),(89,-207,119),(44,-185,128),(.04,-177,128)],7)
  q=hem[None,:,None]
  V=lerp(inner[:,None],outer[:,None],q)
  V*=vec(k,1,1)
  falloff=(1.-np.arange(7)/7.)**2
  V[:7,:,1:]+=falloff[:,None,None]*(6.*(hem**2-hem))[None,:,None]
  V[:26,:,1]+=(12.3*np.sin(np.linspace(0.,pi,26)))[:,None]*(q[0,:,0]**5-.33*q[0,:,0]**2)
  uv=np.stack(np.broadcast_arrays(np.linspace(0,1,len(V))[:,None],q[0,:,0]),axis=-1)
  w.fabric(V@R.T+WA,NAVY,47,3.,uv,5)
  # The red silk carried below the sailor stripes.
  near=cardinal([(111,-212,96),(81,-191,122),(47,-180,134),(5,-176,141)],9)
  far=cardinal([(111,-212,96),(89,-170,110),(51,-162,131),(9,-169,137)],9)
  field=lerp(near[:,None],far[:,None],np.linspace(0,1,8)[None,:,None])
  w.fabric(field*vec(k,1,1)@R.T+WA,FLOWER,48,3.)
def dress(w):
 pleats(w)
 sleeves(w)
 collar(w)
 neckerchief(w)
def outfit(s):
 w=lower(s)
 both(w)
 dress(w)
 return w
