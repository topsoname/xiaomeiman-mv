"""How the fastener sits among the strands in the cheek-to-cheek shot.
The original silhouette remains the registered print when the clasp arrives.
Keep the centre still on the hair; the free edge settles a few frames later."""
from dataclasses import dataclass
from math import radians,cos,sin
import numpy as np
@dataclass(frozen=True)
class Cut:
 yaw:float
 rise:float
 turn:float
 camber:float
 take:float
 strand:int
 light:float
pop=[
 Cut(.0,.0,.0,.0,.0,0,1.),
 Cut(-21.,-19.,-3.7,.87,1.,0,1.15),
 Cut(-21.,-19.,-3.7,.87,1.,1,1.15),
 Cut(-24.,-27.,-4.6,1.,1.,2,1.32),
 Cut(-19.2,-25.,-3.5,1.06,1.,3,1.12),
 Cut(-22.,-22.,-2.63,.78,.94,4,1.24),
 Cut(-14.,-15.,-4.7,.643,.93,5,1.214),
 Cut(-18.1,-23.5,-3.2,.83,.93,6,1.156),
 Cut(-19.8,-22.,-2.9,.72,.96,7,1.096),
 Cut(-21.9,-23.1,-3.45,.82,1.04,8,1.14),
 Cut(-18.9,-24.6,-3.91,.78,.93,9,1.127),
 Cut(-20.3,-21.67,-2.76,.83,.96,10,1.13),
 Cut(-20.52,-23.1,-3.45,.69,.97,11,1.153),
 Cut(-20.81,-24.24,-3.32,.72,.985,12,1.174),
 Cut(-21.04,-23.77,-3.61,.844,.93,13,1.183),
 Cut(-20.6,-23.2,-3.48,.766,.955,14,1.116)]
def rise(t,b,e):
 s=min(1.,max(0.,(t-b)/(e-b)))
 return s*s*(3-2*s)
def bell(t,b,c,e):return rise(t,b,c)*(1-rise(t,c,e))
def follow(z):return .5-.5*cos(np.pi*z)
def rx(a):
 a=radians(a);c,s=cos(a),sin(a)
 return np.asarray([[1.,0.,0.],[0.,c,-s],[0.,s,c]])
def ry(a):
 a=radians(a);c,s=cos(a),sin(a)
 return np.asarray([[c,0.,s],[0.,1.,0.],[-s,0.,c]])
def rz(a):
 a=radians(a);c,s=cos(a),sin(a)
 return np.asarray([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
def plot(t,design):
 q=design
 seal=rise(t,124.19,124.684)
 close=bell(t,124.437,124.639,124.83)-.394*bell(t,124.731,124.881,125.163)
 bow=bell(t,124.741,125.466,126.263)
 sunset=rise(t,126.315,127.387)
 # The outer edge moving as the stem seats in the curl.
 angle=(q.yaw*(seal+.05*close)+q.take*(1.491*bow-.785*sunset),
        q.rise*(seal+.046*close)+q.take*(-2.326*bow+.857*sunset),
        q.turn*(seal+.056*close)+q.take*(1.927*bow-1.178*sunset))
 matrix=ry(angle[0])@rx(angle[1])@rz(angle[2])
 # A second glint comes from the cream portrait border, which will
 # continue as the moon at dusk. The key stays outside her eyes.
 v=bell(t,126.642,127.108,127.671)
 lamp=np.array([-.612-.051*seal-.141*v,.636-.171*bow+.133*v,.996-.155*v])
 lamp/=np.linalg.norm(lamp)
 h=max(.0,q.camber*(seal+.043*close+.081*bow))
 return matrix,lamp,h
