"""Six sounds in the sun. All times in the final score."""
from graphics import *
from acting_curves import Curve as K
turn=K(98.15,-3.95,98.49,-2.8,98.76,.25,99.096,1.91,99.34,.947,99.72,-3.8,100.073,-4.82,100.607,-2.7,101.167,.15,101.58,-.457)
lift=K(98.216,.164,98.427,-.56,98.618,.63,98.799,.29,98.956,-.38,99.135,1.12,
       99.34,.41,99.615,-.374,99.852,.42,100.048,1.,100.436,.46,
       100.724,.53,101.277,-.25,101.636,.06)
sway=K(98.027,-29.,98.611,24.,98.997,31.,99.293,14.,99.762,-41.,
       100.021,-47.,100.55,9.,100.871,24.,101.273,13.,101.661,-30.)
lens=K(98.05,1031.,98.381,1071.,98.639,1095.,99.087,1109.,99.387,1102.,99.599,1104.,100.123,1113.,100.791,1102.,101.69,1076.)
def framing(t):
    z=lens(t)
    a=turn(t)
    return 960+sway(t)-sin(radians(a))*z*.518,1172.-13.*lift(t),z,a
def girl(v):
    x,y,z,a=framing(v.t)
    v.art('crown',x,y,z,.5,1,a)
def printwords(v):
    v.sing('laugh',260,531,153,N,'m900',1.23,0,3,vert=True,how='hit',r=6)
    v.sing('laugh',1664,537,152,N,'m900',1.23,3,6,vert=True,how='pop',r=-5)
radiance=K(98.229,.0,98.607,.376,98.866,.246,99.036,.27,99.197,.587,99.412,.436,
           99.651,.39,99.794,.655,99.888,.69,100.109,1.,100.55,.889,
           100.976,.854,101.52,.56)
def tooth(v,x,y,theta,ra,rb,w,a):
    da=radians(theta)
    t,u=cos(da),sin(da)
    v.poly([(x+t*ra,y+u*ra),(x+t*rb+u*w,y+u*rb-t*w),(x+t*rb-u*w,y+u*rb+t*w)],C,0,a)
ABOVE=((26.7,718.,7.2),(28.5,699.,3.95),(41.8,619.,10.7),
       (44.3,647.,5.8),(54.,594.,7.4),(65.,588.,6.))
BELOW=((24.7,854.,5.3),(26.8,781.,9.4),(37.6,804.,12.7),(40.,827.,6.8))
def fans(v):
    t=v.t
    # Taper the rays into the four corners. The gap between two groups
    # leaves room for one star and its slightly later companion.
    for j,(sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
        timing=t-.026*j
        g=radiance(timing)
        tilt=.94*sin(1.28*(timing-98.418)+1.553*j)+.93*(g-.56)
        for i,(angle,radius,size) in enumerate(ABOVE if sy<0 else BELOW):
            k=radiance(timing-.012*i)
            ra=radius+51-98*k
            w=size*(.43+.89*k)
            tooth(v,960,527,(0 if sx>0 else 180)+(angle+tilt)*sx*sy,ra,1140.,w,.98)
        if sy>0:continue
        for i in (-1,0,1):
            angle=(180 if sx<0 else 0)+i*10.23+1.1*cos((timing-98.454)*1.8)
            ra=941.-(51+16*sin(i*j+1.05))*g
            tooth(v,960,512,angle,ra,1036.,(5.+(i%2)*1.8)*g,.86)
def sparkle(v):
    t=v.t
    for j,(x,y,r,peak) in enumerate(((442,184,52,98.587),(1476,174,66,99.16),
                     (317,939,43,99.789),(1618,949,48,100.069))):
        dx=1. if x>960 else -1.
        m=S(t,peak-.143,peak)
        n=S(t,peak,peak+.449)
        e=m*(1-.52*n)*(1+.25*cos(4.04*(t-peak)))
        v.star(x+dx*13*n,y+(9-21*m+8*n),r*e,C,1.,18*j+22*(t-peak),1.13)
        p=S(t,peak-.04,peak+.145)*(1-.6*S(t,peak+.281,peak+.588))
        if j<2:v.star(x+dx*(63+33*p),y-56-12*p,21*p,C,1.,-(t-peak)*36,1.15)
        else:v.star(x+dx*(85+22*p),y+39+25*p,16*p,C,1.,(peak-t)*35,1.23)
def take(v):
    t=v.t
    v.all(P)
    r=488+58*radiance(t)+33*S(t,98.6,100.23)
    v.dot(960,527,r,R)
    fans(v)
    sparkle(v)
    girl(v)
    printwords(v)
