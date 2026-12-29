"""Vector actors, optical devices and environmental animation."""
from paper import *

def wink(t,seed=0):
 return max(event((t+seed)%3.28,.93,.158),event((t+seed)%5.82,5.05,.145))
def glints(v,x,y,w,h,count=15,col=R,seed=0,m=1):
 rnd=rseed(277+seed)
 for i in range(count):
  cx,cy=x+rnd.uniform(-w/2,w/2),y+rnd.uniform(-h/2,h/2)
  f=(v.t*rnd.uniform(.32,.85)+rnd.random())%1;z=sin(pi*f)**3
  sz=rnd.uniform(4,19)*z*m
  v.star(cx,cy-15*f*m,sz,col,1,10*sin(f*tau),1.33)
def trail(v,points,col=R,width=8,u=1,tail=0):
 v.trace(shape(*points),u,col,width,tail=tail)
def corners(v,x,y,w,h,col=N,z=58,th=4,a=1,lp=1):
 for i in [-1,1]:
  for j in [-1,1]:
   l=x+i*w/2;b=y+j*h/2
   v.poly([(l-i*z*lp,b),(l,b),(l,b-j*z*lp)],col,th,a)
def marks(v,x,y,w,h,c=N,size=10,a=.7):
 for i in [-1,1]:
  for j in [-1,1]:
   v.cross(x+i*w/2,y+j*h/2,size,c,a,2.4)
def vf(v,c=N,dot=R,n=None,alpha=1,focus=0,side=False):
 # Registration corners, a frame counter and a tiny exposure scale
 corners(v,960,540,1790,960,c,56,4,alpha)
 if n!=None:
  v.dot(114,105,10,dot,alpha)
  v.latin(f'{n:02d}',165,105,29,c,'monob',.11,alpha)
  v.latin('35 mm',1759,105,24,c,'mono',.08,alpha)
  v.latin('1/125',166,969,23,c,'mono',.08,alpha)
  v.latin('F 2.8',1750,969,23,c,'mono',.08,alpha)
 if focus:
  corners(v,960,540,260*focus,172*focus,c,31,3,.82*alpha);v.cross(960,540,14,c,alpha,2)
 if side:
  for j in range(-10,11):
   v.line(960+j*15,981,960+j*15,981-(17 if not j%5 else 7),c,2.5,alpha)
  v.dot(960+15*round(5*sin(v.t*1.35)),952,5.5,dot,alpha)
def cutnum(v,x,y,num,c=N):
 v.latin('%02d'%num,x,y,28,c,'mono',.12)
 v.line(x+32,y,x+129,y,c,1.7)
 for i in [0,1,2]:v.line(x+138+i*9,y+7,x+147+i*9,y-7,c,2)
def heads(v,x,y,z,col=R,angle=0,amt=1,width=7,n=3):
 for j in range(n):
  a=angle+(j-(n-1)/2)*23
  b=(.78 if j%2==0 else 1.)*amt
  v.line(*pt(x,y,z*.55,a),*pt(x,y,z*(.55+.45*b),a),col,width*amt)
def glowdisc(v,x,y,r,c,inner,n=44,rot=0,fac=.14):
 v.dot(x,y,r,c)
 for i in range(n):
  a=rot+i*360/n
  v.line(*pt(x,y,r+15,a),*pt(x,y,r+15+r*fac*(1. if i%2 else .5),a),inner,max(1.5,r*.017))
def dial(v,x,y,r,angle,c,heavy=1,count=60,arc=360,alpha=1,detail=1.):
 for i in range(count):
  a=i*arc/count+angle
  b=i%5==0
  if b or detail>0.:
   v.line(*pt(x,y,r*(.877 if b else .951),a),*pt(x,y,r,a),c,(4 if b else 2)*heavy,alpha if b else alpha*detail)
def focusring(v,x,y,r,fg=R,stroke=N,p=1):
 if r<=.1:return
 v.dot(x,y,r,stroke,.8,2.5)
 for i in range(4):v.arc(x,y,r,180*p+i*90,29,fg,7)
 v.cross(x,y,11,stroke,1,2)
def leaves(k):
 # Tangent from each corner, continuing the adjoining side to the seat.
 lam=sqrt(max(0.,181.**2-(k*cos(pi/8.))**2))-k*sin(pi/8.)
 for i in range(8):
  a=45.*i+.25*k
  xx,yy=pt(0.,0.,k,a)
  dx,dy=pt(xx,yy,lam,a-67.5)
  yield xx,yy,dx,dy
def lens(v,x,y,r,turn=0,aperture=.4,primary=N,light=C,accent=R,inner=None,core=1.,detail=1.):
 v.push(x,y,r/300,turn)
 v.dot(0,0,300,primary)
 v.dot(0,0,286,light,1,4)
 dial(v,0,0,277,-turn*1.3,light,1,100,alpha=.65+.35*detail,detail=detail)
 v.dot(0,0,237,light)
 v.dot(0,0,228,primary)
 v.dot(0,0,207,light,.65,2)
 v.dot(0,0,195,light,1,6)
 v.dot(0,0,183,primary)
 k=aperture*180
 for x0,y0,x1,y1 in leaves(k):
  v.line(x0,y0,x1,y1,light,3,.7)
 if inner!=None:v.dot(0,0,k,inner)
 else:
  v.poly([pt(0,0,k,45*i+45*aperture) for i in range(8)],accent,close=True)
  v.dot(0,0,max(0,k*.69*core),primary)
  v.star(-k*.12*core,-k*.18*core,k*.37*core,light)
 v.dot(*pt(0,0,259,-88),9,accent)
 v.end()
def camera(v,x,y,z=1,angle=0,turn=0,click=0,c=N,p=C,accent=R,strap=False,flash=False):
 v.push(x,y,z,angle)
 if strap:
  v.curve([(-320,-30),(-600,150,-520,470,-70,461),(372,453,494,205,324,-30)],c,20)
 camera_case(v,click,c,p,accent)
 v.dot(0,16,205,p)
 lens(v,0,16,193,turn,.56-.53*click,c,p,accent)
 v.end()
def camera_case(v,click=0,c=N,p=C,accent=R):
 v.sq(-224,-190,85,34,c,8)
 v.sq(-223,-211+click*13,65,28,accent,7)
 v.sq(-110,-198,75,25,c,5);v.sq(239,-198,95,25,c,7)
 fascia(v,c,p,accent,True)
def fascia(v,c=N,p=C,accent=R,dial=False):
 v.sq(0,0,648,381,p,37)
 v.sq(0,0,648,381,c,37,1,13)
 v.sq(0,40,648,249,c)
 if dial:
  for j in range(5):v.line(-138+j*14,-207,-138+j*14,-196,p,2)
 v.sq(215,-136,111,66,c,8)
 v.sq(214,-136,88,41,p,2)
 v.sq(146,-155,13,28,c,3)
 v.dot(-255,-135,20,accent);v.dot(-196,-134,12,c)
 for i in range(4):v.sq(-261+i*15,33,6,128,p,2,.58)
def ribbon(v,t,x0,y0,x1,y1,thick=52,mag=80,col=R,phase=0,lobes=1.4):
 p1=[];p2=[]
 for i in range(65):
  f=i/64;h=phase+f*tau*lobes-t*3.5
  x=lerp(x0,x1,f);y=lerp(y0,y1,f)+sin(h)*mag*(.45+.55*f)
  w=thick*(.67+.33*cos(h-.7))
  p1.append((x,y-w*.5));p2.append((x,y+w*.5))
 v.poly(p1+p2[::-1],col)
def leaf(v,x,y,sz,rot,c=N,cut=C,aspect=1):
 if sz<.05:return
 v.push(x,y,sz*.01,rot,sz*.01*aspect)
 v.curve([(-50,0),(-24,-42,25,-22,50,0),(24,23,-28,41,-50,0),()],c)
 if cut!=None:v.curve([(-51,2),(-31,-2,-14,-6,21,0),(-3,-1,-26,3,-48,8),()],cut)
 v.end()
def drift(v,t,count=18,inks=(C,N,R),seed=6,flow=1,sz=1,petal=False,avoid=()):
 rng=rseed(131+seed)
 for i in range(count):
  vel=rng.uniform(130,421)
  size=rng.uniform(26,90)*sz
  x=(rng.uniform(0,2520)+t*vel*flow)%2520-300
  y=(rng.uniform(0,1640)+t*rng.uniform(22,65)+110*sin(x/284+i))%1540-230
  angle=i*109+t*rng.uniform(33,148)
  aspect=.18+.82*abs(cos(t*2+i))
  for a,b,w,h in avoid:
   size*=S(max(abs(x-a)-w*.5,abs(y-b)-h*.5),-17,86)
  if petal:
   with v.at(x,y,1,angle):v.oval(0,0,size*.84,size*.53*aspect,inks[i%len(inks)])
  else:leaf(v,x,y,size,angle,inks[i%len(inks)],None,aspect)
def sunray(v,x,y,r,c=R,turn=0,n=12,w=8):
 for i in range(n):
  a=turn+360*i/n
  v.line(*pt(x,y,r*1.24,a),*pt(x,y,r*(1.61-.11*(i%2)),a),c,w)
def sun(v,x,y,r,c=R,face=N,turn=0,eyes=1,lips=True,light=C):
 if r<=1:return
 v.push(x,y,r/200)
 sunray(v,0,0,190,c,turn,12,12)
 v.dot(0,0,200,c)
 if face!=None:
  for side in [-1,1]:
   f=eyes if side==1 else (1 if eyes<=1 else 0)
   if f<.3:v.curve([(side*81-22,-9),(side*81,-39,side*81+22,-9)],face,10)
   else:
    v.oval(side*74,-16,21,42*f,face)
    v.dot(side*74+3,-25,4,light)
   for j in range(3):
    a=side*115-17+j*16;v.line(a+5,17,a-5,34,light,5,.91)
  if lips:v.curve([(-29,23),(-22,56,22,56,29,23)],face,9)
 v.end()
def cloud(v,x,y,w,c=C,shadow=None,a=1):
 if w<1:return
 with v.at(x,y,w/500):
  shape1=shape([ ] if False else (-198,66),(-271,66,-266,-35,-196,-43),(-184,-118,-94,-129,-53,-100),(-1,-214,162,-175,163,-58),(270,-70,282,65,196,66),())
  if shadow:
   with v.at(8,18):v.path(shape1,shadow,0,a)
  v.path(shape1,c,0,a)
def clouds(v,t,c=C,speed=28,profile=0,seed=0):
 rng=rseed(18+seed)
 for x,y,z in [(146,267,379),(1228,91,279),(1815,355,523),(900,362,190),(561,112,160)]:
  x=(x+speed*t*(.8+z/940))%2600-320
  cloud(v,x,y+profile,z,c)
def gull(v,x,y,z,t,c,rot=0):
 if z<=0:return
 u=sin(t*4.3)*28+12
 with v.at(x,y,z/120,rot):
  v.curve([(-65,-u*.69),(-40,-u-6,-15,-u,0,0),(13,-u,32,-u-6,67,-u*.66)],c,5)
  v.curve([(-66,-u*.69),(-36,-u*.64,-13,-u*.78,0,8),(17,-u*.7,49,-u*.67,66,-u*.66),(29,-u-7,15,-u,0,-2),(-18,-u,-29,-u-6,-66,-u*.69)],c)
def flock(v,t,x=0,y=0,z=1,c=N,vel=140):
 for i,(f,g,h) in enumerate([(0,0,110),(-139,-69,66),(-284,19,48),(-79,57,39)]):
  gull(v,x+f*z+t*vel,y+z*g+27*sin(t*1.7+i),z*h,t+i,c,6*sin(t+i))
def sea(v,y,c=U,light=C,dark=N,t=None,depth=901,waves=60,glow=None,seed=86,speed=63,alpha=1):
 if t is None:t=v.t
 v.box(-100,y,2120,depth,c,a=alpha)
 rng=rseed(seed)
 for i in range(waves):
  f=rng.random()**1.6
  yy=y+11+f*depth
  x=(rng.random()*2440+t*speed*(.45+f))%2440-243
  w=rng.uniform(12,130)*(1+f)*(.62+.42*sin(2*t+i*11))
  ink=dark if i%5==0 else light
  if 1<yy<1300:v.bar(x,yy,w,0,ink,2+f*6,.53 if i%3==0 else .9)
 if glow!=None:
  for j in range(40):
   f=rng.random()**1.65
   x=glow+rng.uniform(-1,1)*(120+f*215)
   yy=y+9+f*depth
   k=.54+.46*sin(t*2.9+j*1.8)
   v.bar(x,yy,(31+f*149)*k,0,light,3+f*7,.84)
   if j%7==0:v.star(x,yy,18*k,light,1,0,1.4)
def wave(v,t,y,amp,period,c,ph=0,speed=115,d=1500,tilt=0,w=0):
 points=[(x,y+tilt*(x-960)+amp*sin((x+t*speed)*tau/period+ph)+.23*amp*sin((x-t*speed)*tau/(period*.58)+1.6)) for x in range(-400,2351,22)]
 if w:v.poly(points,c,w)
 else:v.poly([*points,(2350,d),(-400,d)],c)
def boat(v,x,y,z=1,c=C,d=N,flag=R):
 with v.at(x,y,z):
  v.poly([(-85,-32),(-66,0),(67,0),(98,-32)],c)
  v.box(-52,-58,114,25,c);v.box(-21,-79,58,20,c)
  v.box(-34,-93,15,34,flag);v.box(-34,-93,15,8,d)
  v.line(17,-77,17,-117,d,4);v.poly([(15,-114),(-9,-110),(15,-102)],flag)
  for j in range(6):v.sq(-39+j*17,-45,11,13,d,1)
  v.line(-75,-15,77,-15,flag,5)
def coast(v,x,y,z=1,c=N,light=C,hot=R):
 with v.at(x,y,z):
  v.poly([(-92,15),(-58,-19),(-2,-24),(96,0),(280,3),(304,10)],c)
  v.poly([(-33,-12),(-22,-156),(21,-156),(33,-12)],light)
  v.poly([(10,-132),(21,-132),(33,-12),(18,-12)],c)
  v.poly([(-29,-61),(-27,-96),(26,-96),(28,-61)],hot)
  v.box(-23,-192,46,39,c);v.sq(-2,-173,25,25,light)
  v.poly([(-32,-194),(0,-223),(32,-194)],hot);v.box(-38,-160,76,6,c)
  v.line(0,-220,0,-237,c,4);v.dot(0,-237,5,hot)
  v.box(-7,-41,12,20,c)
def town(v,t,base=970,speed=46,seed=10,far=False,night=False,hshift=0,light=None,roof=None):
 rng=rseed(seed)
 if light is None:light=U if night else C
 if roof is None:roof=D if night else R
 ink=D if night else N
 skyline=P if night else ink
 scale=.6 if far else 1
 points=[];x=-270
 while x<2580:
  w=rng.randint(66,120)*scale
  h=rng.uniform(49,162)*scale
  pts=(x,w,h,rng.uniform(24,62)*scale,rng.random(),rng.randint(1,4))
  points.append(pts);x+=w-2
 for i,(x,w,h,r,g,d) in enumerate(points):
  xx=(x+t*speed)%2770-370
  if xx>2090:continue
  yy=base-h+sin(xx/440)*53+xx*hshift
  ic=light if i%4 else (J if not night else U)
  rc=roof if i%3 else ink
  if far:
   ic,rc=(L,J) if not night else (N,U)
  v.box(xx,yy,w+1,570,ic)
  if d==2:v.box(xx+w*.72,yy-r*.88,w*.11,r,rc)
  v.poly([(xx-4,yy+3),(xx+w*g,yy-r),(xx+w+5,yy+3)],rc)
  if not far:
   for j in range(d):
    for k in range(2):
     v.box(xx+w*(.23+k*.4),yy+14+32*j,w*.13,18,skyline if not night or (j*k+i)%3 else D)
   v.box(xx+w*.86,yy+3,.16*w,460,ink,.0,.2)
def laundry(v,t,base=157,x=0,col=N,cloths=(C,C,R,C,N),size=1):
 with v.at(x,base,size):
  v.curve([(-200,0),(900,380,2170,-70)],col,5)
  for i,ch in enumerate(cloths):
   xx=118+i*405
   yy=173-(xx-910)**2/3300
   with v.at(xx,yy,1,0.031*(884-xx)+2*sin(2*t+i)):
    h=(350 if i%2 else 470);w=(190 if i%2 else 362)
    s=sin(t*2.9+i*.8);dx=98+67*s
    v.curve([(-w*.5,0),(w*.5,0),(w*.5-22,102,w*.5+dx,h*.5,w*.5+dx,h),(dx-69,h-68*s,dx-w*.5,h+9),(dx-w*.5-36,h*.62,-w*.5-26,100,-w*.5,0),()],ch)
    for sign in [-1,1]:v.sq(w*.41*sign,3,15,46,R if ch!=R else N,3)
    v.curve([(-w*.42,11),(-w*.37,140,dx-w*.4,160,dx-w*.35,h*.9)],col,6,.15)
def shiba(v,x,y,s=1,rot=0,call=0):
 with v.at(x,y,s,rot):
  v.curve([(-166,165),(-141,70,-163,-6,-150,-169),(-146,-244,-75,-196,-41,-128),(12,-140,40,-134,60,-129),(140,-205,164,-234,163,-141),(164,-80,143,-49,165,5),(180,84,114,127,157,186),()],R)
  for j in (-1,1):
   v.poly([(j*86,-126),(j*136,-172),(j*135,-88)],C)
  v.curve([(-167,60),(-139,9,-83,-35,-26,12),(0,-1,28,-4,47,10),(96,-32,148,11,160,56),(126,91,80,112,107,205),(-112,205),(-83,134,-139,105,-167,60),()],C)
  for k in (-1,1):
   v.oval(k*72,-69,29,15,C);v.oval(k*76,-31,20,26,N)
   v.dot(k*76-2,-37,3,C)
  v.curve([(-22,6),(-21,-6,24,-6,24,5),(10,31,-8,31,-22,6),()],N)
  if call>.08:
   v.oval(1,46+31*call,73,32+69*call,N)
   v.oval(3,61+34*call,42,14+32*call,F)
  else:v.curve([(-35,35),(-28,53,-3,44,0,29),(8,48,27,53,38,34)],N,7)
  v.curve([(-154,142),(-74,179,85,176,151,139)],N,20)
  v.dot(0,181,18,P)
def kitty(v,x,y,s=1,hue=N,light=C,hot=R,tilt=0,face='open',paw=0,tail=True,look=0,bob=0,acting=None):
 # Tail, ribbon and paws have independent pivot points. Ears follow the head.
 t=v.t
 with v.at(x,y,s):
  if tail:
   w=26*sin(3*t)
   for ink,th in [(hue,70),(light,53)]:
    v.curve([(78,171),(254,219,160,73,218+w,-34)],ink,th)
   v.curve([(198+w*.37,26),(200+w*.53,-5,218+w,-34)],hue,69)
  v.curve([(-99,19),(-142,146,-138,187,-112,218),(118,218),(142,164,133,105,95,41),()],light)
  v.curve([(-96,33),(-142,128,-137,196,-112,216),(107,216),(140,196,127,120,98,54)],hue,9)
  for i in (-1,1):
   with v.at(i*56,170-68*paw*(1 if i==-1 else 0),1,i*(2+3*sin(t*3))):
    v.sq(0,-15,74,121,light,37)
    v.curve([(-37,-45),(-38,9),(-40,52,-3,50,11,46),(35,44,38,30,37,-18)],hue,8)
    for j in (-1,1):v.line(j*12,39,j*13,26,hue,4)
  with v.at(0,8+bob,1,tilt):
   if acting is not None:
    from curiosity import kitten_head
    kitten_head(v,hot,light,hue,acting)
    return
   v.curve([(-95,40),(-57,81,74,72,92,43)],hot,35)
   with v.at(80,56,1,12*sin(t*4)):
    v.poly([(0,0),(113,-20),(153,8),(92,15)],hot)
    v.poly([(0,0),(64,24),(84,66),(43,46)],hot)
    v.dot(0,0,20,hot)
   facepath=shape((-140,-73),(-153,-172,-169,-222,-66,-147),(-30,-156,36,-156,66,-147),(134,-216,167,-220,146,-74),(183,41,95,51,0,51),(-82,51,-183,42,-140,-73),())
   v.path(facepath,light);v.path(facepath,hue,9)
   v.curve([(-131,-110),(-134,-159,-143,-185,-86,-142),()],hue)
   v.curve([(88,-142),(139,-193,139,-146,130,-106),()],F)
   eye=wink(t,.2)
   for i in [-1,1]:
    ex=i*67+look
    if face=='sleep' or face=='laugh' or eye>.6:
     v.curve([(ex-20,-44),(ex,-44+(-30 if face=='laugh' else 20),ex+20,-44)],hue,7)
    else:
     v.oval(ex,-48,18,27*(1-eye),hue);v.dot(ex+3,-54,3.6,light)
    for j in range(2):v.line(i*109,-21+j*15,i*175,-34+j*28,hue,4)
    v.oval(i*83,-13,29,12,F)
   v.oval(look,-24,15,10,hue)
   if face=='laugh':
    v.oval(0,3,33,36,hot);v.oval(0,3,33,36,hue,4)
   v.curve([(-23+look,-11),(-19+look,3,-4+look,0,look,-15),(5+look,0,20+look,3,24+look,-11)],hue,5)
from gait import walk as walkingcat
def guidewalk(v,x,y,z,t,c=N,hot=R,outline=False):
 # The pads travel linearly backwards through stance. On recovery the
 # first derivative of each foot trajectory joins the planted phase.
 q=t*tau; bob=5.3*cos(2*q+.36)
 with v.at(x,y,z):
  v.curve([(-91,-84+bob),(-208,-87,-169-12*sin(q),-212,-231,-186+17*sin(q+.41))],c,24)
  for i in [0,1]:
   for j in [-1,1]:
    f=(t+i*.5+.62*(j==1)+.05)%1
    stance=.57
    u=sat((f-stance)/(1-stance))
    hip=j*73
    lift=sin(pi*u)**1.48
    fx=hip+232*(stance*.5-f+sc(u))
    fy=-11-31*lift
    knee=lerp(hip,fx,.52)+(7+23*lift)*(1 if j<0 else -1)
    ky=-50-11*lift
    col=c if i else mix(c,hot,.16)
    v.curve([(hip,-82+bob),(knee,ky),(fx,fy),(fx+13,fy+3*lift)],col,21.4)
    v.oval(fx+9,fy+lift,34,22,col)
  v.oval(0,-81+bob,238,93,c)
  with v.at(97,-127+bob*.75,1,-5+3*cos(q)):
   v.poly([(-52,-7),(-49,-67),(-6,-23),(45,-64),(48,-6)],c)
   v.oval(2,0,114,92,c)
   eye=C if c!=C else N
   if wink(v.t,.67)>.51:v.curve([(16,1),(23,-4,31,1)],eye,4)
   else:v.dot(24,0,6,eye)
   v.dot(55,7,6,hot)
   v.line(-39,40,34,35,hot,13)
   v.poly([(-33,39),(-115,18+10*sin(2*q)),(-94,0)],hot)
   v.poly([(-33,39),(-107,47+9*sin(2*q)),(-99,30)],hot)
