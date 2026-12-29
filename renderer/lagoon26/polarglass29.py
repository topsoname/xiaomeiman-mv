"""Let the lamp find its own reflection on the advancing metal.
In the near plate the pupil is momentarily shaded by the lens hood.
"""
import steadicam29 as motion
import sandglass29 as carriage
import aureole as halo
from surf6_halo import _bead,turn,pool,xy,event
from paper import S,N,C,R,P,WH,lerp,mix
from math import atan2,degrees
def beacon(v,t,r=halo.TRACK):
 if not 185.799<t<186.233:return prior_bead(v,t,r)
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
   # Silver is a reflection, so its stroke belongs to the live metal,
   # not to a finished ring sitting in world space behind the moving sky.
   x,y,rim=halo.dive(t)
   half=rim+157.*S(x-rim,motion.settings.cut,337.)
   reach=c-complex(x,y)
   lift=S(abs(reach)-rim,-12.,39.)
   if lift>0.:
    with v.at(x-halo.CX,y-halo.CY):
     v.disc(.0,.0,half-62.,True)
     theta=degrees(atan2(reach.imag,reach.real))
     for j in (0,1):
      v.arc(.0,.0,half-54.-3.2*j,theta-5.-3.6*j,14.+4.4*j,P,5.-2.*j,k*lift*(.59-.3*j))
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

def lens(v,x,y,r,turn=0,aperture=.4,primary=N,light=C,accent=R,inner=None,core=1.,detail=1.):
 t=v.t
 if 185.625<t<186.19:
  cover=S(t,185.631,185.773)*(1.-S(t,186.054,186.187))
  accent=mix(accent,0xff29496a,cover*motion.settings.lamp)
  light=mix(light,0xffd0e3f3,cover*.134)
 prior_lens(v,x,y,r,turn,aperture,primary,light,accent,inner,core,detail)
def setup(p):
 global prior_bead,prior_lens
 carriage.setup(p)
 if not globals().get('prior_bead'):
  prior_bead=halo.beacon;halo.beacon=beacon
  prior_lens=motion.releaser.lens
  motion.releaser.lens=lens
def install():setup(carriage.Rail(lamp=.781))
