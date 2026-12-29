"""A paw yields, the outer petal bends, and the warm rim rolls to the far side.
The field uses the four-times sampled Blender model built with reed_blender68.
Applied only in the live midair shot, after the sixth photograph was exposed."""
from paper import sk,np,S,R,WH,C,op,atan2,degrees
from indicate import turn,xy
from functools import lru_cache,wraps
from relay import pool
from flutter6_hand import wedge
import flutter6_sky as sky
import petalcatch as cat
import reed171_field as glass

PAPER=(.855,.89,.84,1.03,.67,.635)
LOW,HIGH=4280.57,4336.76
F=glass.restore()
@lru_cache(maxsize=1)
def sheet():
 c=np.array([(30.02,.66)]+[v for row in cat.LOBES for v in zip(row[::2],row[1::2])])
 f=np.arange(16)/16
 p=np.stack([(1-f)**3,3*f*(1-f)**2,3*(1-f)*f*f,f**3],1)
 d=np.stack([-3*(1-f)**2,3*(1-f)*(1-3*f),3*(2*f-3*f*f),3*f*f],1)/16.
 pts,dd=[np.vstack([e@c[j:j+4] for j in range(0,30,3)]) for e in (p,d)]
 return pts,dd

def read(f):
 x=4*(f-4277.)
 j=int(x)
 return F[j]+(F[j+1]-F[j])*(x-j)
def pose(f,cut,grade):
 pts,d=sheet()
 z,k,a,b=sky.blossom(f/60.)
 c=turn(a)
 x,y=c.real,c.imag
 m=np.array([[x,y],[-b*y,b*x]])
 grip,air=grade[:2]
 u=grip+(air-grip)*S(f,4303.,4307.)
 shift=cut[:320].reshape(-1,2)*u
 p=pts@m+shift
 slope=d@m+.5*(np.roll(shift,-1,0)-np.roll(shift,1,0))
 return p,slope,z,k,a,b
def curve(p,slope):
 h=np.c_[p+slope/3.,np.roll(p-slope/3.,-1,0),np.roll(p,-1,0)]
 q=sk.Path()
 q.moveTo(*p[0])
 for row in h:q.cubicTo(*row)
 q.close();return q
def petals(v,opts):
 f=v.t*60.
 data=read(f)
 p,d,z,k,a,b=pose(f,data,opts)
 edge=curve(p,d)
 grip,carry,fill,sheen,ledge,shade=opts
 light=S(f,LOW,4293.3)*(1.-S(f,4322.5,HIGH))
 light*=S(f,4280.89,4286.37)
 params=data[322:342].reshape(5,4)
 contact=data[-1]
 with v.at(*xy(z),k):
  cut=sk.Path(edge);cut.offset(*data[320:322])
  if ledge*light>.001:v.path(cut,0xffb92e24,a=light*ledge)
  v.path(edge,R)
  sx,sy=xy(turn(-a)*(2.7+4.5j))
  r=turn(a)*complex(sx,sy*b)
  with v.at():
   v.clipshape(edge)
   if light*fill>.001:
    ink=sk.Paint(AntiAlias=True)
    ink.setShader(sk.GradientShader.MakeLinear([(46.,47.),(-47.,-46.)],
           [op(0xffa31425,.294*light*fill),op(R,.0),op(0xffff9a50,.36*light*fill)],
           [0.,.441,1.]))
    v.c.drawPaint(ink)
   for i,(diff,ref,x,y) in enumerate(params):
    strength=light*sheen*max(0.,min(1.,ref))
    axis=degrees(atan2(y,x))
    with v.at(x,y,1.,axis):
     pool(v,-7.5,.0,33.,26.,0xff94172e,max(0.,.87-diff)*.347*fill*light)
     pool(v,-7.5,.0,28.,24.,0xffff8f4e,max(0.,diff-.75)*.357*fill*light)
     pool(v,.0,.0,21.,26.,0xffffab51,.493*strength)
     if strength>.014:
      v.curve([(1.1,-7.9),(6.,-4.1,5.7,2.6,3.07,6.93),
        (1.69,7.06,1.4,6.36,1.74,5.63),(3.27,.39,1.87,-4.11,1.1,-7.9),()],
        0xfffff1c8,a=min(.913,.86*strength*strength))
  wedge(v,edge,r.real,r.imag,0xffffac5e,.684-.061*light)
  wedge(v,edge,-r.real*.96,-r.imag,0xffbd2730,.45+.106*light)
  with v.at(.0,.0,1.,a,b):
   v.dot(.87,2.12,16.12,0xffcc3033,.54)
   v.arc(.0,.0,16.28,-6.,159.,0xffcb291f,2.4,.569*light)
   v.dot(.0,.0,15.08,C)
   direc=turn(-a)*complex(-.54,-.72)
   kx,ky=direc.real,direc.imag*b+.84*max(0.,1.-b*b)**.5
   norm=.77+.27*(kx*kx+ky*ky)**.5
   # Keep the enamel's ivory catch light on the warm side of the hub.
   v.dot(-4.+light*(6.91*kx/norm+4.),-5.+light*(6.91*ky/norm+5.),4.58,WH,.93)
  if contact>.00001:
   with v.at():
    v.clipshape(edge)
    x,y=data[-3:-1]
    with v.at(x+3.*contact,y,-1.,-12.,1.):
     pool(v,.0,.0,25.,31.,0xffad1923,.71*shade*contact)
     pool(v,-1.,.0,13.,20.,0xff8a1328,.68*shade*contact)
def install():
 previous=cat.floret
 if getattr(previous,'_rose171',False):return
 @wraps(previous)
 def draw(v):
  f=v.t*60.
  if not LOW<f<HIGH:return previous(v)
  # The outgoing ink already starts to lose edge light as it meets the
  # hairpin. Interpolate coverage along the rim in the two hand-offs.
  n=round(255.*S(f,LOW,4284.87)*(1.-S(f,4332.72,HIGH)))
  if n<=0:return previous(v)
  if n>=255:return petals(v,PAPER)
  z=sky.blossom(v.t)[0]
  with v.at():
   v.clip(z.real-112.,z.imag-112.,224.,224.)
   v.c.saveLayerAlpha(None,255)
   for level,is_applied in [(255-n,False),(n,True)]:
    ink=sk.Paint(BlendMode=sk.BlendMode.kPlus)
    ink.setAlpha(level);v.c.saveLayer(None,ink)
    if is_applied:petals(v,PAPER)
    else:previous(v)
    v.end()
   v.end()
 draw._rose171=True
 cat.floret=draw
