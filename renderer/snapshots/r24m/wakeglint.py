"""Light on the two companions. The far side catches the sun / moon and
a narrow plane of the sea reflects up into the pleats. Local coordinates
are shared with the key drawing, before the camera moves toward the seat.
"""
from paper import *
import cv2
@lru_cache(None)
def disc(i):
 return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*i+1,2*i+1))
def shift(a,dx,dy):
 return cv2.warpAffine(a,np.array([[1.,0.,dx],[0.,1.,dy]],np.float32),(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR)
def skin(a):
 return sk.Image.frombytes(a.tobytes(),(a.shape[1],a.shape[0]),sk.ColorType.kAlpha_8_ColorType,sk.AlphaType.kPremul_AlphaType)
def printtone(c,a,color,density):
 c.drawImage(skin(a),0.,0.,sampler('best'),pm(color,density))
def soft(a,r=.91):
 return cv2.GaussianBlur(a,(0,0),r)
@lru_cache(None)
def wash():
 return sk.ColorFilters.Matrix([.89,.027,.005,0,.010,0,.953,0,0,.009,0,.045,1.,0,.011,0,0,0,1,0])
def details(v,surface,pix,night,mode):
 image=surface.makeImageSnapshot()
 if mode==1:
  v.c.drawImage(image,0,0,sampler('best'))
  return
 a=pix[:,:,3].copy()
 x,y=(-5.,-2.6) if night else (-1.9,-5.)
 if mode==2:
  printtone(v.c,soft(cv2.dilate(a,disc(2))),L,.7 if night else .19)
  light=soft(cv2.dilate(shift(a,x,y),disc(1)))
  printtone(v.c,light,C,.98)
  v.c.drawImage(image,0,0,sampler('best'))
  return
 if mode==3:
  direct=soft(cv2.dilate(shift(a,x,y),disc(1)),.74)
  printtone(v.c,soft(cv2.dilate(a,disc(2))),L,.49 if night else .18)
  printtone(v.c,direct,C,.87)
  cast=sk.Paint(ColorFilter=sk.ColorFilters.Blend(mix(L,0x00000000,0)&0x00ffffff|(35<<24),sk.BlendMode.kSrcATop)) if night else None
  v.c.drawImage(image,0,0,sampler('best'),cast)
  # The two-pixel dry-brush line on the light side widens on the cheek.
  key=cv2.subtract(a,shift(a,-x,-y))
  printtone(v.c,soft(key,.6),L if night else C,.45 if night else .32)
  return
 if mode==4:
  direct=soft(cv2.dilate(shift(a,.62*x,.62*y),disc(1)),.78)
  printtone(v.c,soft(cv2.dilate(a,disc(2))),L,.59 if night else .15)
  printtone(v.c,direct,C,.85)
  cast=sk.Paint(ColorFilter=sk.ColorFilters.Blend(0x2b4272c1,sk.BlendMode.kSrcATop)) if night else None
  v.c.drawImage(image,0,0,sampler('best'),cast)
  key=cv2.subtract(a,shift(a,-1.31*x,-1.31*y))
  printtone(v.c,soft(key,.38),C if night else X,.79 if night else .71)
  return
 if mode>=5:
  # Reflected light from the small plane of ocean under the jetty.
  strip=cv2.dilate(a[758:],disc(4))
  printtone(v.c,soft(cv2.dilate(a,disc(2)),.59),L,.56 if night else .2)
  p=sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(0.,12.),(0.,332.)],
         colors=([0x006c93df,0x9286b9ed,0xadbad8f4] if night else
             [0x00bad8f4,0x94bad8f4,0xdbdef0ff]),positions=[0.,.54,1.]))
  v.c.drawImage(skin(soft(strip,.77)),0.,758.,sampler('best'),p)
  d=shift(a,x*(.9 if night else 1.),y)
  bright=soft(cv2.dilate(d,disc(1)),.68)
  printtone(v.c,bright,C,.98 if night else .90)
  if mode==5:
   cast=sk.Paint(ColorFilter=sk.ColorFilters.Blend(0x164270cf,sk.BlendMode.kSrcATop)) if night else None
   v.c.drawImage(image,0,0,sampler('best'),cast)
  if mode in (6,7):
   if night:
    # Preserve ink contrast. Move the lighter warm planes toward the moon.
    f=wash()
    cast=sk.Paint(ColorFilter=f)
   else:cast=None
   v.c.drawImage(image,0,0,sampler('best'),cast)
   if mode==7:
    # Keep the reflected edge at the shoulder apart from the ink.
    glint=cv2.subtract(a,shift(a,-x*1.38,-y*1.38))
    printtone(v.c,soft(glint,.68),C,.25 if night else .11)
