"""Fixed-length folds. One end on the blouse, the other carried by the
same wind which lifts the hair, lagging the knot by a fraction of a beat."""
from kindwind import *
from whitesail import NAVY,CORAL,INK,A,pencil
from stagebody import smooth
def flowing(f):
 t=f.g.t
 m=f.stage
 power=air(t)
 s=np.linspace(0.,1.,103)
 # The free end follows the knot, the hair and the rotation of the
 # upper arm only gradually. The echo travels from root to tip.
 pulse=np.interp(s,[.0,.181,.366,.592,.844,1.],np.r_[power[:5],air(t-.145)[4]])
 vigor=.398+.68*pulse-.218*S(t,211.51,214.19)
 clock=4.1*(t-206.72)-s*5.417+.314*np.sin(.921*(t-205.639)-.3*s)
 swell=27.43-29.*s+19.*np.exp(-s*4.381)+5.01*(1.-m)
 wind=(3.58-11.*pulse)*(.406+.594*s)-3.22*S(t,206.4,208.83)*(.82+.18*s)
 wave=(10.4+18.4*s)*vigor*np.sin(clock)+6.41*vigor*s*np.sin(2.22*clock+1.112)
 rise=(9.52+8.7*m)*np.cos((s-.215)*4.51)
 a,r,g,lag,y0,l,d=(55.,7.,204.56,.36,-20.,345.,1.33)
 q=1.-smooth(t-s*lag,g,g+d)
 target=a-r*(.48+.52*s)+2.37*np.sin(2.*clock+.61)-3.26*pulse
 ph=np.deg2rad((swell+wind+wave+rise)*(1.-q)+q*target)
 yaw=np.deg2rad(-4.3+9.7*vigor*np.sin(clock+.91)+5.*np.sin(s*5.2)-3.*m+y0*q*smooth(s,.259,.643))
 tangent=np.stack((np.cos(ph)*np.cos(yaw),np.sin(ph)*np.cos(yaw),np.sin(yaw)),axis=1)
 normal=np.stack((-np.sin(ph),np.cos(ph),ph*0.),axis=1)
 r0=f.anchor(9.,635.)
 head=inverse(r0.real,r0.imag,101.)
 m1=tangent[1:]+tangent[:-1]
 steps=(l/(len(s)-1))*m1/np.linalg.norm(m1,axis=1,keepdims=True)
 c=head+np.vstack((np.zeros(3),np.cumsum(steps,axis=0)))
 twist=np.deg2rad(8.+13.*np.sin(clock)+9.6*s*np.sin(1.467*clock))
 side=normal*np.cos(twist)[:,None]+np.cross(tangent,normal)*np.sin(twist)[:,None]
 size=(11.8+18.*np.sin(pi*s)**.73)*(1.-.393*s)*(1.-smooth(s,.686,1.056))
 size[-1]=.0
 W=side*size[:,None]
 return camera(c-W),camera(c+W),c
def cloth(v,q,thickness=2.74):
 v.curve(q,CORAL)
 v.curve(q,INK,thickness)
def paint(v,f):
 t=f.g.t
 p=f.anchor(.0,626.)
 high,low,c=flowing(f)
 outline=polygon([xy(z)for z in np.r_[high,low[-2::-1]]])
 outline.close()
 v.path(outline,CORAL);v.path(outline,INK,2.63)
 a,b,c,d,e=air(t)[:5]-.36
 y=f.anchor(-8.+11.3*d+5.61*f.stage,846.+5.2*b)-p
 y=y.real+1.j*min(y.imag,221.18)
 swing=5.*a+3.*d
 # Only the short pleat lies against the chest.
 with v.at(*xy(p),1.,-.31*f.g.hold-1.32*b):
  front=[(-12.,12.),(-72.+swing,99.8,-18.2+d*12.,133.,*xy(y)),
     (*xy(y+45.1-63.j),54.+swing,64.8,12.,12.),()]
  cloth(v,front,2.91)
  pencil(v,1.73+15.j,6.41+swing+48.j,-2.+swing*.81+93.j,5.23)
  knot=[(-20.,26.),(-36.,-5.,-22.,-16.,-.4,-16.),
         (23.,-16.,33.,-4.,21.,25.),(13.,15.,-8.,11.,-20.,26.),()]
  cloth(v,knot,3.)
