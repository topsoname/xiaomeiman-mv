"""Warm daylight on the three flowers and three raindrops. All drawing in live transforms.
The bottle's own foreground edge still masks the moving petals.
"""
from paper import S,sk,R,C,N,np,U,shape
from functools import wraps
from relay import pool
import seaglass as glass
import cask176_field
TABLES=cask176_field.restore()
PAPER=(.88,.86,.87,.66)
SPAN={0:(6239.,6240.12,6246.6,6285.32,6290.16),
      2:(6294.,6294.12,6296.15,6311.4,6315.25),
      4:(6323.,6323.12,6325.15,6340.1,6343.83)}
def field(f,lane):
 k=(f-SPAN[lane][0])*4
 i=int(k);tab=TABLES[lane]
 return tab[i]*(1.-(k-i))+tab[i+1]*(k-i)

def draw(v,x,y,r,lane):
 f=v.t*60.
 gold,edge,shine,water=PAPER
 _,A,up,dn,B=SPAN[lane]
 exposure=S(f,A,up)*(1.-S(f,dn,B))
 gone=S(y,-253.,-169.)
 ref=shine*exposure
 arr=field(f,lane)
 white=lane==2
 with v.at(x,y,r):
  if white:
   with v.at(0.,0.,1.+4.6/r):
    for i in range(5):
     a,b,d,c,e,h,df,w,front=arr[i]
     with v.at():
      v.c.concat(sk.Matrix.MakeAll(a,b,.0,c,e,.0,0.,0.,1.))
      v.oval(0.,-.48,.695,1.06,U)
  # Back first, so no individual wall can cut across another petal.
  for i in range(5):
   a,b,d,c,e,h,df,w,front=arr[i]
   thick=-.044*edge*exposure
   if thick:
    with v.at():
     v.c.concat(sk.Matrix.MakeAll(a,b,d*thick,c,e,h*thick,0.,0.,1.))
     v.oval(0.,-.48,.695,1.06,0xff6289d8 if white else 0xffbb3020)
  for i in np.argsort(arr[:5,8]):
   a,b,d,c,e,h,df,w,front=arr[i]
   with v.at():
    v.c.concat(sk.Matrix.MakeAll(a,b,0.,c,e,0.,0.,0.,1.))
    v.oval(0.,-.48,.695,1.06,C if white else R)
    if gold:
     v.c.clipRRect(sk.RRect.MakeOval(sk.Rect.MakeXYWH(-.3475,-1.01,.695,1.06)),True)
     # Front face falls into shade at the collar, then rises back into daylight.
     shade=exposure*(.36*max(.0,.78-df)*gold+.24*water*S(y,-261.,-208.)*(1.-S(y,-179.,-71.)))
     pool(v,.0,-.729,.468,.613,0xff6398d4 if white else 0xffa11530,shade)
     lamp=exposure*gold*(1.-.63*gone)
     pool(v,.0,-.819,.52,.53,0xfffffffc if white else 0xffffa44d,max(.0,df-.47)*.718*lamp)
     spot=ref*S(w,.872,.999)*(1.-.91*gone)
     if spot>.002:
      side=(-a*.54-c*.83)*.133
      pool(v,side,-.833,.25,.25,0xffffffff if white else 0xffffdf6c,spot*.51)
      v.curve([(side-.124,-.875),(side-.066,-.962,side+.041,-.97,side+.114,-.883),
          (side+.049,-.918,side-.023,-.928,side-.124,-.875),()],0xffffffff if white else 0xffffffff if white else 0xfffff4d9,a=.972*spot)
     if gone>.0:pool(v,.0,-.645,.57,.68,0xff7695ed,exposure*gone*.207*water)
  a,b,d,c,e,h,df,w,front=arr[-1]
  with v.at():
   v.c.concat(sk.Matrix.MakeAll(a,b,d*.012,c,e,h*.012,0.,0.,1.))
   v.dot(0.,0.,.224,R if white else C)
   if edge:v.dot(0.,0.,.224,0xffadd2fc,.32*gone*water*exposure)

class NoSpike:
 def __init__(self,v,i):self.source=v;self.lane=i
 def __getattr__(self,k):return getattr(self.source,k)
 def line(self,x,y,X,Y,c,w=3,a=1):
  if w==2.92 and abs(X-x-.23)<.00001 and c==N:return
  return self.source.line(x,y,X,Y,c,w,a)


def rain(v,x,y,r,color,g):
 # Two closely nested, moving streaks are printed inside the old droplet.
 # The darker reflection is hidden as the wet surface touches the water.
 age=v.t-glass.CONTACT[v.lane]
 a=S(age,-.387,-.315)*(1.-S(age,-.086,-.017))
 glow=g*a
 enter=S(y,-320.,-217.)
 veil=S(y,-246.,-172.)
 lick=S(y,-359.,-246.)*(1.-S(y,-223.,-139.))
 z=1.+g*(.042*lick-.019*veil)*a
 with v.at(x,y,r/z,0.,r*z):
  p=shape((0.,-1.58),(-.08,-.91,-.85,-.33,-.85,.22),
      (-.85,1.36,.85,1.36,.85,.22),(.85,-.37,.14,-.93,0.,-1.58),())
  v.path(p,color)
  with v.at():
   v.clipshape(p)
   pool(v,-.42,-.21,1.17,.98,0xff2351ab,.38*glow)
   pool(v,.11,.83,1.03,.64,0xff9cd9ff,(.69-.37*veil)*glow)
   pool(v,.72,-.06,.6,.93,0xff85b4ff,.29*glow)
   # Traveling reflected crescent recedes inside the glass.
   pool(v,.27,.58,.54,.44,0xfffff4b6,lick*.58*glow)
   with v.at(.109*(1.-veil),.139*(1.-enter),.87+.13*lick):
    v.curve([(-.12,.836),(.31,1.02,.70,.63,.59,.151),
     (.551,.53,.347,.777,-.12,.836),()],0xfffafffe,a=glow*(.51+.28*lick))
  dx=.094*(1.-2.*enter)*a
  use=S(age,-.372,-.323)*(1.-S(age,-.059,-.017))
  if use<1.:
   v.bar(-.37+dx,.25-.055*a,.34+.082*lick,85.-a*(12.+18.*veil),C,.146,1.-use)
   v.dot(-.31+dx,-.13-.055*lick,.086,C,1.-use)
  if use>.0:
   with v.at(-.412+.63*dx,.026+.144*veil,.99,-8.+12.*enter):
    v.curve([(.25,-.509),(.061,-.264,-.032,-.218,-.102,.072),
       (-.196,.498,.105,.424,.069,.27),(-.016,.069,.233,-.298,.25,-.509),()],C,a=use)

def install():
 if getattr(glass,'_cask176',False):return
 oldgift,charm,petal=glass.gift,glass.charm,glass.petal
 @wraps(oldgift)
 def flower(v,x,y,kind,r,theta,outline=False):
  if kind!=1:
   i=getattr(v,'lane',0)
   if i in SPAN and SPAN[i][1]<v.t*60.<SPAN[i][-1]:
    return draw(v,x,y,r,i)
  return oldgift(v,x,y,kind,r,theta,outline)
 @wraps(petal)
 def jewel(v,x,y,r,color):
  if hasattr(v,'lane') and v.lane in (1,3,5):
   if v.t<glass.CONTACT[v.lane]-.017:
    return rain(v,x,y,r,color,.95)
  return petal(v,x,y,r,color)
 @wraps(charm)
 def drop(v,m,t,i):
  if 104.618<t<106.097 and t<glass.CONTACT[i]:
   v=NoSpike(v,i)
  return charm(v,m,t,i)
 glass.charm=drop;glass.gift=flower;glass.petal=jewel;glass._cask176=True
