"""The five moving windows in the first second of film.
One flat carrier per silver petal, rolled round its own long hinge.
World units here keep the exact 1920-unit registration of the cel.
"""
import numpy as np
from math import sin,cos,radians,pi
Z=2716.
FILM=3.1
# Independent timing for the five centre-line bearings, in seconds.
DELAY=(.043,.0,.071,.029,.054)
DIAL=(473.,.161,6.2,.198,33.,10.,16.,-2.75,.084,.714)
BASE=-177.3
def smooth(t,a,b):
 s=max(0.,min(1.,(t-a)/(b-a)))
 return s*s*(3.-2.*s)
def shape(r,dip):
 # Equal first and final tangent for a rounded base. Thin chord at
 # the stem and a larger bulb at the far end.
 return np.array([[0.,dip,0.],[.09,dip,0.],[.312,.422,0.],[.312,.676,0.],
    [.312,.858,0.],[.171,1.,0.],[0.,1.,0.],
    [-.171,1.,0.],[-.312,.858,0.],[-.312,.676,0.],
    [-.312,.422,0.],[-.09,dip,0.],[0.,dip,0.]])*r
def rz(d):
 c=cos(radians(d));s=sin(radians(d))
 return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
def ry(d):
 c=cos(radians(d));s=sin(radians(d))
 return np.array([[c,0.,s],[0.,1.,0.],[-s,0.,c]])
def rx(d):
 c=cos(radians(d));s=sin(radians(d))
 return np.array([[1.,0.,0.],[0.,c,-s],[0.,s,c]])
def view(t):
 r,b,x,d,spin,p,w,off,s,e=DIAL
 u=smooth(t,s,e)
 u=.762*u+.238*smooth(t,-.047,e-.063)
 return 1.+(d-1.)*u
def axes(t,j):
 r,b,x,d,spin,p,w,off,s,e=DIAL
 a=smooth(t,s+DELAY[j],e+DELAY[j])
 h=smooth(t,s-.306,e+.193)
 spin0=off*(1.-a)+42.*t
 # Yaw each plate about its long axis. Motion of the carriage and
 # motion of the near end of the reed are separate.
 outer=rz(-72.*j-spin0)
 ang=rx(4.25*sin(j*2.4-.6)*(1.-a)+p*a)@ry(5.*cos(2.09*j)*(1.-a)+w*a)
 base=np.array([0.,b*r,0.])
 shaft=ang@base
 centre=outer@(base+np.array([0.,x*h,0.])-shaft)
 M=np.eye(4);M[:3,:3]=outer@ang;M[:3,3]=centre
 return M
def sun(t):
 a=smooth(t,-.15,1.61)
 u=np.array([-.71+.55*a,.726+.21*a,1.51+.331*a])
 return u/np.linalg.norm(u)
def polygon(p,n=64):
 u=np.linspace(.0,1.,n,endpoint=False);v=1.-u
 B=np.stack((v**3,3.*u*v*v,3.*u*u*v,u**3),1)
 return np.vstack([B@p[i:i+4]for i in (0,3,6,9)])

def split(points,n=8):
 # Split before taking perspective to keep the silhouette stable at UHD.
 g=[]
 for i in (0,3,6,9):
  a,b,c,d=points[i:i+4]
  for j in range(n):
   u=j/n;v=1.-u
   p=v**3*a+3.*v*v*u*b+3.*v*u*u*c+u**3*d
   s=(v*v*(b-a)+2.*v*u*(c-b)+u*u*(d-c))/n
   if j:g.append(p-s)
   g.extend([p,p+s])
  g.extend([d-(d-c)/n,d])
 return np.array([x for i,x in enumerate(g)if i==0 or i%(n*3+1)!=0])
