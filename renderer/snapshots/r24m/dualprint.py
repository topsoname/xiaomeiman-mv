"""The day and night windows turn into two facing portraits. The two
subjects share a single exposure once the circles reach the same plane.
"""
from paper import *
from indicate import xy
import onecrossing as sea
import accordions as cards

IN=194.087
FIRST=194.416
BEAT=194.5297
MEET=194.939
OPEN=195.412
END=197.412
WINDOWS=(467.+647.j,1453.+647.j)
CROPS=(379.+509.j,691.+366.j)
RADII=(181.,195.)
MID=956.+523.j
PIN=809.+565.j
ZOOM=1.013
LOCK=PIN-sum(CROPS)*(.5*ZOOM)

# Negative space between the cat's ears and the hair, then down the
# profile. The girl's chin and the resting paw travel together.
GAP=((-40.,339.),(224.,339.),(346.,360.),(398.,393.),(418.,418.),(431.,430.),
     (458.,437.),(501.,454.),(533.,456.),(536.,471.),(548.,491.))
LEFT=GAP+((567.,488.),(730.,461.),(1540.,460.),(1540.,1300.),(-50.,1300.))
RIGHT=GAP+((568.,523.),(567.,535.),(551.,583.),(537.,627.),(514.,795.),
           (491.,920.),(493.,1180.),(-97.,1180.))
TAIL=((3.,515.),(249.,590.),(256.,654.),(242.,692.),(235.,747.),(235.,811.),
      (257.,828.),(241.,890.),(103.,933.),(3.,926.))

def lyric(v,t,j):
 x=960.+(2*j-1)*754.
 v.sing('today',x,509.,188.,N,'m900',1,9+j,10+j,how='rise',lead=.176,amplitude=.54)
 # Separate each seal from its print. The two paths end under the words.
 a=(cards.left(IN) if j==0 else cards.right(IN)).to_screen(0.,311.,-2.92)
 step=S(t,194.112+.019*j,194.565+.762*j)
 h=step*pi*.5
 pos=a+(x-a.real)*sin(h)+1j*(681.-a.imag)*(1.-cos(h))
 tilt=31.*(t-191.)+35.*j+148.*step+(-1.4+2.8*j)
 r=20.+11.5*event(step,0.,1.)+5.*step
 v.flower(*xy(pos),r,R,C,tilt)

def moving(t,j):
 p=S(t,194.132,194.513)
 w=(557.+645.j,1238.+504.j)[j]
 return lerp(WINDOWS[j],w,p),lerp(269.,215.,p)
def windows(v,t):
 a=1.-S(t,IN,194.35)
 b=1.-S(t,IN,194.262)
 if b:
  v.c.saveLayerAlpha(None,round(255*b))
  sea.w.tide(v,t)
  v.end()
 for j,o in enumerate([cards.left(t),cards.right(t)]):
  c,r=moving(t,j)
  with v.at(*xy(c),r/269.):
   with v.at(*xy(-WINDOWS[j])):
    if b:
     v.c.saveLayerAlpha(None,round(255*b))
     o.frame(v,t,j,stamp=False)
     v.end()
    sea.h.scene(v,t,o,j)
    if j:sea.w.bow(v,t)
 if a:sea.letters(v,a)

def progress(t):
 return res(t,FIRST,END)
def camera(t):
 p=progress(t)
 h=895.+103.*p
 d=962.-23.*p-.735*h+1j*(1111.-h)
 s=S(t,194.679,195.544)
 return lerp(LOCK,d,s),lerp(ZOOM,h/1024.,s)
def lens(t,j):
 c0,r=moving(t,j)
 b=S(t,194.543,MEET)
 z=lerp(r/RADII[j],ZOOM,b)
 c=lerp(c0,LOCK+ZOOM*CROPS[j],b)+(-11.j if j else 15.j)*sin(pi*b)
 d,q=camera(t)
 return c+(d-LOCK)+(q-ZOOM)*CROPS[j],z+(q-ZOOM)

def together(v,d,q):
 with v.at(*xy(d),q):
  v.art('touch',0.,0.,1024.,0.,0.)
def apart(v,t):
 for j in range(2):
  c,q=lens(t,j)
  r=RADII[j]*q
  with v.at(*xy(c)):
   v.disc(0.,0.,r)
   v.all(F)
   with v.at(*xy(-CROPS[j]*q),q):
    v.clipshape(polygon((LEFT,RIGHT)[j]),bool(j))
    v.art('touch',0.,0.,1024.,0.,0.)

def circle(c,r):
 p=sk.Path()
 p.addCircle(*xy(c),r)
 return p
def rim(t,j):
 c,q=lens(t,j)
 blend=S(t,MEET,195.249)
 return lerp(c,MID,blend),lerp(q*RADII[j],453.+31.*progress(t),blend)
def open_out(v,t):
 d,q=camera(t)
 if t>=OPEN:
  v.dot(*xy(MID),453.+31.*progress(t),F)
  return together(v,d,q)
 # Unite both clipping paths before painting to keep fine inky lines
 # solid at the seam. Hair flows down into the left window as they meet.
 union=sk.PathOp.kUnion_PathOp
 minus=sk.PathOp.kDifference_PathOp
 inside=sk.PathOp.kIntersect_PathOp
 def part(points):return polygon([xy(d+q*complex(*p))for p in points])
 a,z=rim(t,0)
 b,y=rim(t,1)
 l,r=circle(a,z),circle(b,y)
 v.path(sk.Op(l,r,union) if t<195.249 else l,F)
 left=sk.Op(l,part(LEFT),inside)
 right=sk.Op(r,part(RIGHT),minus)
 field=sk.Op(left,right,union)
 aperture=874.*S(t,195.043,OPEN)
 if aperture>0.:
  field=sk.Op(field,circle(867.+786.j,aperture),union)
 # Release the tail from the root after the supporting hands enter.
 if t<195.337:
  space=circle(d+q*(247.+913.j),q*(.001+351.*S(t,195.205,195.337)))
  field=sk.Op(field,sk.Op(part(TAIL),space,minus),minus)
 with v.at():
  v.clipshape(field)
  together(v,d,q)
def draw(v,t):
 v.all(C)
 if t<BEAT:windows(v,t)
 elif t<MEET:apart(v,t)
 else:open_out(v,t)
 for j in range(2):lyric(v,t,j)
