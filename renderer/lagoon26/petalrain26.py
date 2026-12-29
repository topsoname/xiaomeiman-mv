"""Follow a little pool of light over her cheek. The lower margin reflects
warmth through the drop; a single sky colour takes over again at the chin."""
from paper import *
from indicate import xy
import tearglass as wet
from tearglass import anchor,channel,amount,mapping,raw,smooth,INKS,convex
oldbead=wet.bead
oldtrail=wet.trail
variant=1
def trail(v,t):
 if not variant:return oldtrail(v,t)
 r=S(t,200.389,200.537)
 b=1.-S(t,201.229,201.457)
 if not r or not b:return
 cap=anchor(t)
 s=np.linspace(0.,1.,85)
 route=np.interp(amount(t)[0]*s,*channel())
 route+=(cap+1.91j-route[0])*(1.-smooth(s,0.,.39))
 route+=(raw(t)-route[-1])*smooth(s,.44,1.)
 path=mapping(route,t)
 D=np.gradient(path)
 normal=1j*D/np.maximum(1.e-7,abs(D))
 h=(.87+1.09*np.cos(s*8.-.13)**2+2.76*s**7)
 h*=(.82+.18*S(t,200.544,201.13))*r
 w=1.-.37*smooth(t,200.646,201.113)*smooth(s,.84,.16)
 h*=1.-S(t,200.637,200.96)*smooth(s,.651,.053)
 h+=.37*S(t,200.69,201.06)*smooth(s,.204,.298)*smooth(s,.655,.31)
 # Joined edges with thicker lips where it touches the lashes and the bead.
 wetness=S(t,200.389,200.527)
 edge=h*normal*w
 f=1.-S(t,200.656,200.969)
 edge*=(1.32 - .29*S(t,200.904,201.20)) + .37*smooth(s,.448,.059)*f + .24*smooth(s,.64,.995)
 edge+=.197*r*normal*smooth(s,.5,.91)*(1.-S(t,201.12,201.34))
 blue=mix(0xff719ed8,J,S(t,200.994,201.299))
 warm=mix(0xffefbfa9,blue,.338+.59*S(t,200.958,201.22))
 def band(l,r,c,a):
  v.poly([xy(p)for p in np.r_[path+edge*l,(path+edge*r)[::-1]]],c,0,a*b,True)
 glint=(.211+.15*S(t,200.437,200.692))*np.square(np.cos(s*9.-.04+.68*(t-201.)))
 band(-1.088,1.111,warm,.64)
 band(-.973,(.29+glint),blue,.60)
 band(-1.01,-.715+glint,WH,.896)
 band(.45-glint*.9,.818,WH,.73)
 # Close the join at the moving meniscus with a narrow, shaded lip.
 v.poly([xy(p)for p in path[-18:]],mix(blue,0xff3e66cb,.41),1.8*r,.35*b)
def bead(v,z,r,a,angle,tip=0.,contrast=0.,shin=0.,bloom=0.,mode=0):
 t=v.t
 if variant==0 or not (199.707<t<201.389):
  return oldbead(v,z,r,a,angle,tip,contrast,shin,bloom,mode)
 if r<.05:return
 # Deposit a tiny peach half-shadow on the skin. As the tear slips below the jaw
 # the background recedes and the blue reflected in the water is all we see.
 settle=S(t,199.963,200.446)
 emerge=S(t,200.259,200.58)
 shore=1.-S(t,201.012,201.367)
 contact=settle*(1.-S(t,201.043,201.184))
 k=shore*(.662+.338*settle)
 level=[0.,.61,.48,.79][variant]
 tip+=.18*event(t,200.418,.246)
 dark,c,h=INKS
 dark=mix(dark,N,.71*contrast)
 c=mix(c,U,.96*contrast)
 h=mix(h,0xffa3ceff,.86*contrast)
 blue=mix(dark,0xff4e79c6,k*.964)
 color=mix(c,0xfff7e7d9,level*k*.69)
 light=mix(h,0xfffff2df,k*level)
 body=convex(tip)
 with v.at(*xy(z),r/sqrt(a),angle,r*a):
  if contact>.001:
   # Inverse map the warm light. The drop can tip, the sun cannot.
   u=radians(angle);y0=sin(u);x0=cos(u)
   ox=(.114*x0+.135*y0)*sqrt(a);oy=(-.114*y0+.135*x0)/a
   with v.at(ox,oy,.982):
    v.path(body,0xffc47365,a=contact*.245)
    def at(phi,w):
     j=radians(phi-angle)
     return w*cos(j),w*sin(j)
    v.curve([at(35.,.875),(*at(42.,.99),*at(73.,1.064),*at(93.,.975)),
                         (*at(75.,1.162),*at(46.,1.063),*at(35.,.875)),()],
            WH,a=contact*.9)
  v.path(body,color)
  v.clipshape(body)
  with v.at(0.,0.,1.,-angle*.55):
   v.curve([(-1.43,.452),(-.55,.566,.32,.803,1.14,-.029),(1.76,1.3),(-1.45,2.),()],light)
   # A light reflected rim and two stops of paint only. Uninterrupted
   # lower edge; no sparkle added on her face.
   v.curve([(-1.4,.212),(-.64,-.36,.335,-.794,1.3,-.251),(1.6,-1.6),(-1.41,-1.711),()],mix(blue,c,.397))
   v.curve([(-1.281,-.395),(-.56,-.699,.514,-.158,1.311,-.305),(1.21,-1.614),(-1.48,-1.773),()],blue)
   v.curve([(-.931,.185),(-.742,.811,.258,1.092,.81,.332),(.523,.99,-.673,1.188,-.931,.185)],WH)
   v.curve([(-1.06,.056),(-.922,.563,-.699,.855,-.407,.928),(-.602,.926,-1.052,.521,-1.06,.056),()],WH,a=.994*k)
   v.curve([(.561,-.915),(.901,-.626,1.09,-.293,.836,.377),(.931,-.211,.814,-.51,.561,-.915),()],WH,a=.641*k)
   v.curve([(-.971,.451),(-.639,.584,.324,.682,.98,.018),(.758,.449,-.055,.891,-.971,.451),()],0xffd5ebff,a=k*.93)
  with v.at(-.436+.06*shin,-.421-.046*tip,.836+level*.227*k,38.-.33*angle):
   v.oval(0.,0.,.315,.615,WH)
  v.dot(-.673+.059*shin,.027,.078+.014*k,WH)
def install():
 wet.trail=trail
 wet.bead=bead
