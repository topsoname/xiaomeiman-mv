"""Set the pin on the curved side of the hair. Shoulder, eyelid and mouth
retain their established performance. Wind is delayed at the outer locks."""
from breeze6_stage import *
A=64.117
B=66.923
def amount(t):
 # At the handover, the original photographic registration is exact.
 return 1.-S(t,66.384,66.863)
def state(q):
 a,b,c,d,e,f,g=q.wind
 k=amount(q.t)
 lean=girl.Rxyz(23.8+2.56*f,-11.7+3.8*(g-c),-8.78-1.56*f+4.21*(a-e))
 breeze=girl.breeze(q.t-.052)
 lag1=27.6*(breeze[4]-e)
 lag2=33.8*(breeze[6]-g)
 return k,lean,lag1,lag2
class Fields:
 def __init__(self,x,y):
  origin=girl.site(girl.PIN).rest
  basis=girl.local(x,y,origin[-1])-origin
  r=np.hypot(x-girl.PIN.real,y-girl.PIN.imag)
  strength=girl.smooth(r,152.,70.)
  self.pivot=basis*strength[...,None]
  self.tip=girl.smooth(x,838.,1221.)*girl.smooth(y,590.,455.)
  self.curl=girl.smooth(x,904.,1145.)*girl.smooth(y,382.,263.)
  self.tip_low=girl.smooth(x,722.,878.)*girl.smooth(y,371.,512.)*girl.smooth(y,611.,542.)
 def apply(self,pos,q):
  strength,tilt,lag1,lag2=state(q)
  if strength<.00001:return pos
  # The hard pin turns in the local frame of the head with its centre fixed.
  delta=self.pivot@(tilt-np.eye(3)).T
  delta[...,1]-=lag1*self.tip+lag2*self.curl-.513*lag1*self.tip_low
  delta[...,0]+=.488*lag1*self.tip-.382*lag2*self.curl
  delta[...,2]+=.74*lag2*self.curl-.24*lag1*self.tip_low
  return pos+(delta@q.head.r.T)*strength
class Skin(girl.Surface):
 def __init__(self,step):
  super().__init__(step)
  self.fields=Fields(self.x,self.y)
 def place(self,q):
  return self.fields.apply(super().place(q),q)
@lru_cache(2)
def net():return Skin(6.31)
@lru_cache(64)
def sites(z):
 pts=np.asarray(z,complex)
 return girl.Gust(pts.real,pts.imag),Fields(pts.real,pts.imag)
def points(q,z):
 rig,motion=sites(tuple(z))
 p=girl.project(motion.apply(rig.place(q),q))
 return p[:,0]+1j*p[:,1]
@lru_cache(16)
def petals(r):
 cursor=728.+242.j
 result=[]
 for j in range(5):
  angle=turn(12.5+72.*j)
  def pt(x,y):return cursor+angle*r*complex(x,y)
  result.append(pt(-.269,-.361))
  result.extend([pt(-.42,-.665),pt(-.308,-1.013),pt(.0,-1.013),
                  pt(.31,-1.013),pt(.42,-.665),pt(.269,-.361)])
 return tuple(result)
def edge(q,r):
 coords=points(q,petals(r))
 p=sk.Path()
 for j in range(5):
  a,b,c,d,e,f,g=coords[7*j:7*j+7]
  (p.moveTo if j==0 else p.lineTo)(*xy(a))
  p.cubicTo(*xy(b),*xy(c),*xy(d))
  p.cubicTo(*xy(e),*xy(f),*xy(g))
 p.close()
 return p
def flower(v,q,d):
 p=girl.trace(q,girl.PIN)
 near=edge(q,69.1)
 cast=sk.Paint(AntiAlias=True,Color=tint(0xff040e28,.599*d),BlendMode=sk.BlendMode.kSrcATop)
 cast.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,3.55))
 with v.at():
  v.c.clipPath(edge(q,70.67),sk.ClipOp.kDifference,True)
  v.c.translate(3.93+1.83*q.wind[3],6.8-1.75*q.wind[2])
  v.c.drawPath(near,cast)
 # Keep the original red and cream intact at the centre. The upper petal
 # catches sun first, while the one below recedes almost into the hair.
 with v.at():
  v.c.clipPath(near,sk.ClipOp.kIntersect,True)
  gradient(v,p-34.-52.j,p+27.+56.j,
    [tint(0xffffdda6,.27*d),tint(C,.0),tint(0xffb6282d,.311*d)],
    [.0,.44,1.],sk.BlendMode.kSrcATop)
  glint=breath(q.t,64.383,64.941,65.648)+breath(q.t,65.793,66.179,66.61)
  aura(v,p-43.-24.j,26.,0xffffd67b,(.086+.18*glint)*d)
def over(v,q,d):
 # One fine side lock rests on the far lobe. Its anchor travels with the
 # temple. The free end follows the outer hair by a few pixels.
 z=points(q,(638.+149.j,647.+191.j,665.+224.j,694.+242.j,
             669.+221.j,653.+186.j,640.+149.j,
             641.+162.j,648.+191.j,666.+223.j,690.+239.j,668.+221.j,650.+188.j))
 k=1.88*(q.wind[3]-.36)-3.78j*(q.wind[4]-.56)
 p=shape(xy(z[0]),(*xy(z[1]),*xy(z[2]+k*.49),*xy(z[3]+k)),
    (*xy(z[4]+.47*k),*xy(z[5]),*xy(z[6])),())
 v.path(p,0xff152844,0,.986*d)
 v.curve([xy(z[7]),(*xy(z[8]),*xy(z[9]+k*.54),*xy(z[10]+k*.82)),
    (*xy(z[11]+k*.5),*xy(z[12]),*xy(z[7])),()],0xffd9e3ee,a=d*.692)
def warm(v,q,d):
 # The same warm rim follows the face and the sheltered side of the ear.
 a,b,c,e,f,g,h=q.wind
 crown,lobe,nape,chin=points(q,(961.+161.j,622.+465.j,675.+540.j,455.+514.j))
 aura(v,crown,259.,0xff6685cd,.141*d)
 aura(v,lobe,67.,0xfff5ae6b,.113*d)
 aura(v,nape,83.,0xff635273,.112*d)
 aura(v,chin-31.+2.j,76.,0xffe48d5c,.094*d)

def shell(v,q,d):
 # The ear admits light through the cartilage, then throws a tiny warm
 # crescent onto the skin below. Both turn with the same underlying sites.
 a,b,c,e,f,g,h,i,j,k=points(q,(666.+416.j,678.+409.j,688.+419.j,687.+431.j,
                                685.+444.j,679.+449.j,667.+452.j,
                                679.+443.j,679.+430.j,666.+416.j))
 v.curve([xy(a),(*xy(b),*xy(c),*xy(e)),(*xy(f),*xy(g),*xy(h)),
          (*xy(i),*xy(j),*xy(k)),()],0xfff3956c,a=.239*d)
 a,b,c,e,f,g,h,i,j,k=points(q,(566.+502.j,578.+490.j,592.+489.3j,621.+490.j,
      601.+497.j,588.+500.j,577.+510.j,580.+502.j,573.+502.j,566.+502.j))
 v.curve([xy(a),(*xy(b),*xy(c),*xy(e)),(*xy(f),*xy(g),*xy(h)),
          (*xy(i),*xy(j),*xy(k)),()],0xffed8c58,a=.191*d)
def cameo(v,t):
 d=amount(t)
 if d<.0001:return bay.girl.player().act(v,bay.girl.Pose(t))
 q=girl.Pose(t)
 with window(v,247.,-66.,1111.,1160.,1.):
  net().act(v,q)
  warm(v,q,d)
  shell(v,q,d)
  flower(v,q,d)
  over(v,q,d)
def body(v,t):
 x,y,r=bay.framing(t)
 with v.at(x,y,r):cameo(v,t)
def perform(v,old):
 anchor=bay.act
 try:
  bay.act=body
  return old(v)
 finally:bay.act=anchor
def aperture(t):
 # Feather the brief fast locks over a quarter of a design pixel.
 opening=max(S(t,64.828,64.953)*(1.-S(t,65.355,65.451)),
             S(t,65.871,65.953)*(1.-S(t,66.123,66.218)))
 if opening>.08:return 3,.194*opening
def install():mount('pearl',A,B,perform,aperture)
