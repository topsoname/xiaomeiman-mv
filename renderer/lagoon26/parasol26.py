"""Third bay. The bay itself opens as the side of the warm carriage
falls out of focus. The aperture illuminates one path through the cut."""
from paper import *
import rollingglass as rr,rail,coastline as sea,hushwindow as physical
from relay import pool,ray,tint

def far(pl,q,s):
 x,y=pl['register'];w=rr.width(pl['glass'])
 ax,ay,r=sea.sun(q)
 # Track independently on the two sides of the pane. As yaw falls,
 # bring the sun into the right third; never send it back to the left.
 z=rr.width(pl['glass'])/(1560.*q.z)
 mag0=27.36*8.2/(48.*r)
 k=sea.drift(s/.705,.448,.467)
 mag=lerp(lerp(mag0,1.,k),mag0**(1.-k),.333)
 dx,dy=x-1559.,y-211.
 sx=lerp(1559.,ax,sea.drift(s/.579,.445,.488))+dx*(1.-S(s,.057,.33))
 sy=lerp(211.,ay,sea.drift(s/.664,.546,.384))+dy*(1.-S(s,.028,.345))
 return sx,sy,mag,x,y,w
def sea_mist(v,s):
 # The white sliver on the carriage is the last thing to dim.
 chroma=sea.drift((s-.208)/.654,.432,.452)
 uv=(.0,.52,1.)
 x=1546.-176.*chroma
 hi=165.+193.*chroma
 amt=S(s,.052,.366)
 if amt<.001:return
 if chroma>=1.:return v.all(N)
 old=(C,C,C)
 ramp=(0xff80adde,0xff6b91c7,0xff446dab)
 mid=tuple(mix(a,b,S(chroma,.0,.602))for a,b in zip(old,ramp))
 col=tuple(tint(mix(c,N,S(chroma,b,1.)),amt)for c,b in zip(mid,(.453,.317,.152)))
 field=sk.GradientShader.MakeRadial((x,hi),1650.,list(col),list(uv),sk.TileMode.kClamp)
 v.c.drawRect(rect4(-1.,-1.,1922.,1082.),sk.Paint(Shader=field))
def fade(v,s,start,span):
 age=span-.345+sea.catchup(s)
 if s<.372:
  k=S(s,.094,.454)
  with v.at(1563.,227.,1.+.013*k):
   v.c.translate(-1563.,-227.)
   rail.express(v,age,span,reflected=False)
 sea_mist(v,s)
 if .043<s<.564:
  glow=S(s,.043,.213)*(1.-S(s,.213,.564))
  d=S(s,.038,.477)
  x=1560.-d*227.;y=216.+d*92.
  pool(v,x,y,133.+599.*d,176.+465.*d,0xfffee29e,.861*glow)
def edge(v,pl,s):
 k=S(s,.306,.576)*(1.-S(s,.575,.791))
 if k<.002:return
 with v.at():
  v.c.concat(rr.transform(pl['rubber']))
  v.sq(.0,.0,1593.,771.,0xff88afd9,103.,k*.58,10.)
def install():
 rr.rig=physical.fourth
 rr.before=fade
 rr.aperture=far
 rr.shell=edge
 rr.install()
