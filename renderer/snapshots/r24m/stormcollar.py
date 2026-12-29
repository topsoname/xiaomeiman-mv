"""The flying shots share one scarf, secured at the front of the V.
The strip with two white lines is the back flap of the sailor collar.
Axes are local to each original drawing."""
from paper import *
from stagebody import matte
INK=0xff162645
SNOW=0xfffdf0e0
RED=0xfffc573c
NAMES=('sail','aeronaut','swim')
@lru_cache(None)
def clearpath(n):
 if n=='sail':
  return shape((571.2,481.1),
    (574.,488.,579.,496.,583.,500.7),
    (596.,513.2,614.,530.,623.2,535.56),
    (691.,575.),(803.,606.),(1012.,610.),(1008.,324.),
    (770.,338.),(724.,472.),(674.,469.),(624.,481.),(584.,489.),())
 if n=='aeronaut':
  return shape((729.66,506.7),
     (729.9,541.,726.,551.,732.4,605.),
     (842.,646.),(1108.,661.),(1112.,373.),
     (929.,383.),(902.,455.),(834.,485.),(787.,502.),(744.,522.),())
 return shape((694.,388.),(760.,418.,775.,398.,815.,356.),
   (910.,313.),(969.,185.),(1200.,191.),(1215.,403.),(1159.,425.),
   (1055.,440.,1008.,497.,911.,495.),(817.,495.),
   (778.,457.),(740.,450.),(713.,438.),(705.,428.),
   (701.,416.,695.88,405.,694.,388.),())
def clear(v,n):
 v.c.drawPath(clearpath(n),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear))
def flap(v,n):
 if n=='sail':
  # Let the ink line run from the small sleeve pleat to the top
  # of the cuff in one arc.
  v.curve([(558.,466.),(572.,487.,578.,494.,583.,500.),
      (597.,511.,613.,523.,627.,538.8),
      (609.,525.,595.,517.,580.,507.),
      (570.,489.,565.,475.,558.,466.),()],INK)
 elif n=='aeronaut':
  v.curve([(727.33,484.3),(734.3,506.,727.87,545.3,730.4,561.7),
           (730.78,575.67,734.03,595.14,734.51,622.5),
           (730.8,620.),(731.3,592.2,723.6,548.,726.46,540.),
           (728.1,519.,727.2,510.,727.33,484.3),()],INK)
 else:
  # The flap falls behind the near sleeve with its narrow edge free.
  v.curve([(687.5,375.),(702.,384.,727.,398.,747.,398.),
       (768.,401.,783.,383.,805.,366.),
       (777.,407.,756.,427.,696.,399.),()],INK)
  v.curve([(680.2,370.),(692.9,384.,704.41,415.4,704.13,437.9),
       (698.14,420.,689.3,386.44,680.2,370.),()],INK)
@lru_cache(3)
def unloop(n):
 def contour(v,im):
  v.c.drawImage(im,0,0)
  clear(v,n)
  flap(v,n)
  if n!='sail':facing(v,n)
 return matte(imagefile(n),contour)

def wind(r):
 from motion import _ease
 from acting_curves import Curve as K
 # Let the flap catch the gust a little earlier than the ends. The top edge
 # moves less at the seam. The cloth lifts towards the right in all views.
 pose={
 'sail':((484,310,797,569),529.,699.,450.,28.,169.39,
         (-.4,.58,.045,.17,.704,1.,1.18,.51,1.433,.69,1.843,.18,2.48,.67)),
 'aeronaut':((616,385,987,570),677.,884.,475.,33.,173.39,
         (-.31,.42,.392,.14,.81,.46,1.372,1.,1.96,.23,2.39,.55,3.26,.17)),
 'swim':((580,249,1015,478),657.,893.,366.,34.,145.33,
         (-.29,.74,.39,.28,.844,.68,1.303,.18,2.092,.84,2.398,1.,2.91,.56))}
 bounds,x0,x1,y0,amp,origin,motion=pose[r.name]
 f=r.patch(bounds,4);x,y=f.x,f.y
 u=np.clip((x-x0)/(x1-x0),0.,1.1)
 if r.name=='swim':
  window=_ease(283.,322.,y+.24*(x-823))*_ease(462.,416.,y)
 elif r.name=='aeronaut':
  window=_ease(384.,438.,y-.125*(x-895))*_ease(570.,516.,y)
 else:
  window=_ease(372.,412.,y+.117*(x-575))*_ease(526.,482.,y+.37*(x-652))
 a=_ease(.0,1.03,u)*window
 gust=K(*motion)
 for j in range(4):
  # Phase delayed at the tip. Interpolate among four times, rather than
  # stretching the edge when the gust changes direction.
  m=a*np.maximum(0.,1.-np.abs(np.minimum(u,1.)*3-j))
  f.pose(lambda t,h=.071*j:.5-gust(t-origin-h),m*6.,m*amp)
 f.wave(.89,.8-4.34*u-.006*(y-y0),-1.6*a,4.22*a)
 f.wave(1.61,2.57-6.12*u,1.03*a,-1.75*a)
 # Front ends respond only in the exposed portion. The other hand
 # and the flap of the white kitten's neckerchief pass in front.
 if r.name=='sail':return
 if r.name=='aeronaut':
  f=r.patch((476,463,675,703),4)
  x,y=f.x,f.y
  m=_ease(534,629,y)*_ease(655.,611.,x)*_ease(647,609,x+.51*(y-577))
  m*=_ease(500,528,x)*_ease(676,650,y)*_ease(528,564,x-.44*(y-624))
  f.pose(lambda t:gust(t-origin-.188)-.54,10.5*m,-4.2*m)
  f.wave(.73,3.-.024*(y-515),4.1*m,-.86*m)

def facing(v,n):
 # There is a lock of hair in front of the ear. The bit of sky below
 # the chin remains completely open in each of the three upturned poses.
 if n=='aeronaut':
  cut=[(460.,308.),(477.,310.),(519.,320.),(545.,323.),
       (557.,357.),(555.,359.2),(503.,359.),(456.,329.)]
  chin=[(475.27,306.),(468.28,326.,504.1,322.8,519.3,325.94),
        (541.,329.1,544.3,343.,553.69,362.33)]
  close=[(568.,363.),(564.,327.),(531.,311.),(510.,307.),(478.25,302.9)]
  fold=[(507.,324.),(521.,329.,545.,327.,562.,324.),
        (553.,332.,548.,337.,540.,342.),(524.,339.)]
  weight=3.22
 else:
  cut=[(410.,285.3),(429.,284.13),(432.,288.),(492.,294.),(505.,305.),
       (512.,318.),(511.,326.),(493.,326.),(450.,318.),(410.,301.)]
  chin=[(429.81,275.39),(421.43,299.76,449.,296.86,466.2,297.76),
        (486.9,298.81,491.92,302.,509.52,331.08)]
  close=[(523.,331.),(523.,305.),(510.,290.),(489.,279.),(433.,273.7)]
  fold=[(454.,295.2),(474.,299.,493.,298.,513.,295.),
        (504.,303.,497.,308.,490.,313.),(477.,310.)]
  weight=3.38
 v.c.drawPath(shape(*cut,()),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear))
 plane=shape(*chin,*close,())
 v.path(plane,SNOW)
 with v.at():
  v.clipshape(plane)
  v.curve(fold+[()],0xfff4cbae,a=.448)
 v.curve(chin,INK,weight)
