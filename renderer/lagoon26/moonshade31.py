"""Window study. Keep the star cut-out, brass and lighting cue. Each blind is
a solid with separately lit shoulders. Clip to the mortise on the tilted leaf."""
from paper import *
import rooflight as roof
import rebate31 as shop
from softstop26 import e
from relay import tint,pool
version=1
def select(i):
 global version
 version=i
def project(door,theta,side,x):
 u,y,z=x.swapaxes(0,-1) if x.ndim==2 else np.moveaxis(x,-1,0)
 # hinge local -> lens plane
 ca=cos(theta);sa=sin(theta)
 X=side*(roof.PIVOT-u*ca+z*sa)
 Z=roof.ZA+u*sa+z*ca
 mul=1./(1.-(door.c*Z+door.s*y)/roof.FOCAL)
 return np.stack([X*mul,(door.c*y-door.s*Z)*mul],axis=-1)
def work(door,side,theta,section):
 blades=project(door,theta,side,shop.points(section))
 frame=project(door,theta,side,shop.joinery(section))
 return blades,frame
def paintsets(k,j,angle,arm,t,front):
 # The light arrives at different incidence on the two leaves, leaving
 # the central star and the moon beyond it as the brightest points.
 slant=S(angle,.08,1.46)
 catch=e(t,134.158,134.751+arm*.082,135.62)
 twist=e(angle,.37,1.14,1.471)
 incidence=exp(-((j-1.92)/3.82)**2)
 wave=e(t,134.814+arm*.085,135.238+arm*.102,135.927)
 cool=wave*incidence*(1.-.13*arm)*k.moon
 if front:
  cheek=mix(roof.PANEL,0xff557bc1,k.moon*twist*(.25+.41*incidence))
  deep=mix(0xff192f60,0xff112043,k.gap*(1.-.42*slant))
  edge=mix(U,0xffb6ddff,k.edge*incidence*(.14+.51*twist))
  lip=mix(0xff294c95,0xff5783c9,.61*incidence)
  darken=.17+.32*k.slot
 else:
  cheek=mix(0xff4c70b6,0xff8dbdfc,.16+.57*cool)
  deep=mix(0xff263f83,0xff4469bd,(1.-k.gap)*.354+.25*cool)
  edge=mix(0xff8db0f3,0xffdfedff,k.edge*incidence*(.227+.57*wave))
  lip=mix(0xff4063ad,0xff92beea,k.edge*(.34+.46*cool))
  darken=.1+.12*k.slot
 # The shadow is a full plane. Preserve a clean band of light in the wide shot.
 rim=mix(cheek,edge,k.edge)
 ink=mix(deep,0xff0d1c3b,darken)
 if front:
  return [lip,rim,mix(rim,cheek,.67),cheek,deep,ink,ink,ink,ink,ink,ink,lip,lip]
 return [ink,ink,ink,ink,ink,ink,lip,lip,rim,mix(cheek,edge,.11),deep,ink,ink]
def clipping(door,theta,side,front):
 # Fade the small detail before it becomes thinner than a phone pixel.
 g=(door.c*roof.FOCAL-roof.ZA)*cos(theta)-roof.PIVOT*sin(theta)
 return S(abs(g)/roof.FOCAL,.011,.13)
def louvres(door,v,side,theta,front,sect,bild):
 t=door.t
 fac=clipping(door,theta,side,front)
 if fac<.001:return
 # A gap more than 10 times narrower than its recess shows the inside wall.
 blades,frame=bild
 sign=1 if front else -1
 x0=shop.LEFT;x1=shop.RIGHT;yt=shop.TRANSOM;yb=shop.END
 D0=roof.SKIRT if front else roof.MN
 flank=0xff11244a if front else 0xff263f72
 blue=0xff4365a5 if front else 0xff6c96d5
 # Standoffs, nested bevels and the back of the mortise.
 with v.at():
  screen=v.c.getTotalMatrix()
  v.c.concat(door.matrix(theta,side,sign*shop.F))
  v.clip(21.,-309.,246.,616.)
  if fac<.999:v.c.saveLayerAlpha(None,round(fac*255.))
  v.box(21.,-309.,246.,616.,D0)
  order=list(range(9)) if front else list(reversed(range(9)))
  a=frame[0] if front else frame[-1]
  b=frame[1] if front else frame[-2]
  c=frame[2] if front else frame[-3]
  d=frame[3] if front else frame[-4]
  v.c.setMatrix(screen)
  v.poly(a,mix(D0,flank,.58))
  v.poly(b,mix(flank,D,.65))
  # Lip at the near end. The far end stays recessed between uprights.
  def band(p,r,j):return (p[j],p[(j+1)%4],r[(j+1)%4],r[j])
  for j,val in enumerate((.084,.291,.566,.123) if front else (.24,.46,.82,.39)):
   v.poly(band(a,b,j),mix(D0,blue,val*sect.slot))
   v.poly(band(b,c,j),mix(flank,blue,val*sect.slot))
  with v.at():
   v.clipshape(polygon(c))
   edgeon=.82*S(theta,.519,1.574)
   v.poly(c,mix(0xff0e1f41,flank,edgeon))
   # Directional seams inside the top and bottom rails. A smooth brightening
   # on one bevel is linked to the existing star that unlatches the window.
   for j,weight in enumerate((.36,.04,.61,.12)):
    poly=band(c,d,j)
    X,B,Z,K=poly
    area=(B[0]-X[0])*(K[1]-X[1])-(B[1]-X[1])*(K[0]-X[0])
    if area*side>=0:continue
    v.poly(poly,mix(flank,blue,weight*(.4+.6*sect.slot)))
   n=blades.shape[1]//2
   lamp=S(t,133.697,134.119)*(1.-S(t,134.218,134.699))
   for j in order:
    p=blades[j]
    pal=paintsets(sect,j,theta,side,t,front)
    # Visible faces of a section, always facing the camera. Spans
    # disappear just inside the solid walls of their housings.
    order2=range(13)if front else reversed(range(13))
    for k in order2:
     r=(k+1)%n
     X,B,Z,K=p[[k,r,n+r,n+k]]
     area=(B[0]-X[0])*(K[1]-X[1])-(B[1]-X[1])*(K[0]-X[0])
     if area*side<=.095:continue
     v.poly([X,B,Z,K],pal[k])
     # Cover antialiasing on the shared joint.
     v.line(*X,*K,pal[k],.99,.79)
  # Shadow of the stile, never independent of the shutter.
  v.c.concat(door.matrix(theta,side,sign*shop.F))
  with v.at():
   v.clip(x0,yt,x1-x0,yb-yt)
   shade=sk.Paint(pm(WH))
   shade.setShader(sk.GradientShader.MakeLinear([(x0,0.),(x1,.0)],[tint(D,.56*sect.slot),tint(D,.0),
     tint(D,.0),tint(D,.384*sect.slot)], [.0,.132,.944,1.]))
   v.c.drawRect(sk.Rect.MakeLTRB(x0,yt,x1,yb),shade)
   if front:
    # Stars brighten the rim from the latch outward, in the printed pass.
    for j in range(9):
     yy=-275.+64.*j
     w=lamp*(.07+.342*exp(-((yy+100.)/161.)**2))
     if w>.002:v.line(32.,yy,254.,yy,L,3.31,w*sect.tide)
   else:
    hairlight(v,t,sect,side)
  if fac<.999:v.end()
def hairlight(v,t,k,side):
 # Lunar light skims the reverse of the slats when the moon clears
 # the pointed cutout. It travels once, in the direction of opening.
 g=e(t,134.668+.044*side,135.271+.09*side,135.928)
 if g<.001:return
 turn=S(t,134.653+.068*side,135.537+.057*side)
 for j in range(9):
  y=shop.TRANSOM+j*shop.PITCH+61.39
  x=263.-turn*197.-j*4.6
  h=exp(-((j-2.4)/3.1)**2)
  a=h*g*k.glass
  if a<.015:continue
  pool(v,x,y,92.,16.,0xffaadded,.22*a)
  v.curve([(x-50.,y),(x-14.,y-1.48,x+7.,y-2.87,x+49.,y-.31),
    (x+15.,y+1.8,x-19.,y+1.45,x-50.,y),()],0xffdeecff,0.,.62*a)
def boss(door,v,side,theta,q,s,u=None):
 # The centreline of the stile stays straight, including in the grazing view.
 eye=(door.c*roof.FOCAL-roof.ZA)*cos(theta)-roof.PIVOT*sin(theta)
 # The near edge can hide a peg, except for its tip extending beyond the wood.
 if eye*s<-.525*roof.FOCAL:return
 if u is None:u=project(door,theta,side,shop.button(shop.peg(q),s))
 t=door.t
 pulse=e(t-.021*side,133.834,134.007,134.448)
 strike=.65*e(t-.046*side,134.278,134.609,134.867)
 sky=e(t,134.791,135.314+.044*side,135.86)
 k=s>0
 if k:
  dark=0xff1d3054
  rim=0xffa67346
  sun=mix(0xffe69843,0xffffdc8b,pulse*.84)
  button=mix(0xffffcc74,0xffffeeac,.39*strike)
  edge=mix(0xffffecb5,WH,pulse)
  center=mix(0xffffc366,0xfffff8dd,pulse)
 else:
  dark=0xff162c51
  rim=0xff4262aa
  sun=mix(0xff5984ce,L,sky*.52)
  button=mix(0xff96bde7,L,sky*.62)
  edge=0xffcee6ff
  center=0xffb9daef
 with v.at():
  if eye*s<=shop.F:
   import cv2
   keepout=project(door,theta,side,np.array([[x,y,z]for x in [248.,roof.WIDTH]for y in (-23.,176.)for z in (-shop.F,shop.F)]))
   v.clipshape(polygon(cv2.convexHull(np.float32(keepout)).reshape(-1,2)),True)
  lamp=.38+.55*max(0.,eye*s/roof.FOCAL)
  # Successive turned bands are nearer to the camera until the grip crosses
  # the line of sight. The round cap has one specular too, not a second disc.
  shank=mix(rim,sun,.37+.13*lamp)
  colors=(dark,rim,mix(rim,sun,.627),rim,shank,rim,sun,button,edge,center)
  for i,(p,col) in enumerate(zip(u,colors)):
   if i:
    import cv2
    hull=cv2.convexHull(np.float32(u[i-1:i+1].reshape(-1,2))).reshape(-1,2)
    v.poly(hull,col)
   if i<9 or eye*s>shop.F+shop.peg(q):v.poly(p,col)
   if i==4:
    v.line(*u[3,-3],*u[4,-3],button,1.81,.64)
  # Smoothed cylindrical side and a single crescent, on top of the hemisphere.
  gloss=(pulse+strike if k else sky)
  if eye*s>shop.F:
   alpha=S(eye*s,42.,346.)
   with v.at():
    v.c.concat(door.matrix(theta,side,(shop.F+shop.peg(q))*s))
    v.dot(305.,73.,9.63,center,alpha)
    v.dot(305.+side*3.12,69.58,3.15,0xfffffff2,.83*alpha)
    v.arc(305.,73.,10.58,-162.,84.,0xfffff3d2,1.43,.61*alpha)
   pt=u[-1].mean(axis=0)
   pool(v,pt[0],pt[1],17.,17.,0xfffffbec if k else L,.604*gloss)
  else:
   glint=(u[-2,5]+u[-3,-5])*.5
   pool(v,*glint,14.,16.,edge,.45*gloss)
def decorate(door,v,side,theta,k,builder):
 dot=(door.c*roof.FOCAL-roof.ZA)*cos(theta)-roof.PIVOT*sin(theta)
 for s in ((-1,1) if dot>0. else (1,-1)):
  boss(door,v,side,theta,k,s,builder(door,side,theta,k,s)if builder is not None else None)
def install():
 old=roof.Lens.face
 if getattr(old,'_rebateStudy',False):return
 def face(self,v,side,theta,front,i):
  old(self,v,side,theta,front,i)
  if i!=3 or version<0 or self.t<132.991 or self.t>136.48:return
  section=shop.rows[version]
  louvres(self,v,side,theta,front,section,work(self,side,theta,section))
 face._rebateStudy=True
 roof.Lens.face=face
 previous=roof.Lens.door
 def outside(self,v,side,i):
  previous(self,v,side,i)
  if i==3 and version>=11 and 132.991<=self.t<136.48:
   decorate(self,v,side,radians(roof.opening(self.t,side)),shop.rows[version],None)
 roof.Lens.door=outside
