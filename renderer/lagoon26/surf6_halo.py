"""After the exposure one light goes around the six earlier stars.
Warmth on the metal leads the last flower back to its first owner.
"""
from paper import *
from indicate import xy,turn
import aureole as halo,heliograph as port
from relay import tint,pool,ray
from surf6_glass import ramp
_house=halo.housing
_stop=halo.aperture
_bead=halo.beacon
_pin=halo.development
def housing(v,t,r):
 k=S(t,185.841,186.099)
 if k>.001:
  w=463.+4.*(sqrt(r)-sqrt(306.))
  with v.at():
   v.disc(.0,.0,w)
   v.disc(.0,.0,r,True)
   ramp(v,-w,-w,2.*w,2.*w,[(-.73*w,-.85*w),(.8*w,.92*w)],
      [tint(J,.274*k),tint(0xff4774be,.137*k),tint(D,.773*k),tint(J,.155*k)],
      [.0,.259,.651,1.])
   with v.at():
    v.disc(.0,.0,w-64.)
    v.dot(.0,.0,w-66.,0xff091639,.71*k)
    v.arc(.0,.0,w-69.,-143.,67.,0xff729ccc,2.11,.893*k)
    v.arc(.0,.0,w-71.,58.,43.,L,2.38,.646*k)
    reveal=S(r,398.,361.)
    v.arc(.0,.0,r+9.,-21.,51.,J,2.27,.753*k*reveal)
    v.arc(.0,.0,r+5.,143.,27.,J,1.45,.675*k*reveal)
 _house(v,t,r)
def stop(v,t,x,y,r):
 # Eight actual moving facets, with the existing seam as their shared
 # edge and a narrow highlight on the face turned towards the sun.
 light=S(t,186.444,186.755)*(1.-S(t,187.071,187.342))
 if light>.001:
  one=1.-S(t,186.444,186.954)
  opening=335.*one
  with v.at():
   v.disc(.0,.0,r-.36)
   for i in range(8):
    a=45.*(i+one)
    p=opening*turn(a)
    q=p*turn(45.)
    left=p+2.06*r*turn(a-67.5)
    right=q+2.06*r*turn(a-22.5)
    color=(.75+.25*cos(radians(a+124.)))*light
    with v.at():
     v.clipshape(shape(xy(p),xy(left),xy(right),xy(q),()))
     across=p+166.*turn(a+22.5)
     ramp(v,-r,-r,2*r,2*r,[xy(p),xy(across)],
         [tint(0xff72a3e5,.338*color),tint(0xff457bcd,.307*color),
          tint(0xff1d3f74,.274*color),tint(0xff0e1d38,.506*color)],
         [.0,.096,.637,1.])
     c=opening*.83*turn(a+22.5)
     pool(v,*xy(c),103.,103.,P,.312*light*one)
 _stop(v,t,x,y,r)

def beacon(v,t,r=halo.TRACK):
 if not 185.615<t<188.025:return _bead(v,t,r)
 a=halo.orbit(t)
 u=halo.THETA+a
 k=S(t,185.732,185.983)*(1.-S(t,187.731,188.007))
 rho=lerp(halo.R0,r,S(t,185.753,185.978))
 c=halo.CEN+rho*turn(u)
 # The reflected glow travels only on the approach to each index.
 # A moving point, six fixed stars; the dial never emits new particles.
 if k>.001:
  with v.at(halo.CX,halo.CY):
   v.disc(.0,.0,462.9)
   if a<-.01:
    v.arc(.0,.0,r,halo.THETA,a,P,23.,.103*k)
    back=min(abs(a),55.)
    v.arc(.0,.0,r,u,back,P,14.5,.185*k)
   intensity=.748+.252*event(t,187.312,.369)
   hot=rho*turn(u)
   pool(v,*xy(hot),104.,104.,P,.32*intensity*k)
   pool(v,*xy(hot),48.,48.,0xffffc96a,.451*k)
   with v.at():
    v.disc(.0,.0,401.,True)
    for j in (0,1):
     v.arc(.0,.0,409.-3.2*j,u-5.-3.6*j,14.+4.4*j,P,5.-2.*j,k*S(t,185.882,186.034)*(.59-.3*j))
   for j in range(1,7):
    angle=halo.THETA-360.*j/7.
    behind=-a-360.*j/7.
    pulse=event(behind,-5.,51.)
    if pulse>.001:
     pos=r*turn(angle)
     pool(v,*xy(pos),39.,39.,P,.648*k*pulse)
 _bead(v,t,r)
 if k>.001:
  hit=event(t,187.332,.352)
  # Match the ivory centre used by the reflection at the opening.
  v.dot(*xy(c),5.53+2.27*hit,C,k*.818)
  v.dot(*xy(c),2.38+1.62*hit,WH,k)
def _sweep(v,z,r,a,p,returning=False):
 # A single travelling light changes the petals. Casting the same
 # band through all five curves keeps the centre from reading as
 # a second circle growing over the flower.
 ink,base=(R,C) if returning else (C,R)
 if p<=0.:return v.flower(*xy(z),r,base,ink,a)
 if p>=1.:return v.flower(*xy(z),r,ink,base,a)
 direction=54.7 if returning else -56.1
 dist=lerp(-1.361,1.361,p)
 def stencil(theta,forward):
  u=turn(direction-theta)
  colors=[C,0xfffff0cb,0xffffb46f,R]
  if forward:colors.reverse()
  paint=sk.Paint(pm(WH))
  paint.setShader(sk.GradientShader.MakeLinear(
    [xy(u*(dist-.164)),xy(u*(dist+.159))],colors,[.0,.442,.607,1.]))
  return paint
 with v.at(*xy(z),r,a):
  for i in range(5):
   v.c.drawOval(xywh(.0,-.48,.695,1.06),stencil(a+i*72.,returning))
   v.c.rotate(72.)
  v.c.drawCircle(.0,.0,.224,stencil(a,not returning))
  v.dot(.0,.0,.228,0xffffd37f,.61*event(p,.281,.422),.026)
def _petals(v,z,r,a,k,lift):
 if k<.001:return
 with v.at(*xy(z),r,a):
  for j in range(5):
   with v.at(.0,.0,1.,72.*j):
    tilt=.52+.451*cos(radians(a+72.*j+26.))
    v.curve([(-.291,-.55),(-.29,-.802,-.185,-.941,-.041,-.945),
             (-.164,-.888,-.239,-.774,-.291,-.55),()],0xffffd072,a=.77*k*tilt)
    v.curve([(.13,-.215),(.145,-.36,.204,-.491,.281,-.508),
             (.244,-.409,.212,-.286,.13,-.215),()],0xffe1ae69,a=.352*k*lift)
  with v.at(.0,.0,1.,-a):
   v.dot(.0,.0,.244,P,.626*k*lift,.022)
   pool(v,-.075,-.086,.148,.129,0xffffcc73,.803*k*lift)
   v.dot(-.057,-.073,.063,WH,.684*k*lift)
def illuminate(v,t,landing=False):
 z,r,a=port.brooch(t) if landing else halo.blossom(t)
 k=S(t,186.696,186.986)*(1.-S(t,187.646,187.804))
 if k>.001:pool(v,*xy(z),1.85*r,1.81*r,P,.194*k)
 if landing:
  _sweep(v,z,r,a,res(t,187.635,187.809),True)
 else:
  _sweep(v,z,r,a,res(t,186.816,187.101))
  f=event(t,186.842,.466)
  if f:
   for i in range(5):
    v.arc(*xy(z),r*(1.21+.282*S(t,186.816,187.101)),a+i*72.-91.,38.*f,P,4.42,f)
 _petals(v,z,r,a,k,S(t,186.927,187.085))
_unwind=halo.blossom
def flight(t):
 z,r,a=_unwind(t)
 if not halo.PIN<t<187.21:return z,r,a
 # Rise a little left of the tip, then travel over it in a single arc.
 # Keep the moving light and pin separated on the face of the lens.
 (s,r0,_),(vel,dr,_)=halo.detachment()
 if t<186.978:
  r=halo.keys(t,((halo.PIN,r0,dr),(186.478,48.,63.),
     (186.719,79.8,126.),(186.978,127.,246.)))
 x=halo.keys(t,((halo.PIN,s.real,vel.real),(186.431,525.,.0),
    (186.619,612.,686.),(186.821,674.,.0),(187.21,halo.CX,.0)))
 y=halo.keys(t,((halo.PIN,s.imag,vel.imag),(186.469,279.,.0),
    (186.612,333.,888.),(186.713,446.,1047.),
    (186.81,518.,323.),(187.207,halo.CY,.0)))
 return complex(x,y),r,a
def pin(v,t):
 if t<186.673:return _pin(v,t)
 illuminate(v,t)
_old_arc=port.arc_light
def arc_light(v,t):
 if not port.START<=t<187.816:return _old_arc(v,t)
 illuminate(v,t,True)
def install():
 if getattr(halo,'_surf6_halo',False):return
 halo._surf6_halo=True
 halo.housing=port.housing=housing
 halo.aperture=stop
 halo.beacon=port.beacon=beacon
 halo.blossom=port.blossom=flight
 halo.development=pin
 port.arc_light=arc_light
