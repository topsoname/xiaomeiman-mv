"""The kitten narrows her eyes before nuzzling. Its gaze returns only after
the girl's cheek has lifted. The last glint disappears behind the lash.
All paths live on the unprojected drawing, prior to the existing cat lean."""
from contextvars import ContextVar
from dataclasses import replace
from functools import lru_cache
from paper import Paper,S,event,sk,shape,pm,WH
from acting_curves import C
import numpy as np
import acting_eyes as eyes
import acting_cat as kitten
import motion_eyes as track

# Preserve her first long blink and the interval for their second look.
NARROW=C(123.75,.03,124.032,.055,124.233,.157,124.342,.204,
         124.573,.891,124.715,1.,125.96,1.,126.206,.315,126.331,.205,
         126.489,.195,126.809,1.,127.034,1.)
LOOK=C(123.754,.0,124.117,.68,124.224,1.,124.254,1.,124.531,.0,
       126.062,.0,126.287,.63,126.446,.834,126.728,.0)
def day(t):
 return S(t,123.806,124.112)*(1.-S(t,126.542,127.153))

def reflected(c,x,y,w,h,r,g):
 if g<.006:return
 v=Paper(c)
 with v.at(x,y,w,r,h):
  # The same direction as the little pearl in her hair. No new white cuts.
  pupil=sk.Path()
  pupil.addOval(sk.Rect.MakeLTRB(-.962,-.974,.962,.972))
  v.clipshape(pupil)
  v.curve([(-.998,.288),(-.477,.713,.361,.661,.934,.279),
           (.813,.765),(.078,1.085),(-.858,.842),()],0xff5b92db,a=.432*g)
  v.curve([(-.732,.519),(-.323,.819,.228,.78,.629,.529),
           (.285,.889,-.272,.893,-.732,.519),()],0xffffc17e,a=.85*g)

# The chin rests against the paw the whole time. The two smaller reflected
# half-tones at their noses arrive only when they are actually in contact.
HALF=(
 ([(575.,530.4),(586.4,514.,607.,517.,614.4,537.),
   (605.,529.7,596.1,520.8,589.,526.),(583.,525.9,580.,526.7,575.,530.4),()],.82),
 ([(547.9,454.),(546.2,470.2,566.7,483.2,580.3,488.5),
   (563.4,486.2,541.3,478.5,545.1,461.3),(547.9,454.),()],.88),
 ([(512.6,470.),(532.,470.,536.,480.,537.6,500.),
   (533.1,489.,525.8,482.,506.1,477.),(512.6,470.),()],.75))
RELIEF=(
 ([(581.,528.),(594.,516.,608.,520.,616.2,534.),
   (623.8,548.5),(615.3,540.,604.1,532.2,598.2,530.4),
   (593.6,527.8,586.2,529.4,581.,528.),()],.72),
 ([(552.,457.3),(549.,469.3,571.3,483.2,578.,488.9),
   (569.,486.4,543.5,481.,545.6,465.3),(552.,457.3),()],.766),
 ([(511.2,476.3),(525.,472.,536.,479.7,537.,501.),
   (527.,487.2,516.5,485.,509.2,482.),(512.7,481.,514.3,479.5,511.2,476.3),()],.666))
@lru_cache(2)
def tone(soft):
 fields=[]
 for path,k in (HALF if soft else RELIEF):
  p=shape(*path);r=p.getBounds()
  x=int(r.left())-2;y=int(r.top())-2
  w=int(r.width())+6;h=int(r.height())+6
  sf=sk.Surface(w,h);c=sf.getCanvas();c.clear(0)
  c.translate(-x,-y);c.drawPath(p,pm(WH))
  mask=np.asarray(sf.makeImageSnapshot())[:,:,3].astype('f')*(k/255.)
  fields.append((np.s_[y:y+h,x:x+w],mask))
 return fields

def press(a,t,soft=True):
 proximity=S(kitten.LEAN(t),.583,.966)
 for j,(sl,m)in enumerate(tone(soft)):
  wt=day(t)*(proximity if j else .76+.24*proximity)
  if wt<.001:continue
  buf=a[sl]
  k=m*wt*np.clip((buf[:,:,1].astype('f')-157.)/61.,0.,1.)
  buf[:,:,:3]-=np.minimum(buf[:,:,:3],np.uint8(k[:,:,None]*[35.,24.,4.]+.5))

def blink(c,t,a,style):
 w=S(t,123.763,124.037)*(1.-S(t,126.794,126.921))
 z=kitten.CLOSE(t)
 if style>=3:z+=w*(NARROW(t)-z)
 steer=1.632*w*LOOK(t) if style>=3 else 0.
 kitten.erase(c,a,'touch_eye',(427,471,493,519))
 c.save()
 c.translate(462.,497.)
 c.rotate(-28.)
 c.translate(steer,-.358*steer)
 # Let the width of the arch arrive after the lower lid. Small eccentricity
 # changes read as attention before the broad, firmly held smile.
 radius=z+(S(z,.155,.948)-z)*w
 thick=17.8-14.22*z
 d=14.9+11.2*radius
 rise=7.13*radius
 aa=(1.-.18*radius)*d
 bb=(1.-.17*radius)*d
 base0=(1.-.52*radius)*d
 base1=(1.-.39*radius)*d
 p=kitten.fill(c,kitten.INK,(-d,1.53*rise),
   (-aa,-1.34*thick-1.42*rise,bb,-1.34*thick-1.32*rise,d,1.47*rise),
   (base0,1.333*thick-.95*rise,-base1,1.33*thick-.65*rise,-d,1.53*rise))
 if z<.83:
  c.clipPath(p,True)
  if style>=4:
   g=day(t)*(.58+.286*event(t,124.188,.44)+.41*event(t,126.369,.371))*(1.-S(z,.16,.45))
   reflected(c,0.,.417*rise,d,thick,0.,g)
  top=1.-S(z,.52,.83)
  upper=top+(1.-S(z,.112,.676)-top)*w
  lower=top+(1.-S(z,.097,.572)-top)*w
  if upper>.002:
   kitten.oval(c,4,-7.-2*z+5.37*z*w,4.12*upper,5.96*upper,19,kitten.TOOTH)
  if lower>.002:
   kitten.oval(c,-7,3+.12*z-3.55*z*w,1.83*lower,2.44*lower,-7,kitten.TOOTH)
 c.restore()

def wire(style):
 aperture=eyes.aperture
 oval=eyes.oval
 current=ContextVar('shore9_glow',default=0.)
 def draw(c,x,y,w,h,r,col):
  oval(c,x,y,w,h,r,col)
  if col==eyes.INK and 578.<x<643. and 26.<h<44.:
   g=current.get()
   if g:reflected(c,x,y,w,h,r,g)
 def inside(c,n,t,side,E,model,q,lower,close):
  v=style[0]
  if not v or n!='touch' or not 123.788<t<127.175:
   return aperture(c,n,t,side,E,model,q,lower,close)
  if close>.36:
   # Lift the bottom edge before the final drop of the lid; no tiny
   # square of dark iris can remain suspended below the heavy ink.
   cheek=S(close,.411,.865)
   lower=tuple(a+(b-a)*cheek for a,b in zip(lower,q))
   k=1.-S(close,.36,.744)
   model=replace(model,spots=tuple((x,y,w*k,h*k,r)for x,y,w,h,r in model.spots if k>.002))
  g=0.
  if v>=4:
   g=day(t)*(.59+.194*event(t,124.385,.432)+.359*event(t,125.905,.524))*(1.-S(close,.31,.64))
  token=current.set(g)
  try:return aperture(c,n,t,side,E,model,q,lower,close)
  finally:current.reset(token)
 cat=track.pet_blink
 def reply(c,t,a):
  v=style[0]
  if v>=5 and 123.806<t<127.153:press(a,t,v==5)
  if v>=2 and 123.763<t<126.921:
   return blink(c,t,a,v)
  return cat(c,t,a)
 eyes.aperture=inside
 eyes.oval=draw
 track.pet_blink=reply
