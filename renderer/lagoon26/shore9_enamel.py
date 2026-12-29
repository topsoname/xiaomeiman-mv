"""The same fastener, turned with the dress-shop view and later at her temple.
Only tiny facets on the existing vermilion shapes. Neither profile is replaced.
The curves are registered in the unprojected cel. All movement is parented
to the same walking head and hair mesh that hold the rest of the drawing."""
from paper import *
from indicate import xy,turn
from motion_eyes import _surface

# Alternate peaks and valleys of the existing five lobes.
TAILOR=((365.19,107.06),
 (375.37,106.55,376.37,118.78,374.44,125.81),
 (378.57,119.48,389.58,116.96,393.56,124.69),
 (398.2,133.19,390.1,142.68,381.19,142.44),
 (388.43,146.96,391.69,158.25,383.81,163.69),
 (377.2,168.12,369.7,162.19,367.56,155.81),
 (367.36,163.44,359.92,172.17,351.81,167.81),
 (343.86,163.45,346.19,152.08,352.69,147.44),
 (345.23,148.43,336.3,143.42,338.19,134.56),
 (339.5,126.09,350.26,123.78,356.56,128.19),
 (352.85,121.14,354.95,108.01,365.19,107.06),())
TEMPLE=((741.69,161.44),
 (764.1,159.34,773.98,185.38,766.44,202.69),
 (777.18,185.19,806.86,181.75,815.81,202.19),
 (825.07,223.07,803.19,241.05,783.56,240.56),
 (801.17,246.59,813.66,270.04,799.81,285.69),
 (783.7,302.38,755.38,288.62,750.31,268.56),
 (747.77,287.88,723.8,308.28,704.56,294.69),
 (688.06,283.28,694.21,257.99,710.31,249.44),
 (692.07,253.88,667.9,243.29,671.19,221.19),
 (674.87,197.78,705.64,195.59,720.69,208.56),
 (706.94,191.11,717.7,160.98,741.69,161.44),())

@lru_cache(2)
def gauge(small):
 points=TAILOR if small else TEMPLE
 center=366.63+139.67j if small else 746.01+233.24j
 diam=(13.68,14.03) if small else (34.42,34.20)
 peaks=tuple(complex(*points[2*j][-2:])-center for j in range(5))
 length=sum(map(abs,peaks))*.2
 return shape(*points),center,diam,peaks,length

def unit(A):return A/np.linalg.norm(A)
def lamp(small,t):
 # The oblique mirror light grazes the pin. Bring the view and half
 # vectors into the local tangent plane rather than spinning a flat glow.
 if small:
  import fitting as rig
  u=t-116.917
  rotation=rig.pose(u)[2].r
  n=unit(np.array([-.45,-.137,.874]))
  beam=unit(np.array([-.363-.173*S(u,.133,2.214),-.803,.653]))
  # The lower third of the room sends a warm glint back as she looks up.
  level=.66+.118*rig.nod(u)+.234*event(u,1.505,1.17)
 else:
  from acting_body import LEAN
  from stagebody import Rxyz
  k=LEAN['touch'](t)
  rotation=Rxyz(-3.2*k,-2.72*k,1.85*k)
  n=unit(np.array([-.382,.012,.898]))
  beam=unit(np.array([-.619,-.57+.246*S(t,124.14,126.74),.594]))
  level=.69+.076*event(t,124.627,.887)-.158*S(t,126.01,127.021)
 L=rotation.T@beam
 H=rotation.T@unit(beam+np.array([0.,.0,1.]))
 b=unit(np.array([1.,.0,-n[0]/n[2]]))
 c=np.cross(n,b)
 q=complex(L[0],L[1])
 return q/abs(q),complex(H@b,H@c),level

def edge(v,path,vector,color,a):
 if a<=.001:return
 # Shade inside the actual silhouette, retaining all of its original ink.
 with v.at():
  v.clipshape(path)
  v.c.translate(*xy(vector))
  v.clipshape(path,True)
  v.all(color,a)

def bead(v,pos,diam,d,H,k):
 with v.at(*xy(pos),.5*diam[0],0.,.5*diam[1]):
  # The lower edge of the small cream bead takes the red of the petal.
  v.arc(0.,0.,1.028,1.,123.,0xffce3627,.191,.61*k)
  v.curve([(-.45,.77),(.357,.832,.81,.456,.865,-.25),(.983,.547,.405,1.156,-.45,.77),()],0xffffb060,a=.91*k)
  x=.43*d.real+.67*H.real
  y=.31*d.imag+.26*H.imag
  v.oval(x,y,.574,.519,WH,.916*k)

def facets(v,path,pos,tips,H,k,sharp=.0):
 with v.at():
  v.clipshape(path)
  for i,p in enumerate(tips):
   r=abs(p);direction=p/r
   br=H/direction
   toward=br.real/.384
   slide=br.imag/.397
   power=.87*sat(.247+.87*toward)
   spin=degrees(atan2(slide,1.43+.26*toward))
   with v.at(*xy(pos),r,degrees(atan2(p.imag,p.real))+90.):
    # A very short shade where one lobe tucks under the adjacent petal.
    with v.at(0.,0.,1. if slide>0. else -1.,0.,1.):
     v.curve([(.061,-.214),(.126,-.249,.226,-.329,.253,-.411),
              (.233,-.263,.175,-.218,.14,-.175),()],0xffbf2b25,a=k*(.353-.173*power))
    if power>.004:
     with v.at(.108*slide,-.606-.18*power,.95+.088*power,spin):
      v.curve([(-.229,.031),(-.139,-.145,.077,-.192,.211,-.045),
               (.065,-.14,-.131,-.079,-.229,.031),()],0xffffa75f,a=k*power*.914)
      v.curve([(-.115,-.056),(-.075,-.097,-.021,-.124,.085,-.111),
               (.027,-.108,-.044,-.086,-.115,-.056),()],0xfffee4a5,a=k*power*(.5+sharp))
    elif toward<-.43:
     v.curve([(-.156,-.84),(-.062,-.944,.097,-.922,.173,-.822),
              (.087,-.984,-.091,-.98,-.156,-.84),()],0xffff855f,a=k*sat(-toward)*.35)

def paint(v,t,small,gain=1.,version=3):
 path,pos,diam,tips,r=gauge(small)
 d,H,k=lamp(small,t)
 k*=gain
 if version in (1,3,4):
  # A short cast into the blue rather than a white border.
  with v.at():
   v.clipshape(path,True)
   v.c.translate(*xy(-.119*r*d))
   v.path(path,0xff080f26,a=k*.51)
  edge(v,path,.087*r*d,0xffc12e26,k*(.53 if version!=4 else .734))
  edge(v,path,-.053*r*d,0xffffbe71,k*(.566 if version!=4 else .734))
 if version in (2,3,4):
  facets(v,path,pos,tips,H,k*(1.36 if version==4 else 1.),.23)
 bead(v,pos,diam,d,H,k)
