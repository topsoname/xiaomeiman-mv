"""Hold the wet light under the lash until the blink lets it slip.
The original eye, meniscus, volume curve, bead centre, skin channel and
departure at her chin are preserved. Remap the cold edge to the light on
her skin after she opens her eyes. The activated arc and glints are tied
to the surface. Append last, after petalrain26.
"""
from paper import *
from indicate import xy
import tearglass as wet
import petalrain26 as rain
from tearglass import anchor,channel,amount,mapping,raw,smooth,INKS

def lean(f):
 press=S(f,12016.91,12027.64)*(1.-S(f,12028.91,12033.04))
 return 1.-press*.084

def degree(t):
 f=t*60.
 return S(f,11998.10,12014.10)*(1.-S(f,12028.23,12032.84))

def catch(t,z,r,a,angle,tip,k,tiponly=False):
 # Measure the moving lower-lid tangent on the projected face. Remap
 # its two contact points into the rotating local frame of the drop.
 f=60.*t
 span,shift,shut=1.67,.409,.76
 cut=S(f,12022.21,12030.58)
 pivot=S(f,12022.8,12029.39)
 c=wet.CORNER
 eye=wet.lid(t)
 p,root,q=mapping(np.array([complex(*wet.cubic(eye,x))for x in (c+.048,c,c-.048)]),t)
 u=(q-p)/abs(q-p)
 rw=r/sqrt(a)*lean(f);hh=r*a
 drift=lerp(((z-root)/u).real*.758,-7.35,pivot)
 closure=wet.rg.act(t).close
 tuck=.32+shut*closure+1.36*(1.-closure)*(1.-pivot)
 peg=root+u*complex(drift,tuck)
 half=rw*lerp(span,.068,cut)
 rot=complex(cos(radians(angle)),-sin(radians(angle)))
 def local(p):
  q=(p-z)*rot
  return complex(q.real/rw,min(-.043,q.imag/hh))
 height=1.+tip
 width=.552285/(1.+tip*2.72)
 top=-1j*height
 a0,b0=local(peg-u*half),local(peg+u*half)
 l=lerp(top,a0,k);right=lerp(top,b0,k)
 if tiponly:
  px=(l+right)*.5
  return z+complex(px.real*rw,px.imag*hh)/rot
 dx=lerp(-shift*span,.194,cut)
 # Support the soft shoulders before the tip is released.
 def shoulder(pt,side):
  tx=pt.real*side
  if tx>1.:x=max(1.,tx+dx)
  else:x=lerp(tx,.18+.60*tx,.87)
  return complex(x*side,pt.imag+.022+.222*cut)
 e1=lerp(top-width,shoulder(a0,-1),k)
 e2=lerp(top+width,shoulder(b0,1),k)
 def swing(pt):
  ease=.416+.187*cut
  return lerp(.592,max(.123,-pt.imag*ease),k)
 def seq(*ps):return tuple(w for x in ps for w in xy(x))
 # Slightly bowed upper edge joins the existing wet line.
 bow=.065j*k
 topedge=seq(l+(right-l)*.265+bow,l+(right-l)*.689+bow,right)
 return shape(xy(l),topedge,seq(e2,1.-1j*swing(b0),1.+0j),(1.,.552285,.552285,1.,0.,1.),
         (-.552285,1.,-1.,.552285,-1.,0.),seq(-1.-1j*swing(a0),e1,l),())

def trail(v,t):
 f=t*60.
 if f<=12023.21 or f>=12087.44:return rain.trail(v,t)
 # The trace only becomes visible once the water has been squeezed out.
 if f<=12027.53:return
 b=1.-S(t,201.229,201.457)
 if b<=0.:return
 fade=S(f,12026.25,12037.5)*.859
 wetness=S(f,12035.35,12048.30)
 show=S(f,12027.53,12030.91)
 r=S(t,200.389,200.537)*show
 cap=anchor(t)
 s=np.linspace(0.,1.,85)
 route=np.interp(amount(t)[0]*s,*channel())
 route+=(cap+1.91j-route[0])*(1.-smooth(s,0.,.39))
 route+=(raw(t)-route[-1])*smooth(s,.44,1.)
 path=mapping(route,t)
 # Only guide the short neck. Rejoin the original skin path as she turns.
 spring=S(f,12026.25,12028.84)*(1.-S(f,12035.8,12043.61))
 if spring:
  z=wet.head(t)
  rr,aa,angle,tip,*_=wet.stretch(t)
  tip+=.18*event(t,200.418,.246)
  top=catch(t,z,rr,aa,angle,tip,degree(t),True)
  root=path[0]-3.62*(1.-S(f,12031.1,12037.4))
  d=top-root
  q=(z-top)/abs(z-top)
  flat=lerp(q,d/(abs(d)+1.e-6),.69)
  end=top+flat*5.36
  span=end-root
  c1=root+.378*span
  c2=end-flat*.312*abs(span)
  droop=root*(1.-s)**3+3.*c1*s*(1.-s)**2+3.*c2*(1.-s)*s*s+end*s**3
  path=lerp(path,droop,spring)
 D=np.gradient(path)
 normal=1j*D/np.maximum(1.e-7,abs(D))
 h=(.87+1.09*np.cos(s*8.-.13)**2+2.76*s**7)
 h*=(.82+.18*S(t,200.544,201.13))*r
 w=1.-.37*smooth(t,200.646,201.113)*smooth(s,.84,.16)
 h*=1.-S(t,200.637,200.96)*smooth(s,.651,.053)
 h+=.37*S(t,200.69,201.06)*smooth(s,.204,.298)*smooth(s,.655,.31)
 quiet=S(f,12026.25,12030.33)*(1.-S(f,12039.14,12051.81))
 h=lerp(h,(.837+.184*smooth(s,.15,.95)+.82*s**3.)*show,quiet)
 # Joined edges with thicker lips where it touches the lashes and the bead.
 edge=h*normal*w
 pinch=1.-S(t,200.656,200.969)
 edge*=(1.32 - .29*S(t,200.904,201.20)) + .37*smooth(s,.448,.059)*pinch + .24*smooth(s,.64,.995)
 edge+=.197*r*normal*smooth(s,.5,.91)*(1.-S(t,201.12,201.34))
 blue=mix(0xff719ed8,J,S(t,200.994,201.299))
 warm=mix(0xffefbfa9,blue,.338+.59*S(t,200.958,201.22))
 def band(l,r,c,a):
  v.poly([xy(p)for p in np.r_[path+edge*l,(path+edge*r)[::-1]]],c,0,a*b,True)
 glint=lerp((.211+.15*S(t,200.437,200.692))*np.square(np.cos(s*9.-.04+.68*(t-201.))),.19+.13*s,quiet)
 # Paint on the fixed cheek coordinates so the glints do not chase the tip.
 y=route.imag
 ridge=sum(np.exp(-((y-x)/spread)**2) for x,spread in [(606.,6.),(624.,4.1),(648.,9.),(674.,5.),(707.,9.),(738.,7.),(765.,10.),(800.,8.),(845.,16.)])
 ridge2=sum(np.exp(-((y-x)/spread)**2) for x,spread in [(613.,9.),(636.,4.9),(663.,9.),(691.,15.),(733.,6.),(780.,16.),(828.,16.)])
 edge*=1.+(.298+.221*ridge)*fade*(1.-quiet*.66)
 k=wetness*.67
 dist=abs(path[-1]-path)
 tip=1.-smooth(dist,4.,18.)
 # Brief reflections at the turn over the cheekbone. Skin coordinates,
 # never screen-fixed glints. Break up only the optical edge.
 c1=sum(np.exp(-((y-p)/w)**2)for p,w in [(635.,7.),(665.,13.),(711.,8.7),(749.,11.),(803.,16.),(866.,12.)])
 c2=sum(np.exp(-((y-p)/w)**2)for p,w in [(617.,7.),(681.,7.),(731.,9.),(784.,8.),(826.,7.),(886.,10.)])
 warm=mix(mix(warm,0xfff6bb89,.27*fade),0xffda9867,k*.94)
 blue=mix(mix(blue,0xff8cc2ef,.65*fade),0xff72a8ea,k*.846)
 gate=lerp(1.,.126+.248*c1+.49*tip,k)
 band(-1.088,1.111,warm,lerp(.64-.41*fade,.087,k))
 band(-.973,-.973+(1.263+glint)*gate,blue,lerp(.60-.415*fade,.16,k))
 left=(.295+glint)*(1.+fade*(2.26*ridge-1.))*(1.-quiet*.38)
 right=(.368+.9*glint)*(1.+fade*(1.34*ridge2-1.))*(1.-quiet*.32)
 band(-1.01,-1.01+lerp(left,.105+1.127*c1+.28*tip,k),WH,.896)
 band(.818-lerp(right,.081+.624*c2,k),.818,WH,.73)
 v.poly([xy(p)for p in path[-18:]],mix(blue,0xff3e66cb,.41),1.8*r,.35*b*(1.-.68*fade)*(1.-k))
 if k>0.:band(-.71*tip,.481*tip,blue,k*.375)

def bead(v,z,r,a,angle,tip=0.,contrast=0.,shin=0.,bloom=0.,mode=0):
 t=v.t
 grip=degree(t)
 if not grip:
  return rain.bead(v,z,r,a,angle,tip,contrast,shin,bloom,mode)
 if r<.05:return
 # Keep the previous warm transmission underneath the free edge.
 contact=S(t,199.963,200.446)
 k=.662+.338*contact
 level=.61
 tip+=.18*event(t,200.418,.246)
 dark,c,h=INKS
 dark=mix(dark,N,.71*contrast)
 c=mix(c,U,.96*contrast)
 h=mix(h,0xffa3ceff,.86*contrast)
 blue=mix(dark,0xff4e79c6,k*.964)
 color=mix(c,0xfff7e7d9,level*k*.69)
 light=mix(h,0xfffff2df,k*level)
 body=catch(t,z,r,a,angle,tip,grip)
 seat=grip*(1.-S(t*60.,12025.95,12032.96))
 blue=mix(blue,0xff699ddd,seat*.56)
 color=mix(color,0xffa1d0fc,.67*seat)
 light=mix(light,0xffe9f7ff,.68*seat)
 with v.at(*xy(z),r/sqrt(a)*lean(60.*t),angle,r*a):
  if contact>.001:
   # Inverse map the warm light. The drop can tip, the sun cannot.
   u=radians(angle);y0=sin(u);x0=cos(u)
   ox=(.114*x0+.135*y0)*sqrt(a);oy=(-.114*y0+.135*x0)/a
   with v.at(ox,oy,.982):
    v.path(body,0xffc47365,a=contact*(.245-.123*seat))
    def at(phi,w):
     j=radians(phi-angle)
     return w*cos(j),w*sin(j)
    v.curve([at(35.,.875),(*at(42.,.99),*at(73.,1.064),*at(93.,.975)),
                         (*at(75.,1.162),*at(46.,1.063),*at(35.,.875)),()],
            WH,a=contact*.9)
  v.path(body,color)
  if seat:
   v.curve([(-1.,.08),(-.965,.566,-.524,1.,0.,1.),(.5,1.,.944,.58,1.,.08),
      (.935,.633,.536,1.074,-.007,1.082),(-.527,1.063,-.983,.572,-1.,.08),()],
      0xff436fae,a=seat*.72)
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
  with v.at(-.436+.06*shin+.197*seat,-.421-.046*tip+.275*seat,.836+level*.227*k,38.-.33*angle+22.*seat):
   v.oval(0.,0.,.315-.082*seat,.615-.023*seat,WH)
  v.dot(-.673+.059*shin,.027+.049*seat,.078+.014*k,WH,1.-.82*seat)

def install():
 wet.trail=trail
 wet.bead=bead
