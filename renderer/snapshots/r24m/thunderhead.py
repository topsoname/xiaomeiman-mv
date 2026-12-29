"""A small puff spots the sun, draws itself up and steals the light.
The sun stays in its place. The foreground cloud owns both actions."""
from paper import *
from indicate import xy,turn,keys
from acting_curves import Curve as K
from curiosity import close
from cottoncloud import CLOUD
# The base dips more on the left than on the right. As the ear comes up to
# meet us it must settle back to the ruler-straight edge of the rain hat.
MASS=np.array([a for l in (
 (-315.,6.),(-315.,-45.,-273.,-90.,-222.,-88.),
 (-205.,-195.,-114.,-215.,-56.,-166.),
 (-5.,-251.,149.,-216.,164.,-125.),
 (228.,-164.,282.,-119.,270.,-60.),
 (346.,-45.,331.,63.,263.,73.),
 (245.,102.,208.,112.,163.,86.),
 (135.,110.,79.,117.,36.,93.),
 (-15.,117.,-104.,115.,-147.,87.),
 (-195.,113.,-246.,98.,-264.,69.),
 (-295.,65.,-315.,35.,-315.,6.)) for a in l]).reshape(-1,2)
def body(t):
 if t>=33.04:return CLOUD
 # Pressure starts at the crest, passes to the sides, then rolls back.
 V=MASS.copy()
 for j,i in enumerate((7,4,10,1,13)):
  delay=(.0,.043,.067,.102,.129)[j]
  d=t-delay
  amp=event(d,30.051,.326)+1.56*event(d,31.156,.346)+1.83*event(d,31.567,.288)
  ret=event(d,30.322,.32)+event(d,31.409,.173)+1.06*event(d,31.805,.297)
  lean=3.7*sin(6.13*t-1.41*j)+7.*amp-4.*ret
  outarm=(0.,-.44,.72,-1.,1.)[j]
  dy=(-1.4,-1.,-.57,-.21,.12)[j]
  V[i:i+2,0]+=lean*outarm
  V[i:i+2,1]+=lean*dy
  V[i-1,0]+=lean*outarm*.59
  V[i-1,1]+=lean*dy*.31
  V[i+2,0]+=lean*outarm*.72
  V[i+2,1]+=lean*dy*.58
 V[-1]=V[0]
 V[-2,0]=V[0,0]
 # Do not displace the patch directly over the disk.
 for n,j in enumerate((16,25)):
  V[j:j+2,1]+=4.6*sin(t*8.+1.7*n)*S(t,30.061,31.7)
 return lerp(V,CLOUD,S(t,32.456,33.04))

def shade(t):
 # Darkening slightly as the red disk is blotted out under the cloud.
 return mix(U,N,.262*S(t,30.128,31.758)*(1.-S(t,32.542,33.183)))
def gilt(v,t,path):
 q=S(t,31.287,31.678)*(1.-S(t,31.909,32.304))
 if q<.001:return
 # A tiny patch of sunrise travels along the belly and into the spark.
 arc=body(t)[15:28].copy()
 flash=event(t,31.59,.317)
 mu=59.+62.*q+92.*flash
 w=np.exp(-((arc[1:-1,0]-12.)/mu)**2)
 arc[1:-1,1]+=(7.+9.5*flash)*q*w
 v.path(shape(tuple(arc[0]),*[tuple(a) for a in arc[1:].reshape(-1,6)],(0.,42.),()),P,0,S(q,.0,.43))
SUN=1306.+467.j
RADIUS=175.
X=K(29.45,2214.,29.681,1905.,29.896,1658.,30.024,1658.,
    30.34,1381.,30.559,1316.,30.788,1324.,31.01,1321.,
    31.328,1277.,31.546,1312.,31.747,1307.,31.968,1288.,
    32.203,1296.,32.36,1281.,32.579,1319.,32.789,1116.,32.913,869.,33.17,546.)
# Track the bottom edge where it passes the centre of the painted disk.
COVER=K(29.43,414.,29.916,308.,30.032,308.,30.397,365.,30.693,391.,
        30.882,403.,31.002,406.,31.138,438.,31.334,564.,31.553,578.,
        31.706,687.,31.858,681.,32.147,681.,32.395,686.,32.578,679.)
SIZE=K(29.41,.55,29.927,.613,30.03,.563,30.323,.835,30.541,.798,30.705,.921,
       30.977,.803,31.11,.99,31.303,1.434,31.497,1.299,31.558,1.326,
       31.743,1.613,31.904,1.536,32.188,1.558,32.409,1.531,32.588,1.582)
STRETCH=K(29.39,1.,29.82,1.105,29.997,.985,30.153,1.091,30.36,.931,
       30.582,1.019,30.814,1.132,31.,1.19,31.156,1.009,
       31.309,1.091,31.488,.964,31.574,.953,31.671,.956,31.74,1.054,
       31.984,1.,32.338,1.,32.548,1.026,32.827,1.)
ROT=K(29.45,-8.,29.798,-11.,30.019,-4.5,30.274,-9.3,30.452,-7.5,30.664,-3.1,
      30.99,4.5,31.231,-5.4,31.343,-6.28,31.582,-1.9,
      31.738,4.2,31.951,2.1,32.28,-1.23,32.559,4.7,32.831,-8.7,33.123,-1.6)
def scene(t,after):
 x=X(t)
 a=ROT(t)
 thin=STRETCH(t)
 k=SIZE(t)*thin
 h=SIZE(t)/thin
 r=radians(a)
 y=COVER(t)-97.*h/cos(r)-(SUN.real-x)*sin(r)/cos(r)
 if t>=32.488:
  m=S(t,32.488,33.048)
  blend=lerp(np.array([x,y,k,a,h]),after,m)
  blend[1]=lerp(y,after[1],S(t,32.543,33.048))
  return blend
 return np.array([x,y,k,a,h])
def solar(t):
 u=t-26.602
 q=S(t,29.102,29.917)
 r=278.*(1.+.027*sin(4.*u))+1290.*(1.-arrive(u,0.,.578))
 x=1319.+39.*S(u,0.,2.741)
 return lerp(x,SUN.real,q),lerp(449.,SUN.imag,q),lerp(r,RADIUS,q),13.*u

@lru_cache(None)
def stroke(solar):
 # Six tangent pieces, clockwise from the top. A circle of radius r travels
 # along the closing lid. Its normal, not a vertical offset, defines the ink.
 width,depth,edge,r,half=(22.,17.,3.,5.,10.25) if solar else (16.,10.,1.,3.8,10.5)
 bend=atan2(2.*depth,width)
 out=[]
 for offset,start,stop in ((1,0,1),(-1,1,-1),(1,-1,0)):
  t=np.linspace(start,stop,18*abs(stop-start),endpoint=False)
  nx=2.*depth*t
  f=offset*r/(width*width+nx*nx)**.5
  out.extend(zip(width*t+nx*f,edge-depth*(1.-t*t)-width*f))
  if stop:
   a=np.linspace(stop*bend-pi*.5*stop,stop*bend+pi-stop*pi*.5,12,endpoint=False)
   out.extend(zip(stop*width+r*np.cos(a),edge+r*np.sin(a)))
 rad=np.arange(len(out))*(tau/len(out))
 return np.stack([np.sin(rad)*half,-np.cos(rad)],axis=1),np.array(out)
def lid(v,cx,cy,amount,height,solar=False,a=1.):
 q=S(amount,.21,.967)
 c=N if solar else C
 cut=height*(1.-.88*amount)
 if q<1.e-7:v.oval(cx,cy,20.5 if solar else 21.,cut,c,a)
 else:
  oval,arch=stroke(solar)
  points=lerp(oval*(1.,.5*cut),arch,q)+(cx,cy)
  v.poly(points,c,0.,a,True)
 if solar and amount<.616:
  dot=1.-S(amount,.091,.615)
  v.oval(cx+3.-1.*q,cy-.24*cut-5.*q,3.8*dot,4.2*dot,C,a*dot)

def whistle(v,smile,x,y,solar=False,squeeze=0.,w=36.,a=1.):
 # Gather both ends of the smile into the *same* ink dot. It opens into
 # the small breath. No cross-dissolve or second mark at either corner.
 ink=N if solar else C
 r=9. if solar else 7.21
 if smile<=.351:
  q=1.-S(smile,.0,.351)
  width,height=(23.+21.*squeeze,28.-15.*squeeze) if solar else (16.,15.)
  v.oval(x,y,lerp(r,width,q),lerp(r,height,q),ink,a)
  return
 k=S(smile,.351,1.)
 if k<.0001:
  v.dot(x,y,r*.5,ink,a)
  return
 with v.at(x,y):
  if solar:v.curve([(-29*k,-16*k),(-22*k,17*k,22*k,17*k,29*k,-16*k)],ink,r,a)
  else:v.curve([(-w*k,-16*k),(-w*.64*k,5*k,w*.53*k,11*k,w*k,-19*k)],ink,r,a)

def red(v,t):
 if t>=32.611:return
 x,y,r,a=solar(t)
 u=t-26.602
 glance=S(t,29.689,29.86)
 turnin=S(t,30.097,30.424)
 shade=S(t,29.267,29.681)
 squeeze=S(t,30.511,31.077)
 # The two upper rays fold in a little before the eyelids close.
 with v.at(x,y,r/200.):
  rot=lerp(a,30.,glance)
  for j in range(12):
   z=turn(rot+30.*j)
   low=(.5+.5*z.imag)
   wait=.414*low
   touch=S(t,30.931+wait,31.176+wait)
   if j==2:touch=S(t,31.491,31.64)
   fall=event(t,30.096+.117*low,.371)
   start=229.+12.*S(t,29.405,29.873)-45.*touch-9.*fall
   end=start+(39.+8.*sin(6.*t+1.5*j)+15.21*fall)*(1.-touch)
   if touch<.999:v.line(*xy(start*z),*xy(end*z),mix(R,P,shade),12.*(1.-touch)**.52,1.)
  v.dot(0.,0.,200.,R)
  peek=glance-turnin
  blink=close(t,30.006,.056,.042,.116)
  blink+=close(t,30.836,.073,.32,.12)
  breath=S(t,30.041,30.286)*(1.-S(t,30.521,30.858))
  dx=32.*peek-2.*turnin
  dy=-21.*glance+11.*turnin+36.*squeeze
  with v.at(dx,dy,1.,lerp(2.*sin(u*3),-7.,glance)+7.*turnin):
   for j in (-1,1):
    cx=j*74.
    cy=-16.+7.*blink
    lid(v,cx,cy,blink,41.+9.*breath,True)
    for h0 in (-1,0,1):
     b=j*116.+h0*16.
     v.line(b+4.,18.-8.*blink,b-6.,34.-8.*blink,C,5.,.91)
   h=1.-S(t,30.051,30.206)
   whistle(v,h,0.,39.,True,squeeze)
def eyes(v,t):
 a=1.-S(t,32.642,33.122)
 if a<=.0001:return
 aim=S(t,29.721,30.246)
 full=S(t,31.061,31.306)
 note=event(t,31.107,.392)
 bounce=event(t,31.611,.354)
 down=S(t,32.095,32.272)
 left=S(t,32.295,32.573)
 grin=S(t,30.193,30.526)
 flex=event(t,30.435,.682)
 pride=S(t,31.498,31.829)
 z=lerp(1.027,1.,S(t,30.161,31.376))
 x=-20.+20.*aim-10.*event(t,31.237,.48)-21.*left
 y=19.+12.*aim-16.*flex-19.*full+20.*down+7.*bounce
 with v.at(x,y,z,-1.6*sin(3.7*t)):
  for j in (-1.,1.):
   # One glance at the sun, then down out of shot.
   k=close(t,30.481+.021*j,.088,.341,.129)
   k+=close(t,31.609+.047*j,.074,.09,.113)*(.06 if j<0. else 1.)
   k+=S(t,32.61,32.807)
   h=1.-min(1.,k)
   cy=-68.+13.*down-8.*note
   cx=89.*j+14.*aim-14.-10.*left
   brow=-j*(11.+13.*grin+6.*note+5.*bounce-18.*left)
   v.bar(j*91.,cy-38.+4.*j*(1.-grin)-12.*flex-10.*down,62.+9.*pride,brow,C,10.49,a)
   lid(v,cx,cy,1.-h,32.,False,a)
  smile=1.-S(t,30.492,30.641)+S(t,30.946,31.246)
  w=36.+7.*pride-11.*down
  whistle(v,smile,-9.+9.*aim-13.*left,-24.+6.*down,w=w,a=a)
def spark(v,t):
 if not 31.556<t<32.56:return
 k=S(t,31.579,31.743)*(1.-S(t,32.32,32.53))
 if k<.0001:return
 bounce=event(t,31.683,.251)
 with v.at(1.,88.,k*(.78+.095*bounce),-2.7+2.9*sin(5.*t),k*(.677+.227*bounce)):
  v.poly([(11,-24),(-55,105),(8,90),(-39,211),(103,72),(37,76),(87,-25)],P)
  for j in (-1,1):
   for i in (0,1):
    dt=t-31.688-(.032 if j==1 else .0)-i*.037
    ply=S(dt,.01,.227)
    if dt>.01 and dt<.235:
     p=16.+j*(116.+84.*ply-i*27.)+(99.+51.*ply+73.*i)*1j
     v.bar(*xy(p),4.+24.*(1.-ply),(14.+i*37.)*j,P,9.2*(1.-ply),S(dt,.01,.055))
