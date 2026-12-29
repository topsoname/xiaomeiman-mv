"""A footfall stays in the paper sea after the black cat lifts its paw.
One expanding crest for the forelegs. A smaller one from the rear pad.
Only two accented push-offs shed droplets.
All units are world marks on the cat's original moving contour.
"""
from paper import *
import noon13_stride as step

# st.sprint marks read from planted phases 1,3,0,2: far, near then far, near.
# Gait length and period belong to the original runner.  No remapping in time.
LAND=tuple((101.7468+.412*i,110.08+302.82*i)for i in range(6))
KICK=(.74,1.,1.18,.95,.86,1.06)
BLUE=0xff6299cc
GLINT=0xfffdfdff
RATE=1.
MIRROR=.374
SPUR=.932

def bow(v,m,x,r,lo,hi,w,opacity,side=0.,gap=0.):
 # Project from a local tangent plane. The nearer half subtends a
 # larger angle. Keep each end of the bright arc finely tapered.
 n=16
 high=[];low=[]
 for i in range(n+1):
  u=i/n
  theta=lo+u*(hi-lo)
  dist=sin(theta)*r
  k=1./(1.-dist/702.)
  X=x+cos(theta)*r*k+dist*.107
  h=m.rail(X)+3.66+.213*k*dist+side
  edge=w*k*max(0.,sin(pi*u))**.642
  high.append((X,h-edge))
  low.append((X,h+edge))
 if gap>0.:
  v.path(polygon([(x,y+gap)for x,y in high+low[::-1]]),BLUE,0,opacity*.54)
 v.path(polygon(high+low[::-1]),GLINT,0,opacity)

def circles(v,m,t,k):
 for i,(toe,x) in enumerate(LAND):
  d=t-toe
  if not .0<d<.84:continue
  amount=k*KICK[i]
  for j,(offs,dx,scale)in enumerate(((0.,.0,1.),(.19146,38.06,.712))):
   s=(d-offs)/(.701-.146*j)
   if not .0<s<1.:continue
   a=amount*S(s,.0,.096)*(1.-S(s,.288,1.))*scale
   X=x+dx+1.4-4.24*s
   radius=8.+(130.-27.*j)*s*(1.476-.476*s)
   width=(3.24-.35*j)*(1.-s*.446)
   shift=.034*sin(3.5*s+i)
   bow(v,m,X,radius,.076,2.36+shift,width,a,.0,3.78)
   bow(v,m,X,radius,2.51+shift,3.065,width*.68,a*.84,.0,2.29)
   if not j:
    bow(v,m,X,radius*.797,1.177+.146*s,2.694,width*.61,a*.68)
def glass(v,m,r,q,k):
 # Same hand-keyed vector shapes seen in the water. We trace rays
 # at interpolated distances from the moving lip, not in screen rows.
 # Only the near part is legible. The far reflection breaks in crests.
 x=r.origin[0]
 X0,Y0=x-262.,r.origin[1]-245.
 bounds=sk.Rect.MakeWH(452.,357.)
 rec=sk.PictureRecorder()
 item=rec.beginRecording(bounds)
 item.translate(-X0,-Y0)
 step.ink(Paper(item,v.t,v.k),r,q)
 pic=rec.finishRecordingAsPicture()
 shader=pic.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.FilterMode.kLinear,None,bounds)
 p=sk.Paint(AntiAlias=True)
 p.setShader(shader)
 p.setColorFilter(sk.ColorFilters.Matrix([
     .495,0.,0.,0.,.213,
     .033,.38,0.,0.,.396,
     .016,0.,.264,0.,.586,
     0.,0.,0.,1.,0.]))
 pos=[];tx=[];colors=[];tri=[]
 xs=[x+i*18 for i in range(-14,11)]
 lip=[m.rail(u) for u in xs]
 for i in range(37):
  d=i*3.5
  f=S(d,4.,64.)
  a=k*(1.-S(d,26.,118.))
  for j,(u,y) in enumerate(zip(xs,lip)):
   z=d*.168+u*.0231+(v.t-102.8)*-2.62+9.55
   z2=d*.318-u*.0231-v.t*6.45
   dx=(4.63*sin(z)+2.29*sin(z2))*f
   h=d*1.686-.7+f*(3.44*sin(z2)-2.51*cos(z))
   pos.append((u,y+d));tx.append((u+dx-X0,y-h-Y0))
   light=a*(1.-S(y+d,1045.,1081.))*(.95-.245*f*(sin(z2)+.6*cos(z)))
   colors.append(op(WH,min(.86,light)))
   if i and j:
    m1=i*len(xs)+j;m0=m1-len(xs)
    tri.extend((m0-1,m0,m1,m0-1,m1,m1-1))
 surface=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,pos,tx,colors,tri)
 v.c.drawVertices(surface,p)
def drops(v,m,k):
 # Two stronger push-offs. Each bead is thrown backwards and falls onto
 # the same travelling surface. Its long axis follows its velocity.
 for i in (1,3):
  toe,x=LAND[i]
  for n,(shift,dx,wind,rise,time,width)in enumerate((
     (.233,4.,-75.,28.,.243,5.91),(.264,29.,-53.,17.,.218,3.78))):
   if i==3:
    rise*=1.23;time*=1.12;wind*=.89
   t=m.t-toe-shift
   u=t/time
   if .0<u<1.:
    X=x+dx+wind*u
    Y=m.rail(X)+3.-rise*4.*u*(1.-u)
    a=k*S(u,.0,.135)*(1.-S(u,.82,1.))
    lean=atan2((m.rail(X+2.)-m.rail(X-2.))*.25*wind-4.*rise*(1.-2.*u),wind)
    ell=width*(1.+.896*abs(1.-2.*u)**1.5)
    with v.at(X,Y,ell,degrees(lean),width):
     v.curve([(-1.32,0.),(-.84,-.49,-.51,-1.,.0,-1.),(1.41,-1.,1.41,1.,.0,1.),(-.51,1.,-.84,.49,-1.32,.0),()],0xff84b7e4,0,a)
     v.oval(.29,.28,.62,.47,WH,a*.86)
   elif n==0 and 1.<=u<1.73:
    d=(u-1.)/.73
    bow(v,m,x+dx+wind,4.+39.*d,.126,2.86,2.31,.63*k*S(d,0.,.16)*(1.-S(d,.29,1.)),.0,2.28)
def paint(v,m,r,q):
 t=m.t
 k=RATE*S(t,101.704,101.91)*(1.-S(t,103.988,104.293))
 if k<1e-5:return
 with v.at():
  left=max(-16,int(r.origin[0])-709)
  right=min(1944,int(r.origin[0])+266)
  edge=[(x,m.rail(x)+2.96)for x in range(left,right+8,8)]
  v.clipshape(polygon(edge+[(right+16,1103.),(left-16,1103.)]))
  if MIRROR>0.:glass(v,m,r,q,k*MIRROR)
  circles(v,m,t,k)
 if SPUR>0. and (102.38<t<102.81 or 103.20<t<103.70):
  with v.at():
   border=[(x,y-4.91)for x,y in edge]
   v.clipshape(polygon(border+[(right+16,1103.),(left-16,1103.)]),True)
   drops(v,m,k*SPUR)

def install():
 ground=step.ground
 if getattr(ground,'_stepfoam34',False):return
 def passlight(v,m,r,q):
  if 101.70<m.t<104.30:paint(v,m,r,q)
  return ground(v,m,r,q)
 passlight._stepfoam34=True
 step.ground=passlight
