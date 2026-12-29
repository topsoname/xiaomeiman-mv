"""A paper shaft becomes a thread. Trace by distance, hold a single open
knot for the syllable, then lower its two sides onto the incoming swell."""
from paper import *
from voyage_whale import pathxy,bez
from indicate import keys,turn,xy
from skyport import window,change
import sugarloft as loft,cottoncloud as cotton
def bend(t,fall=1.,pos=1401+906j,k=.89,ang=-9.):
 origin=np.array([0j,79-39j,119-95j,113-151j,107-205j,58-235j,-235j])
 joy=np.array([0j,88-53j,137-122j,124-167j,110-229j,45-242j,-171j])
 right=lerp(origin,joy,fall)
 loop=pos+np.r_[right,-np.conj(right[-2::-1])]*k*turn(ang)
 return loop
def path(pts):
 return shape(xy(pts[0]),*[tuple(i for q in pts[j:j+3]for i in xy(q))for j in range(1,len(pts),3)])
def complete(t,root,fall=1.,cx=1401,cy=915,k=.89):
 loop=bend(t,fall,pos=complex(cx,cy),k=k)
 A=[root,root+16+268j,645+688j,891+741j,1137+794j,
      loop[0]-(loop[1]-loop[0])*1.98]
 B=[loop[-1]+(loop[-1]-loop[-2])*1.47,1648+872j,1737+768j]
 return np.r_[A,loop,B]

def flown(t):
 return keys(t,((39.401,.0,0.),(39.671,.132,.781),
     (40.083,.418,.682),(40.585,.777,.615),(40.897,.963,.42),(41.083,1.,0.)))

def string(t,w,slip):
 draw=S(t,39.125,39.327)
 if slip:
  up,pos=slip
  origin,axis,grip=loft.candy(t)
  root=grip+(30.71-151.5j)*axis+pos-origin+up
  point=grip+(-12.16+60j)*axis+up
 else:
  up,pos=0j,0j
  root=point=axis=0j
 trans=S(t,39.162,39.523)
 a=lerp(root,complex(*w.skin(-260.,.519))+up,trans)
 c=complete(t,a,S(t,40.657,41.083))
 c[:4]=lerp(np.linspace(root,point,4),c[:4],trans)
 path1=path(c[:4])
 path2=path(c[3:])
 pm=sk.PathMeasure(path2,False,8.)
 p=flown(t)
 start=pm.getLength()*p
 tip=complex(*pm.getPosTan(start)[0])if p>0. else c[3]
 segment=sk.Path()
 if p>.0:
  pm.getSegment(0.,start,segment,True)
 return c,path1,segment,tip,(draw,axis)
def water(t,x,shift=0):
 h=847+77*change(t)
 amp=35+28*change(t)
 return h+amp*np.sin((x+(t-41.773)*334.)*tau/1025.)+.23*amp*np.sin((x-(t-41.773)*334.)*tau/(1025.*.58)+1.6)+shift
def ramp(u,a,b):
 h=np.clip((u-a)/(b-a),0.,1.)
 return h*h*(3.-2.*h)
def chart(piece,n=91):
 t=np.linspace(0.,1.,n)
 return np.r_[tuple(bez(*piece[i:i+4],t)for i in range(0,len(piece)-2,3))]
def flow(pts,t):
 size=1.-S(t,41.684,42.114)
 smooth=S(t,41.79,42.143)
 a=pts[6]
 p=pts.copy()
 p[5]=lerp(p[5],a-191.+17.j,smooth)
 p[-3]=lerp(p[-3],a+143.-13.j,smooth)
 p[-2]+=171.*S(t,41.781,42.374)
 p[-1]+=(238.+64.j)*S(t,41.696,42.37)
 A=chart(p[:7])
 B=chart(p[-4:])
 s=np.linspace(0.,1.,len(A))
 h=ramp(t,41.403+.341*s,42.176+.136*s)
 goal=np.linspace(-367.,1431.,len(A))
 x=lerp(A.real,goal,h)
 y=lerp(A.imag,water(t,x),h)
 x1=lerp(B.real,np.linspace(1431.,2010.,len(B)),h[-1])
 y1=lerp(B.imag,water(t,x1),h[-1])
 foot=x[-1]+1j*y[-1]
 heart=(chart(pts[6:19],36)-a)*size+foot
 return np.r_[x+1j*y,heart,x1+1j*y1],foot

def tow(v,t,w,slip):
 if t>42.55:return
 c,line,seg,tip,(g,axis)=string(t,w,slip)
 width=lerp(22.7*abs(axis),8.35,g)
 alpha=1.-S(t,42.203,42.54)
 if t>41.365:
  q,foot=flow(c,t)
  line=pathxy(np.stack((q.real,q.imag),1))
  tip=q[-1]
  seg=sk.Path()
 if g<1.:
  v.path(line,mix(N,R,g),width)
  v.path(line,mix(cotton.FROST,R,g),lerp(14.25*abs(axis),6.2,g))
 else:
  # Resolve both inks in a single exposure. Even at half opacity the
  # white foam cannot show its red backing. Keep the bow-side end pale.
  ink=sk.Paint(pm(R,1.,width))
  ink.setAlphaf(alpha)
  x,y,r=window(t)
  color=mix(R,C,S(t,39.394,39.634))
  field=sk.GradientShader.MakeRadial((x,y),r+1.,[color,color,R],[0.,(r-4.)/(r+1.),1.])
  if t>41.41:
   edge=sk.GradientShader.MakeLinear([(x*.45,0.),(x*.91,0.)],[C,0xffffff])
   field=sk.Shaders.Blend(sk.BlendMode.kSrcOver,field,edge)
  ink.setShader(field)
  v.c.drawPath(line,ink)
  if not seg.isEmpty():v.c.drawPath(seg,ink)
 if 41.964<t<42.315:
  q=event(t,41.964,.351)
  v.star(*xy(foot),31.*q,P,1.,36.*q,1.18)
 size=(6.*S(t,39.386,39.783)+51.*fly(t,40.81,.42))*(1.-S(t,42.063,42.36))
 v.flower(*xy(tip),size,R,C,21+83*S(t,40.709,41.28)+94.*S(t,41.461,42.527))
