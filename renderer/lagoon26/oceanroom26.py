"""Match the old sea roundel to the third clear window. The enamel
line is seen from inside only. The far water is registered on the sun.
"""
from paper import *
import rollingglass as rr,rail,coastline as sea,hushwindow as physical,parasol26 as beyond
from relay import pool,ray,tint

def opening(pl,q,s):
 x,y,z,cx,cy,w=beyond.far(pl,q,s)
 # The little reflection is ris­ing from the right-hand bend;
 # protect the type until the last red character is clear.
 k=S(s,.033,.321)*(1.-S(s,.342,.626))
 return x+26.7*k,y+16.*k,z,cx,cy,w
def aperture(pl,s):
 a=S(s,.027,.306)*(1.-S(s,.317,.769))
 k=S(s,.073,.378)*(1.-S(s,.398,.83))
 h=371.+76.*a
 w=780.-202.*a
 r=85.+351.*k
 path=sk.Path()
 path.addRoundRect(xywh(28.*a,63.*a,2.*w,2.*h),r,r)
 if s>.652:
  add=S(s,.657,.978)
  for j in (-1,1):path.addRoundRect(xywh((1670.+251.*(1.-add))*j,.0,1560.,742.),85.,85.)
 path.transform(rr.transform(pl['glass']))
 return path
def sky(v,s):
 k=sea.drift((s-.19)/.697,.462,.415)
 amount=S(s,.066,.358)
 if amount<.001:return
 if k>=1.:return v.all(N)
 # Exposure shifts right to left; use the colors of the sea itself for
 # the in-between and shelter the white foreground from a bright flash.
 def toned(q):
  if q<=.348:return mix(C,0xffaccce9,sc(q/.348))
  if q<=.625:return mix(0xffaccce9,0xff547ab6,S(q,.348,.625))
  return mix(0xff547ab6,N,S(q,.625,1.))
 uv=[.0,.28,.672,1.]
 cols=[tint(toned(sat(k+(.42*d-.101)*4.*k*(1.-k))),amount)for d in uv]
 field=sk.GradientShader.MakeRadial((1460.-145.*k,264.+82.*k),1672.,cols,uv,sk.TileMode.kClamp)
 v.c.drawRect(rect4(-1.,-1.,1922.,1082.),sk.Paint(Shader=field))
def fade(v,s,start,span):
 if s<.361:rail.express(v,span-.345+sea.catchup(s),span,reflected=False)
 sky(v,s)
 if .042<s<.559:
  glow=S(s,.042,.206)*(1.-S(s,.206,.559))
  d=S(s,.038,.464)
  x=1560.-d*227.;y=216.+d*92.
  pool(v,x,y,113.+638.*d,192.+481.*d,0xfffee29e,.687*glow)
def finish(v,pl,q,s,d):
 mask=S(s,.604,.823)
 if mask<.00001:return
 with v.at():
  v.c.concat(rr.transform(pl['bead']))
  v.sq(.0,.0,1595.,777.,C,102.,mask,3.)
  if s>.65:
   add=S(s,.657,.978)
   for j in (-1.,1.):
    v.sq(j*(1670.+251.*(1.-add)),.0,1595.,777.,C,102.,mask,3.)
  v.sq(.0,.0,1582.,767.,0xff6e94c8,97.,.655*d*mask,2.63)
def glass(v,q,s,pl,d):
 x,y,z,bx,by,w=rr.aperture(pl,q,s)
 with v.at():
  v.clipshape(aperture(pl,s))
  with v.at(x,y,z,q.cant):
   v.c.translate(-q.disc[0],-q.disc[1])
   sea.pane(v,q)
  with v.at():
   v.c.concat(rr.transform(pl['glass']))
   v.c.translate(-960.,-472.)
   sea.varnish(v,q)
   if s<.4:
    k=1.-S(s,.0,.396)
    v.poly([(285.+731.*k,-24.),(396.+812.*k,-24.),(776.+374.*k,978.),(716.+331.*k,972.)],C,0.,.262*k)
 finish(v,pl,q,s,d)
 if s>.564:rr.blend(v,S(s,.576,.812),rr.straps,pl,q,d)
 v.sing('view',960,966,101,[C,C,C,C,C,F,F],'m700',1.304,how='rise',lead=.167,amplitude=.437)
def install():
 rr.rig=physical.fourth
 rr.glass=glass
 rr.before=fade
 rr.aperture=opening
 rr.install()
