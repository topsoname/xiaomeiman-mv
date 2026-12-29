"""Stationary bearing / slotted ring / eight congruent arched leaves.
Dimensions in 1/1000 of a model unit. Local y points down on the cel.
The coupled dial is driven by the radial slots rather than free-running
tips. Keep a little stop behind the opaque enamel at the end of travel.
"""
import math,cmath
from math import pi,sin,cos,sqrt,atan2,acos,radians,degrees
from cmath import phase
def unit(a):
    return complex(cos(a),sin(a))
def bound(x):
    return min(1.,max(-1.,x))
N=8
PITCH=2*pi/N
B=379.
D=534.
L=517.
R=306.
WIDE=313.
SMALL=17.
PIN=74.-21.j
SIDE=(
  (-56.,2.),(-55.,8.),(-50.,26.6),(-45.,52.),(-40.,79.5),
  (-36.,103.5),(-32.,129.),(-28.,155.),(-25.,175.),(-23.,189.1),
  (-21.,199.5),(-20.1,199.4),(-18.9,192.),(-15.,150.),
  (-12.,126.),(-9.,113.),(-5.,109.),(-1.,108.),(1.3,102.),(2.1,88.))
def arm(r):
    return acos(bound((B*B+D*D-(L-r)**2)/(2*B*D)))
def dial_angle(q):
    return phase(B+PIN*unit(-q))
def polar(q):
    d=sqrt(B*B+D*D-2*B*D*cos(q))
    return L-d
def drive(a):
    # Intersection of the radial slot and the locus of the actuator pin.
    rho=B*cos(a)+sqrt(abs(PIN)**2-(B*sin(a))**2)
    v=(rho*unit(a)-B)/PIN
    return -phase(v)
def profile(a):
    if not SIDE[0][0]<=a<=SIDE[-1][0]:return -1.
    # Shape-preserving cubic Hermite. The largest width lies over the
    # previous leaf's heel when the pin reaches the short end of its slot.
    widths=[(b[1]-c[1])/(b[0]-c[0]) for c,b in zip(SIDE,SIDE[1:])]
    slopes=[widths[0]]+[0. if p*q<=0 else 2.*p*q/(p+q)for p,q in zip(widths,widths[1:])]+[widths[-1]]
    for i,((l,x),(r,y))in enumerate(zip(SIDE,SIDE[1:])):
        if a<=r:
            t=(a-l)/(r-l)
            return x+(y-x)*t*t*(3.-2.*t)+(r-l)*t*(1.-t)*(slopes[i]*(1.-t)-slopes[i+1]*t)
    raise ValueError(a)
def leading(a,w=.0):
    return (L+w)*unit(radians(a))-D
def arc(r,j=0.,rot=0.):
    d=L-r
    m=B-D*unit(-arm(r))
    n=-m/d
    th=j*PITCH+rot
    m*=unit(th);n*=unit(th)
    b=PITCH/2.
    rho=sqrt(L*L-(d*sin(b))**2)-d*cos(b)
    beta=atan2(rho*sin(b),d+rho*cos(b))
    gamma=acos(bound((d*d+L*L-R*R)/(2*d*L)))
    return m,n,beta,gamma,rho
def pair(z):return [z.real,z.imag]
def lift(z):
    return .033*(z*unit(radians(-67.5))).real
