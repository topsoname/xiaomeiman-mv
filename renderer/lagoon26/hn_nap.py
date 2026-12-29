"""Match a falling blossom to its hairpin and follow the draught to the linen."""
from hn_tint import *
import daydoze as nap,petalcatch as petal,billow
from clothesline import contour
from laurel import Enamel,bud,tendon
from indicate import xy, turn
from moonbranch import cubic

def branch(v,u,dark):
 # A delay from branch to leaf tip carries one gust across the casement.
 stem=(-48.-74.j,162.+123.j,315.+76.j,531.+35.j+4.2j*sin(2.31*u))
 g=Enamel(0xff90bce4,0xff83afd7,0xffc5e3fa,0xffb2d4ef) if dark else \
   Enamel(0xffbad8ec,0xffaccde9,0xffdaf1fc,0xffecf5fc)
 tendon(v,*stem,25.,2.1,g.face)
 for i,(k,a,w,b) in enumerate(((.19,84.,224.,.85),(.324,57.,153.,.74),
      (.457,-37.,147.,.82),(.496,62.,181.,.795),(.667,38.,139.,.84),
      (.766,-48.,107.,.715),(.862,62.,104.,.84),(1.,26.,114.,.746))):
  t=u-.034*i
  gust=event(t,1.12 if dark else 1.346,1.321)
  a+=3.51*sin(2.41*t-.31*i)+1.58*cos(3.76*t-.85*i)+(7.83 if dark else -6.34)*gust
  z=cubic(*stem,k)
  root=z+turn(a+9.)*w*.183
  bud(v,z,root,w/460.,a,b*(1.-.14*gust),g,None,.26,.15+.16*gust,-3.6)

def room(v,u):
 wash(v,(60.,80.),(900.,1120.),[0xffd9eaf7,0xffe8f2f7,0xfff8f5e9],[0.,.47,1.])
 # A bright sill, kept away from the dark text. Its angle recurs on the bed.
 nap.slant(v,924.,483.,.488,C,.296)
 nap.slant(v,1446.,125.,.488,C,.295)
 nap.slant(v,1671.,1190.,.488,L,.66)
 nap.slant(v,1597.,34.,.488,L,.49)
 halo(v,1493.,650.,681.,0xfffbeace,.33)
 v.dot(1494.,649.,509.,C)
 with v.at():
  v.disc(1494.,649.,509.)
  pool(v,1634.,340.,913.,918.,0xffffd88b,.288)
  nap.slant(v,1820.,231.,.488,WH,.223)
 with v.at(-60.,-44.,1.205,-9.3):branch(v,u,False)
 with v.at(2023.,-89.,-1.096,-14.,1.096):branch(v,u+.683,True)
 # The bedsheet shares its woven border with the fabric lifting into frame.
 v.curve([(-40.,963.),(279.,896.,501.,1010.,810.,955.),
      (1258.,864.),(1200.,1168.),(-63.,1196.),()],C)
 v.curve([(-28.,1028.),(267.,956.,483.,1081.,861.,1020.),
       (502.,1104.,294.,984.,-28.,1052.),()],0xffbadbef)
 v.curve([(-28.,1064.),(297.,996.,499.,1113.,862.,1055.)],0xff86bddf,3.5,.82)
 pool(v,805.,1079.,295.,76.,0xff415672,.164)
 # One barely moving reflection on the lower hem.
 drift=10.*sin(2.36*u)+39.*S(u,1.68,2.261)
 with v.at():
  v.clipshape(shape((-40.,963.),(279.,896.,501.,1010.,810.,955.),(810.,1174.),(-40.,1174.),()))
  nap.slant(v,-11.+drift,836.,.488,0xff92b8ea,.136)
  nap.slant(v,879.+drift,45.,.488,0xff92b8ea,.138)

def settle(v,p):
 # Local rest positions. Do not redraw the eyes, scarf or the paired sleeves.
 u=v.t-72.731
 with v.at(1305.-85.*p,1098.,(794.+52.*p)/1024.,-4.+3.*p):
  v.c.translate(-.495*1536.,-1024.)
  # A narrow occlusion shadow running under belly, forepaws, and forearm.
  cast=shape((59.,801.),(112.,871.,236.,899.,327.,860.),
     (424.,814.,547.,762.,647.,751.),(763.,770.,860.,828.,898.,877.),
     (724.,765.,604.,764.,413.,844.),(290.,895.,144.,918.,59.,801.),())
  wash(v,(115.,836.),(835.,825.),[op(0xffaa9296,.107),op(0xffb88772,.207),op(0xffad9390,.13)],None,cast,sk.BlendMode.kMultiply)
  v.curve([(617.,686.),(691.,690.,794.,725.,884.,737.),
          (845.,751.,745.,716.,617.,686.),()],0xffb47961,0.,.141)
  # The reflection of the upper sash travels across her crown, outside the face.
  sun=event(u,-.143,2.67)
  pool(v,954.+139.*sun,156.,547.,240.,0xffffdb8c,.104+.062*sun)
  pool(v,1192.-57.*sun,199.,101.,107.,C,.082+.054*sun)
  pool(v,429.,370.,161.,132.,P,.078+.065*event(u,-.25,.87))
  # Folded fabric catches the window at two different intensities.
  v.curve([(83.,976.),(171.,962.,237.,1001.,329.,970.),
           (257.,985.,164.,940.,83.,976.)],0xfff1cfb3,.0,.38)
  v.curve([(551.,821.),(617.,795.,734.,798.,779.,826.),
           (710.,803.,625.,807.,551.,821.)],WH,.0,.739)

def bedroom(v,u,p,j=0):
 room(v,u)
 nap.rest(v,u,p)
 settle(v,p)
 nap.line(v)
 nap.hush(v,u,1)

def catch(v,s,A,B,mode=2):
 from cut import drawshot
 t=v.t
 off=S(t,72.367,72.675)
 if off<1.:drawshot(v,A)
 if off>0.:
  v.all(C,off)
  petal.floret(v)
 if t<=72.524:return
 z=petal.clasp(t)
 alpha=S(t,72.524,72.899)
 border=lerp(-117.,1211.,S(t,72.502,73.071))
 if t>=73.071:
  drawshot(v,B)
 else:
  v.c.saveLayerAlpha(None,round(255.*alpha))
  drawshot(v,B)
  paint=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  lo=max(.0,border)
  hi=border+405.
  paint.setShader(sk.GradientShader.MakeRadial(xy(z),hi,
       [0xffffffff,0xbfffffff,0x40ffffff,0x00ffffff],
       [lo/hi,.35+.65*lo/hi,.65+.35*lo/hi,1.]))
  v.c.drawRect(sk.Rect.MakeLTRB(-10.,-10.,1930.,1090.),paint)
  v.end()
 k=event(t,72.516,.524)
 with v.at(*xy(z)):
  pool(v,18.,-22.,117.,105.,0xffffc356,.29*k)
  v.star(34.,-34.,18.*k,WH,.911*k,-8.)
  v.dot(52.,-54.,3.57*k,C,.86*k)


def slide(p):
 # Integrate a half-cosine speed ramp and coast across the central
 # pillow. The hem is easiest to read when it is travelling steadily.
 r=.236
 if p<=.0:return .0
 if p>=1.:return 1.
 if p>1.-r:return 1.-slide(1.-p)
 if p>=r:return (p-.5*r)/(1.-r)
 return (p-r*sin(pi*p/r)/pi)/((1.-r)*2.)

def turn_over(t):
 xs=np.linspace(-208.,2128.,34)
 def at(x):
  span=(1920.-x)/1920.
  lift=slide((t-74.614-.221*span-.027*sin(pi*span)**2)/.628)
  y=1243.-1577.*lift
  w=96.+125.*sin(pi*lift)
  z=.0056*x+6.84*(t-75.)+.17
  return y+59.*sin(z)-16.*cos(z*1.58),w*(.92+.13*cos(z-.3))
 y,w=np.asarray([at(x) for x in xs]).T
 def edge(r):return np.stack([xs,y+r*w],axis=1)
 def area(r):
  a=edge(r)
  path=contour([a[0],a])
  path.lineTo(2132.,2021.);path.lineTo(-285.,2021.);path.close()
  return path
 return area,edge

def breezy(v,s,A,B,style=1):
 from cut import drawshot
 area,edge=turn_over(v.t) if style==1 else billow.curves(v.t,style)
 if s<.994:drawshot(v,A)
 else:v.all(C)
 # The free edge turns from a thin shadow to a flash of sunlight. All hems
 # are section lines through the same moving cloth, never a separate wipe.
 wash(v,(358.,433.),(1588.,991.),[0xffe7eef1,0xfffff7e6,0xffffdfa0],[0.,.57,1.],area(0.))
 v.path(area(.041),C)
 v.path(area(.191),0xffc0deef)
 v.path(area(.267),C)
 h=edge(.334)
 v.path(contour([h[0],h]),0xff86bddf,3.48,.84)
 wash(v,(514.,355.),(1423.,853.),[0xffc5ddef,0xffe0eff4,0xffffe1b1],[.0,.65,1.],area(.825))
 v.path(area(.978),0xff9fbfdf,.0,.31)
 with v.at():
  v.clipshape(area(1.))
  drawshot(v,B)

def install():
 nap.bedroom=bedroom
 petal.sleep=catch
 billow.breeze=breezy
