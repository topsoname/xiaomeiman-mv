"""One line of sight across dusk. The close-up briefly simplifies into
a printed portrait. The far view receives light from the same direction."""
from harbor6_prism import *
A=126.186
B=128.466
def sky(v,t):
 if t<ev.BEGIN:
  v.all(day.sky(t))
 else:ev.colours(v,t,3)
 k=S(t,126.317,127.572)*(1.-S(t,127.641,128.342))
 if k>.0:
  gradient(v,1053.-21.j,812.+1082.j,
   [tint(0xff4962a8,k*.357),tint(0xffa173a3,k*.173),tint(0xffffd296,k*.26)],[.0,.457,1.])
def disc(t):
 x,y,r=s.moonplace(t-s.START)
 u=S(t,126.985,128.113)**1.69
 w=S(t,127.012,128.087)**1.72
 k=S(t,127.021,128.122)**1.57
 balance=S(t,126.388,127.212)
 z=complex(lerp(1261.-63.*balance,x,u),lerp(559.-11.*balance,y,w)-17.*sin(pi*w)**2)
 return z,lerp(479.+65.*res(t,day.ZERO,s.START),r,k)
def orb(v,t):
 z,r=disc(t)
 k=S(t,127.387,127.869)*(1.-S(t,127.963,128.385))
 if k>.0:
  pool(v,*xy(z),r*1.946,r*1.934,0xffffc29e,k*.158)
  pool(v,*xy(z),r*1.278,r*1.275,C,k*.204)
 v.dot(*xy(z),r,C)
 fill=S(t,127.231,127.572)
 open_=S(t,127.383,128.242)
 if fill>.0:
  v.dot(*xy(z),r*(1.039+.051*open_),C,.37*fill,2.)
  v.dot(*xy(z),r*(1.07+.21*open_),C,.21*open_,2.)
 return z,r
def near(v,t):
 a=1.-S(t,127.361,127.852)
 if a<=.001:return
 z,r=disc(t)
 base=479.+65.*res(t,day.ZERO,s.START)
 scale=r/base
 with window(v,469.,-16.,a):
  with v.at(*xy(z),scale):
   v.c.translate(-1261.,-559.)
   fit=S(t,126.388,127.212)
   with v.at(1261.+71.*fit,559.+18.*fit,1.-.105*fit):
    v.c.translate(-1261.,-559.)
    day.tenderness(v,t)
    shine=S(t,126.267,127.322)*(1.-S(t,127.576,127.794))
    if shine>.0:
     pin0=oldpin(t)
     gradient(v,981.-37.j,1571.+927.j,[tint(L,.217*shine),tint(0xff8286bf,.043*shine),
       tint(0xff253f81,.106*shine)],[.0,.422,1.],sk.BlendMode.kSrcATop)
     aura(v,pin0-52.-56.j,112.,0xffffc07d,.261*shine)
     aura(v,pin0-23.-17.j,43.,C,.203*event(t,126.773,.832))
    silhouette=S(t,127.274,127.796)
    if silhouette>.0:
     gradient(v,914.+186.j,1352.+1046.j,
        [tint(0xff724965,silhouette*.231),tint(0xff293353,silhouette*.319)],mode=sk.BlendMode.kSrcATop)
   m=S(t,126.681,127.201)
   if m>.0:
    width=base+lerp(101.,-4.,m)
    soft=lerp(171.,11.,m)
    mask=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
    mask.setShader(sk.GradientShader.MakeRadial((1261.,559.),width,
     [tint(C,1.-m*q) for q in (.0,.0,.084,.532,.926,1.)],
     [0.]+[1.-soft/width*p for p in (1.,.74,.455,.178,.0)]))
    v.c.drawPaint(mask)
   if .0<m<1.:
    rim=sin(pi*m)**.69
    v.arc(1261.,559.,base+1.,-63.,175.,C,1.+2.*rim,.7*rim)
def far(v,t,u,pan):
 a=S(t,127.919,128.047)
 if a<.001:return
 progress=1.-S(t,127.918,128.39)
 k=1.+.028*progress
 with window(v,820.,123.,a):
  moon,r=disc(t)
  # Keep the pale disc clear even of the legacy art's faint alpha dust.
  v.disc(*xy(moon),r+3.,True)
  with v.at(1396.+56.*progress,1096.,k):
   v.c.translate(-1396.,-1096.)
   h.lookout(v,u,pan)
   dark=1.-S(t,127.956,128.329)
   if dark>.0:
    gradient(v,914.+186.j,1352.+1046.j,
      [tint(0xff304472,dark*.986),tint(0xff283864,dark*.998)],mode=sk.BlendMode.kSrcATop)
def conceal(v,t):
 # Hold the rightmost rocks and stars behind the incoming shoulder.
 if t>=128.159:return
 gradient(v,663.+447.j,1175.+447.j,[0xffffffff,tint(C,.185+.815*S(t,127.956,128.159))],
           mode=sk.BlendMode.kDstIn)
def sea(v,t,u,pan,z,r):
 strength=S(t,127.737,128.187)
 if strength<=.0:return
 h0=611.-6.5*pan+238.*(1.-S(t,127.718,128.168))
 with fade(v,strength):
  with v.at():
   if t<128.106:v.disc(*xy(z),r-.45,True)
   h.lastboat(v,u,z.real,h0)
  blush=S(t,127.611,127.887)*(1.-S(t,127.941,128.301))
  if blush>.0:
   with v.at():
    v.clip(.0,h0,1920.,1080.-h0)
    pool(v,z.real,h0,499.,397.,0xffffb78b,.286*blush)
  conceal(v,t)
def cross(v,old):
 t=v.t;u=t-s.START
 q=s.Exposure(t)
 pan=ease(u/3.213)
 sky(v,t)
 star=S(t,127.622,128.123)
 if star>.001:
  with fade(v,star):
   h.stars(v,u,107,412,avoid=((110,160,812,549),(1054,180,1809,608)))
   conceal(v,t)
 z,r=orb(v,t)
 sea(v,t,u,pan,z,r)
 g=1.-S(t,127.291,127.781)
 if g>.001:
  with fade(v,g):day.lights(v,t)
 near(v,t)
 words=1.-S(t,127.357,127.751)
 if words>.001:
  with fade(v,words):day.labels(v,t)
 level=S(t,128.013,128.27)
 if level>.001:
  with fade(v,level):
   with v.at(.0,921.):h.rail(v,q.x0,pan,.0)
 far(v,t,u,pan)
 h.words(v,u)
 if level>.001:
  with fade(v,level):s.beaker(v,q)
def shuttered(t):
 if 127.067<=t<127.856:return (5 if t<127.389 or t>=127.746 else 7,.182)
 if 126.728<=t<127.067 or 127.856<=t<128.244:return (3,.166)
def install():mount('album',A,B,cross,shuttered)
