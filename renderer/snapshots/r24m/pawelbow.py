"""Fold one short foreleg, carrying the toes around the carpus."""
from paper import *
from stagebody import local,project,vec
from acting_curves import Curve
from indicate import xy
INK=0xff172747
FS=0xfffdf0df
def point(v):return complex(*project(v))
def unitvec(y):return y/max(1.e-8,abs(y))
def bearing(V,a,b):
 n=np.linalg.norm(V)
 u=V/n
 phi=atan2(u[1],u[0])+radians(a)
 th=atan2(u[2],np.linalg.norm(u[:2]))+radians(b)
 return n*vec(cos(phi)*cos(th),sin(phi)*cos(th),sin(th))
O=local(470.,694.,65.)
U0=local(534.,666.,81.)
U1=local(580.,588.,89.)
U2=local(589.,553.,99.)

# The paw hesitates in the air as her chin lifts. The wrist bends a
# little later than the elbow, settling beside the red neckerchief.
ELBOW=Curve(197.197,0.,197.341,.025,197.593,.364,197.917,.946,
            198.073,.997,198.368,.916,198.622,1.,198.97,.937,199.27,.956)
WRIST=Curve(197.217,0.,197.39,.045,197.605,.33,197.951,.969,
            198.082,1.,198.369,.94,198.665,.986,199.125,.923)
KNUCKLE=Curve(197.192,0.,197.325,.023,197.62,.265,197.874,.737,
            198.121,.929,198.319,.781,198.67,.949,199.192,.81)
def joints(t):
 a=ELBOW(t)
 k=WRIST(t)
 j=KNUCKLE(t)
 e=O+bearing(U0-O,51.*a,9.*a)
 w=e+bearing(U1-U0,-28.72*k,33.*k)
 p=w+bearing(U2-U1,-83.*j,6.*j)
 return O,e,w,p

erasepaw=polygon([(506.,628.),(511.,614.),(525.,594.),(541.,573.),(551.,549.),
        (555.,529.),(561.,512.),(586.,505.),(644.,515.),(653.,575.),
        (636.,607.),(607.,634.),(584.,669.),(562.,708.),(551.,737.),
        (528.,758.),(498.,733.),(474.,706.),(464.,668.),(486.,645.)])
def chest(v,src,garment):
 with v.at():
  v.clipshape(garment,True)
  v.clipshape(erasepaw,True)
  v.c.drawImage(src,0.,0.,sampler('linear'))
 v.curve([(479.,646.),(509.,630.5),(510.,704.),(521.,757.),(463.,727.),(459.,668.),()],FS)
 # Meet the bottom of the scarf in the original painted stroke.
 v.curve([(454.,703.),(452.,666.),(460.,663.,477.,651.,509.7,633.),
          (517.,648.,515.,693.,522.,713.),(529.,729.,535.,749.,538.,783.),
          (515.,743.),(459.,713.),()],FS)
 v.curve([(500.6,627.6),(506.6,624.),(508.8,631.9),(499.6,634.5),()],INK)
 v.curve([(505.1,623.),(512.2,634.2,513.8,653.,514.2,666.8),
          (516.4,696.5,523.,705.,526.3,717.4),
          (534.,738.,537.,754.,541.3,785.5),
          (537.,785.9),(533.,756.,527.,732.,519.3,715.),
          (509.,689.,515.,650.,505.,634.),(478.,650.,470.,650.,453.,664.),
          (467.,650.4,485.,639.,504.,631.),()],INK)
def pathof(o,e,w,p,k):
 u=unitvec(p-w)
 f=unitvec(w-e)
 r=u*1j
 q=f*1j
 end=p+u*31.19
 pL=p-r*31.6
 pR=p+r*31.6
 wL=w-q*30.16
 wR=w+q*31.2
 eL=e-q*44.6
 eR=e+q*41.2
 curve=lambda *a:tuple(i for z in a for i in xy(z))
 def at(a,b):return p+r*a-u*b
 s=S(k,.236,1.)
 start=lerp(505.+631.2j,eL+18.*f,s)
 back=lerp(508.+732.j,e+(-37.+9.j),s)
 inside=[xy(start),curve(lerp(start+34.-26.j,wL-f*29.,s),lerp(pL-u*32.,pL-u*13.,s),pL)]
 lower=[curve(at(-31.6,-16.6),at(-16.2,-31.5),end),
        curve(at(16.3,-31.2),at(31.6,-19.2),pR),
        curve(pR-u*14.,wR+f*19.,wR),
        curve(wR-f*28.,eR+f*21.,eR),
        curve(eR-26.*f,lerp(e-6.+47.j,e-12.+57.j,s),back)]
 return inside,lower,at,curve
# At the instant the chin releases the digits are compressed against it.
# The deeper elbow crease unfurls as she rocks back on the first syllable.
FIRST=[(507.3,631.1),(530.,615.6,553.8,577.,558.2,557.),
       (563.,534.,580.6,518.4,596.8,524.4),
       (608.,527.3,618.8,537.,619.,550.8),
       (620.,568.2,604.5,584.9,601.,597.),
       (596.3,613.3,582.,670.,564.,692.),
       (545.,717.,534.,724.5,522.,732.6)]
DIMPLES=[[(597.,523.8),(590.,524.4,583.,530.,579.7,539.2),
           (584.2,533.,592.9,525.5,601.6,526.3)],
         [(616.3,542.8),(609.4,536.9,602.,541.3,594.6,550.3),
           (604.,543.4,612.,540.,618.,549.6)]]
def outline(t):
 o,e,w,p=map(point,joints(t))
 i,b,at,c=pathof(o,e,w,p,WRIST(t))
 marks=[]
 for a in (-12.,9.):
  marks.append([xy(at(a+1.,-29.3)),c(at(a-6.,-27.1),at(a-8.,-21.6),at(a-8.,-12.4)),
   c(at(a-6.,-20.4),at(a+2.,-27.1),at(a+9.,-29.7))])
 return i+b,marks
REST,PADS=outline(197.)
def relax(out,base,start,a):
 return [tuple(s+(d-b)*a for s,b,d in zip(*p))for p in zip(out,base,start)]
def curl(v,t):
 flex=S(t,197.261,197.682)
 a=1.-flex
 edge,toes=outline(t)
 edge=relax(edge,REST,FIRST,a)
 v.curve(edge+[(471.,695.),()],FS)
 v.curve(edge,INK,4.66+1.17*a)
 if a:
  # Taper the line where the foreleg first lifts off her body.
  s=S(a,.367,.924)
  v.curve([(503.9,721.5),(512.,726.,515.5,728.,520.5,731.4),
           (525.,728.4,533.,720.3,541.,714.8),
           (530.9,727.,532.,736.9,535.,755.3),
           (530.,751.5),(525.,736.,516.1,731.1,503.9,721.5),()],INK,0.,s)
 for m,p,f in zip(toes,PADS,DIMPLES):
  v.curve(relax(m,p,f,a)+[()],INK)
