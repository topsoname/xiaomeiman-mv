"""A polished rangefinder and an adjacent frosted bright-line light.
Both windows are cut into the moving camera. The two planes have different
reflectance and their own recessed edges. Draw behind the raised hand.
"""
from paper import np,sk,S,mix,C,N,WH,P
from stagebody import AX,AY,FOCAL
from functools import wraps
from softstop26 import e
import daybox as cam,sys
# bright strip, width, rail, blue facet, frost, angle of window
options=[None,(.0,.0,.73,.66,.0,.48),
 (.243,5.5,.73,.62,.28,.44),
 (.35,6.1,.91,.724,.55,.47),
 (.128,4.26,.38,.6,.52,.41),
 (.223,4.89,.625,.51,.82,.41),
 (.285,3.636,.6,.706,.477,.52),
 (.25,4.13,.71,.628,.68,.41)]
choice=7
def matrix(plane,u,v):
 o=plane.form(u,v)
 x=plane.form(u+1.,v)-o
 y=plane.form(u,v+1.)-o
 n=np.cross(x,y);n/=np.linalg.norm(n)
 c=np.array([AX,AY,FOCAL],dtype='f8')
 view=c-o;view/=np.linalg.norm(view)
 k=2.*n.dot(view)*n-view
 tilt=k[:2]/max(.4,k[2])
 T=np.array([[FOCAL,0.,-AX,0.],
              [0.,FOCAL,-AY,0.],[0.,0.,-1.,FOCAL]])
 # (AX,AY) is expressed in the SLR's rest space. X maps to
 # AX+(X-AX)*f/(f-Z) before the complete cel placement.
 B=np.vstack([np.column_stack((x,y,o)),(0.,0.,1.)])
 H=(T@B)/(FOCAL-o[2])
 return sk.Matrix.MakeAll(*H.ravel()),tilt
def wash(v,p,q,colors,w,h,r,x=.0,y=.0):
 points=[p,q]
 shades=[int(col&0xffffff)|(min(255,round(255.*alpha))<<24)for frac,col,alpha in colors]
 shader=sk.GradientShader.MakeLinear(points,shades,[frac for frac,_,_ in colors])
 rect=sk.Rect.MakeXYWH(x-.5*w,y-.5*h,w,h)
 v.c.drawRoundRect(rect,r,r,sk.Paint(AntiAlias=True,Shader=shader))
def ribbon(v,offset,k,width,a,tone):
 def edge(y):return offset-y*k
 w=width*.5
 v.poly([(edge(-14.7)-w,-14.7),(edge(-14.7)+w,-14.7),
         (edge(14.7)+w,14.7),(edge(14.7)-w,14.7)],tone,0.,a)
def glass(v,plane,power,alpha,knob):
 # The reflection of the tall window moves across the viewfinder from
 # left to right. No extra sparkle at the moment of shutter contact.
 strip,width,rail,base,frost,slope=knob
 M,(gx,gy)=matrix(plane,702.71,681.55)
 tilt=gx+gy*slope
 with v.at():
  v.c.concat(M)
  w,h=35.68,21.93
  with v.at():
   v.clip(-.5*w,-.5*h,w,h,1.18)
   sky=mix(0xff719fd6,0xffffd397,.105*power)
   fac=base*alpha
   wash(v,(-4.,-11.),(4.,11.1),[(0.,sky,.79*fac),(.506,sky,.21*fac),(.537,sky,.17*fac),(.61,0xff3d6193,.31*fac),(1.,0xff2d4b79,.25*fac)],39.,24.,1.)
   v.curve([(-20.,-14.),(19.,-14.),(19.,-6.4+gy*8.),(-20.,4.+gy*8.),()],0xff89b7df,0.,fac*(.219+.139*power))
   if strip>0.:
    offset=6.4-118.*tilt
    color=mix(0xffd1ebff,0xffffedce,.287*power)
    k=strip*alpha*(.882+.118*power)
    ribbon(v,offset,slope,width,k,color)
    ribbon(v,offset+.915*width,slope,.328*width,k*.73,color)
  v.line(-16.45,-10.78,-4.+31.*tilt,-10.78,0xffdef2ff,1.22,rail*alpha)
  v.line(-17.7,-9.35,-17.7,-4.48,0xffadcbe5,1.05,rail*.57*alpha)
  v.line(8.21,11.07,16.5,11.07,0xff98c0df,.842,rail*.37*alpha)
def diffuse(v,plane,power,alpha,knob):
 strip,width,rail,base,frost,slope=knob
 if frost<=0.:return
 M,(a,b)=matrix(plane,647.,678.55)
 with v.at():
  v.c.concat(M)
  k=frost*alpha
  wash(v,(-.72,-9.),(.72,9.),[(0.,0xff5478a5,.763*k),(.244,0xffc0d8e6,.74*k),
   (.51,0xffeff6fc,.58*k),(1.,0xff6c9cc3,.49*k)],29.,17.61,.476)
  v.line(-13.48,-7.68,13.17,-7.68,0xff879fb7,1.043,.51*k)
  with v.at():
   v.clip(-14.45,-8.69,28.9,17.38,.33)
   shift=4.6-90.*(a+slope*b)
   ribbon(v,shift,slope,6.668,.84*k,WH)
   ribbon(v,shift+6.,slope,2.151,.76*k,WH)
   for j in range(6):
    x=-11.45+4.57*j
    v.line(x,-6.2,x,7.,0xff5b86ac,.671,.24*k)
    v.line(x+.85,-6.19,x+.85,7.,WH,.968,.53*k)
def strength(t):
 if 7.44<t<15.5:
  return S(t,7.462,7.728)*(1.-S(t,15.15,15.43)),S(t,12.614,13.548)
 if 66.96<t<70.51:
  return S(t,67.021,67.071)*(1.-S(t,70.395,70.484)),e(t,69.53,69.754,70.026)
 return 0.,0.
def install():
 if getattr(cam.inset,'_verre188',False):return
 original=cam.inset
 @wraps(original)
 def draw(m,v,p,w,h,r,c,*args,**kwargs):
  z=original(m,v,p,w,h,r,c,*args,**kwargs)
  if not choice or m.z!=428. or p[0]not in (631.,682.):return z
  g,power=strength(v.t)
  if g>.0:
   if p==(682.,668.) and abs(w-41.42)<.00001:glass(v,m,power,g,options[choice])
   if p==(631.,668.2) and abs(w-32.)<.00001:diffuse(v,m,power,g,options[choice])
  return z
 draw._verre188=True
 cam.inset=draw
 second=sys.modules.get('fable26')
 if second is not None:
  earlier=second.faceplate
  @wraps(earlier)
  def dot(v,q,t):
   if not choice:return earlier(v,q,t)
   # Keep the existing focus lamp. Only replace the painted rectangle.
   o=cam.Plate(q.box,428.)
   power=e(t,69.53,69.754,70.026)
   with v.at(*second.xy(o(605.,680.))):
    v.dot(.0,.0,3.63,P,power)
    second.pool(v,.0,.0,11.,11.,P,.644*power)
  second.faceplate=dot
