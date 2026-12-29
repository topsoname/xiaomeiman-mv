"""Wind through the linen. The projection belongs to the sun rather than
to any one fold. Preserve the simulated cloth, the peg anchors, and type.
Install after hn_scene + ocular + postmarks (+ review6_aperture at 76.5).
"""
from paper import S,sk,pm,mix,lerp,op,WH,C,pi,np,shape
from indicate import turn,xy
import hn_linen as ln
from hn_tint import wash

START=74.995
END=77.087

def in_view(t):return START<t<END
def amount(t):return S(t,START,75.155)*(1.-S(t,76.964,END))

def sun(t):
 x,y,a=ln.jib(t)
 sx,sy,r=ln.noon.sky(t)
 return 1512.+415.j+(complex(sx,sy)-complex(x,y))*turn(-a),r

def radial(s,r,offsets,colours,w=.0):
 p=sk.Paint(pm(WH,1.,w))
 reach=r+offsets[-1]
 pos=[.0]+[(r+d)/reach for d in offsets]
 p.setShader(sk.GradientShader.MakeRadial(xy(s),reach,colours,pos))
 return p

def veil(v,n,xyz,s,r,t):
 # A thin single thickness scatters the backlight. Keep a soft but
 # recognisable rim of the actual disk as it travels between folds.
 k=amount(t)
 if k<.001:return
 heat=S(t,76.32,76.802)
 lit=mix(0xffffc965,0xffffbd73,heat)
 p=radial(s,r,[-62.,-26.,-8.,-.7,9.,37.],[
     op(lit,.105*k),op(lit,.139*k),op(lit,.175*k),op(0xffffd77d,.177*k),
     op(0xfffffde8,.462*k),op(0xfffffce9,.274*k),op(0xfffffbe6,.0)])
 v.c.drawPaint(p)
 fold(v,n,xyz,s,r,k)
 rolled(v,n,xyz,s,r,k)

def plane(n,borders):
 ys=np.arange(len(n));idx=np.floor(borders).astype(np.int32).clip(0,n.shape[1]-2)
 h=n[ys,idx]
 return h+(n[ys,idx+1]-h)*(borders-idx)[:,None]

def fold(v,n,xyz,s,r,k):
 # A broad plane turns from each pinch, on the material itself. The
 # outer edge is cool against the sky, honey yellow against the sun.
 f=np.linspace(.0,1.,len(n))
 for side in (1,-1):
  cloth=n[:,::side];depth=xyz[:,::side,2]
  d=np.tanh((depth[:,:2].mean(1)-depth[:,3:6].mean(1))/29.)
  dx=(s.real-cloth[8,1,0])*side
  lee=S(dx,-462.,519.)
  lean=np.tanh((cloth[-1,6,0]-cloth[0,6,0])/102.)*side
  # Let the gripped fold fall into the free corner. The back edge of
  # the cloth is cooler than the ridge turned to the open sky.
  rise=np.sin(pi*f)
  u=1.963*(1.-f)**1.13+(.369+.314*lean+d*.65)*rise
  outer=cloth[:,0]
  inner=plane(cloth,u)
  path=ln.cloth.contour([outer[0],outer,inner[::-1]],True)
  cold=0xff6599d2
  honey=0xffe06d34
  a=k*(.032+.091*lee+.024*(1.+d[13]))
  v.c.drawPath(path,radial(s,r,[-21.,41.,139.],[
       op(honey,a*.65),op(honey,a*.73),op(0xffeedccc,a*.46),op(cold,a)]))
  flare=np.maximum(.0,np.sin(pi*f**.623))**1.136
  back=np.tanh((depth[13,2]-depth[5,2])/83.)
  extent=.627+.122*back-.093*d[11]+.046*lean
  fade=np.clip((extent-f)/.32,.0,1.)
  fade=fade*fade*(3.-2.*fade)
  width=(.37+.63*f-.18*lean)*flare*fade
  z=u+width
  hair=plane(cloth,z)
  v.path(ln.cloth.contour([inner[0],inner,hair[::-1]],True),WH,.0,(.58-.12*lee+.08*back)*k)

def rolled(v,n,xyz,s,r,k):
 # The double seam has two layers of cloth. Its underside keeps a little
 # skylight, while the facing edge catches a line of reflected sunlight.
 # Find the actual local turnover from the last rows of the simulated mesh.
 fold=np.tanh((xyz[-1,:,2]-xyz[-4,:,2])/56.)
 f=np.linspace(.0,1.,n.shape[1])
 crease=15.41+.127*fold+.127*np.sin(pi*f)
 under=plane(n.transpose(1,0,2),crease)
 edge=n[-1]
 end=np.stack([under[-1],edge[-1]])
 path=ln.cloth.contour([under[0],under,end,edge[::-1]],True)
 cold=0xff629dd3;warm=0xffeb7f44
 alpha=k*(.166+.056*fold.mean())
 v.c.drawPath(path,radial(s,r,[-34.,8.,112.],[
      op(warm,alpha),op(warm,.68*alpha),op(C,.21*k),op(cold,alpha)]))
 upper=ln.row(n,.523)
 foldtop=ln.cloth.contour([n[0,0],n[0],np.stack([n[0,-1],upper[-1]]),upper[::-1]],True)
 v.c.drawPath(foldtop,radial(s,r,[-30.,16.,93.],[
      op(warm,.15*k),op(0xffdb6938,.12*k),op(C,.21*k),op(cold,.134*k)]))

def pinshade(v,n,s,r,k):
 for j in (2,10):
  z,a,h=ln.peg_frame(n,j,s,r)
  d=(z-s)*turn(-a)
  kx=d.real/(abs(d)+524.)
  ky=d.imag/(abs(d)+524.)
  with v.at(*xy(z),1.,a):
   # Mostly contact occlusion, then a little light blocked by the far jaw.
   dx=17.*kx-1.2
   dy=9.1*ky+14.3
   path=shape((-11.,.0),(11.,.0),(11.+dx,21.+dy),
              (11.+dx,29.+dy,8.+dx,31.+dy),(3.+dx,31.+dy),(.0+dx,22.+dy),
              (-4.+dx,31.+dy),(-9.+dx,31.+dy,-11.+dx,27.+dy),())
   wash(v,(.0,.0),(dx,34.+dy),[
         op(0xff634350,.33*k),op(mix(0xff325d89,0xffde5b22,h),(.134+.128*h)*k),
         op(mix(0xff567193,0xffe68c55,h),.045*k)],[.0,.66,1.],path)

def install():
 if getattr(ln,'_noon9',False):return
 ln._noon9=True
 old=ln.paint_fabric
 def fabric(v,n,xyz,s,r,a):
  old(v,n,xyz,s,r,a)
  if in_view(v.t):veil(v,n,xyz,s,r,v.t)
 ln.paint_fabric=fabric

 sew=ln.seam
 def thread(v,n,j,w,c,a):
  if not in_view(v.t) or j<14.:return sew(v,n,j,w,c,a)
  line=ln.row(n,j)
  path=ln.cloth.contour([line[0],line])
  s,r=sun(v.t)
  if j>15.86:
   k=amount(v.t)
   v.c.drawPath(path,radial(s,r,[-97.,-71.,-11.,16.,72.],[
        op(WH,a),op(WH,a),op(WH,lerp(a,.918,k)),op(WH,lerp(a,1.,k)),
        op(WH,lerp(a,.959,k)),op(WH,a)],w+1.34*k))
   return
  dark=j>15.
  hot=0xffde8743 if dark else 0xffe3974a
  cold=0xff82acd3 if dark else 0xffa5cee9
  k=amount(v.t)
  hot=mix(c,hot,k);cold=mix(c,cold,k)
  p=radial(s,r,[-53.,-10.,9.,51.,104.],[
       op(hot,a),op(hot,a),op(mix(c,0xffffc275,k),a),op(mix(c,0xffffebab,k),a*(1.-.09*k)),
       op(mix(cold,C,.38*k),a),op(cold,a)],w)
  v.c.drawPath(path,p)
 ln.seam=thread
 contact=ln.grip_shadow
 def shade(v,n,s,r):
  if not in_view(v.t):return contact(v,n,s,r)
  pinshade(v,n,s,r,1.)
 ln.grip_shadow=shade

 short=ln.taper
 def crease(v,n,x1,x2,y1,y2,bow,w,col,a):
  if in_view(v.t) and y1<1. and col==WH:
   a*=1.-amount(v.t)
   if a<.001:return
  if in_view(v.t) and y1>14. and col!=WH:a*=1.-.319*amount(v.t)
  return short(v,n,x1,x2,y1,y2,bow,w,col,a)
 ln.taper=crease
