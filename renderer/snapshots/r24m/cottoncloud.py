"""Motion of the cloud and the sugar stick, in the tilted photo coordinates."""
from graphics import *
def controls():
  cloud=[(-315,26),(-339,-35,-290,-92,-237,-84),
       (-221,-179,-135,-211,-67,-164),(-17,-241,142,-220,152,-131),
       (243,-171,280,-110,268,-60),(344,-53,344,97,273,97),
       (244,97,207,97,168,97),(147,97,56,97,13,97),
       (-28,97,-138,97,-173,97),(-195,97,-227,97,-251,97),
       (-288,97,-309,81,-315,26)]
  spun=[(-200,-19),(-211,-66,-180,-102,-151,-107),
        (-158,-179,-82,-199,-52,-182),(-20,-224,62,-217,81,-179),
        (137,-201,180,-137,166,-109),(224,-97,230,7,193,27),
        (223,77,153,147,128,136),(143,180,43,214,16,186),
        (-13,229,-112,188,-113,153),(-165,147,-206,109,-187,66),
        (-221,54,-217,12,-200,-19)]
  return np.array([a for l in cloud for a in l]).reshape(-1,2),np.array([a for l in spun for a in l]).reshape(-1,2)
CLOUD,PUFF=controls()
@lru_cache(None)
def index(ticks=51):
 t=np.linspace(0.,1.,ticks,endpoint=False)[:,None]
 return np.hstack(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3))
def sample(P,n=51):
 return (index(n)@P[np.arange(0,30,3)[:,None]+np.arange(4)]).reshape(-1,2)
def rot(a):
 a=radians(a)
 return np.array(((cos(a),-sin(a)),(sin(a),cos(a))))
def contour(t):
 q=S(t,.73,1.27)
 squash=event(t,.83,.60)
 k=rot(-19*q)
 P=lerp(CLOUD,PUFF,q)
 return (P*(1-.14*squash,1+.09*squash)+(0,7+8*sin(t*5)))@k.T
def contourpath(P):
 return shape(tuple(P[0]),*[tuple(a) for a in P[1:].reshape(-1,6)],())
def touch(P,side,h,r,dist):
 # Centre of the nearest round pad at a given height. Before an intended
 # overlap the distance to the edge is exactly the radius of the pad.
 q=r*r-(P[:,1]-h)**2
 k=np.argmax(np.where(q>=0,side*P[:,0]+np.sqrt(np.maximum(q,0)),-1e5))
 return np.array((P[k,0]+side*(sqrt(max(0.,q[k]))-dist),h))

def padheight(t,s):
 k=S(t,.647,1.142)
 h=event(t,.868,.497)
 return -16.+39*k-28*h if s<0 else -46.+22*k-18*h
def pressure(t):
 return .24*event(t,.42,.29)+.31*S(t,.489,.706)*(1-S(t,1.18,1.415))+.69*event(t,.77,.621)
@lru_cache(maxsize=4)
def outline(t):
 # A small dent at each live pad; the two plumes either side lift outwards.
 # Keeping a common boundary for ink and contact eliminates sliding.
 P=sample(contour(t),76)
 x,y=P.T
 for s in (-1,1):
  z=(y-padheight(t,s))/(47. if s<0 else 58.)
  u=np.clip((x*s-48.)/89.,0,1)
  h=pressure(t)*u*u*(3.-2.*u)*np.exp(-.5*z*z)
  x-=s*(13.+2*s)*h*(1.-.73*z*z)
  y+=5.7*h*z
 return P

# Landmarks of the photographed candy. Clockwise from the small scallop
# beside the tip of the nose. Overlaps are separate strokes.
CENTER=np.array((1069.75,425.3))
RATIO=1.318
FROST=0xfffef4e4
def bend(s):
 # Let the upper lobe tuck at the cheek while the lower lobe meets the smile.
 k=max(0.,s)**.8
 return 17.*k,19.*k,18.*k,24.*k
def puff(s=0):
 dx,dd,top,deep=bend(s)
 return shape((920.1-3*s+dx,411.4-5*s+deep*.24),(916.-6*s+dx*.86,403.-4*s,918.4+top*.54,384.7,927.+top*.4,376.4),
       (929.+top*.49,356.8,948.+top*.32,337.3,966.,336.7),
       (971.,297.1,1014.,266.4,1045.1,282.9),
       (1053.1,275.,1061.,270.2,1075.,270.9),
       (1104.8,247.4,1189.,275.,1182.3,330.8),
       (1224.,326.4,1257.,398.4,1220.2,436.7),
       (1217.8,442.,1215.7,445.1,1211.87,449.1),
       (1241.8,484.,1206.,536.8,1175.7,541.5),
       (1167.4,552.1,1154.4,559.8,1138.,558.2),
       (1122.,584.8,1078.,603.2,1053.5,580.6),
       (1043.,581.8,1027.,579.7,1018.,572.9),
       (1016.3,579.5),
       (991.8,580.,972.4,569.4,963.,552.7),
       (934.8,544.4,914.,518.1,926.-3*s,491.8+4*s),
       (916.-3*s,487.3+4*s,916.+5*s,478.+5*s,911.+5*s,472.2+4*s),
       (897.8+12*s-deep*.45,455.+deep*.1,900.2+7*s+dd,424.+deep*.38,920.1-3*s+dx,411.4-5*s+deep*.24),())
@lru_cache(None)
def relay():
 pts=sample(PUFF,76)
 dif=np.linalg.norm(np.roll(pts,-1,axis=0)-pts,axis=1)
 zz=np.r_[0,np.cumsum(dif[:-1])]/dif.sum()
 measure=sk.PathMeasure(puff(),True,8.)
 return (np.array([tuple(measure.getPosTan(float(w*measure.getLength()))[0]) for w in zz])-CENTER)*RATIO
def folds(v,x=1.,s=0.):
 dx,dd,top,deep=bend(s)
 lip=[
 [(918.-3*s+dx,411.-5*s+deep*.24),(922.-3*s+dx,408.-5*s+deep*.23,929.+4*s+dx,406.-4*s+deep*.23,937.+9*s+dx,406.-2*s+deep*.17),(925.+dx,410.-4*s+deep*.19,913.+2*s+dd*.87,422.+deep*.27,909.+3*s+dd*.79,429.+deep*.25)],
 [(964.,349.),(964.,333.,971.,326.,986.,322.),(968.,331.,969.,342.,964.,352.)],
 [(1069.,277.),(1072.,269.,1080.,266.,1086.,265.),(1077.,269.,1074.,273.,1069.,277.)],
 [(1149.,321.),(1165.,321.,1172.,328.,1175.,330.),(1187.,326.,1181.,331.,1182.,331.),
  (1178.,332.,1175.,336.,1173.,343.),(1167.,329.,1162.,327.,1149.,321.)],
 [(1180.,439.),(1193.,436.,1204.,442.,1211.,446.),(1217.,440.,1219.,428.,1220.,420.),
  (1223.,428.,1226.,431.,1213.,452.),(1204.,446.,1195.,441.,1180.,439.)],
 [(1127.,548.),(1138.,550.,1143.,545.,1149.,538.),(1146.,548.,1144.,550.,1137.,553.),(1134.,552.,1128.,550.,1127.,548.)],
 [(998.,560.),(1012.,572.,1018.,560.,1028.,560.),(1013.,568.,1021.,571.,1028.,578.),(1010.,572.,1003.,570.,998.,560.)],
 [(966.,556.),(957.,547.,956.,525.,966.,517.),(959.,530.,964.,543.,969.,561.)],
 [(914.+6*s,478.+4*s),(914.+7*s,469.+4*s,915.+6*s,465.,918.+11*s,461.),(915.+5*s,472.,919.+1*s,481.+2*s,927.-1*s,487.+3*s),
  (929.,486.+4*s,935.,482.,938.+3*s,476.+1*s),(938.,483.,927.-3*s,492.+4*s,924.-3*s,498.+4*s),(924.,486.+4*s,916.+3*s,485.+4*s,914.+6*s,478.+4*s)]]
 for path in lip:v.curve(path+[()],N,0,x)

def easel(p,x=604.,y=1155.,h=1094.):
 return x+48.*p,y,(h+25.*p)/1254,-3.+2.3*p
def grip_pose(u):
 p=u/1.417
 x,y,k,a=easel(p)
 ref=np.array((x,y))
 origin=ref+k*(rot(a)@(CENTER-(627.,1254.)))
 return (*origin,k/RATIO,a)
def body(v,t,m=0):
 q=S(t,.73,1.27)
 squash=event(t,.83,.60)
 # One continuous contour. Pinching deforms the edge before the white
 # layer starts to push up. The arcs settle onto the drawn sugar silhouette.
 now=outline(t)
 if m>0.:now=lerp(now,relay(),m)
 boundary=polygon(now);boundary.close()
 v.path(boundary,N if q<1. else mix(C,FROST,m))
 if q<1.:
  with v.at():
   v.clipshape(boundary)
   with v.at(0,0,1,-19*q):
    for dy,clr in ((-21,U),(38,C)):
     y=211-541*S(t,.65,1.20)+dy
     v.curve([(-438,y),(21,y-185,60,y+189,438,y),(447,441),(-447,441),()],clr)
 v.path(boundary,N,5.5+1.26*m,.42+.58*q)
 with v.at(0,0,1,-19*q):
  for j in (0,2):
   x=-82+78*j;y=49-31*j
   v.star(x,y,21*fly(t,1.04+.07*j,.31)*(1-m),U,1,32*t)
 if m>.01:
  with v.at(0,0,RATIO):
   v.c.translate(*(-CENTER))
   folds(v,m)
def stick(v,t,m):
 q=S(t,.73,1.27)
 k=fly(t,.949,.597,.975)
 if k<=.001:return
 # Project the two ends of the painted stem into the axis of the
 # freely spinning candy, maintaining the length of the lower cap.
 q0=S(m,.45,1.)
 t1=lerp(23.,90.9593,q0)
 length=lerp(430*k,375.3848,q0)
 with v.at(-16.*m,0.,1.,lerp(-19*q,11.38,m)):
  v.line(.29166*q0,t1,-.09718*q0,length,N,lerp(22.,22.7*RATIO,m))
  v.line(.29166*q0,t1+3.*(1.-q0),-.09718*q0,length-7.*(1.-q0),mix(C,FROST,m),lerp(11.,14.25*RATIO,m))
  v.line(0,371*k,0,404*k,R,11,(1.-m)**2)

from acting_curves import Curve as Key
from indicate import turn
PIN=complex(542.48,239.1)
RIGID=complex(1013.5,644.5)
FIBER=(RIGID-complex(*CENTER))*RATIO
def screen(t,point):
 x,y,k,h=easel((t-37.745)/1.417)
 return complex(x,y)+k*(point-627.-1254.j)*turn(h)

# The stick turns around the crease between thumb and index. The eyes
# settle first. Keep one contact at the lip and let pressure out later.
ANGLE=Key(37.339,0.,37.949,8.01,38.083,6.42,38.193,-1.91,38.258,-5.9,
          38.333,-8.28,38.416,-7.82,38.509,-7.02,38.746,11.73,39.004,11.17,39.336,12.16)
SQUISH=Key(37.74,.0,38.169,0.,38.318,1.,38.491,.71,38.537,.602,
           38.723,-.085,38.839,.028,39.,0.)

def coat(v):
 from motion import draw_cel
 from sugarcloth import stitch
 face=stitch()
 w=face.width();h=face.height()
 with v.at():
  # Hold out the original prop; preserve the three visible parts of the
  # paper stick behind, in front of, then behind her curled finger.
  opening=shape((983,177),(963,294),(943,322),(938,333),(925,343),(913,347),
      (904,344),(898,352),(906,377),(909,386),(911,407),(895,434),(894,465),(899,484),(888,525),
      (865,564),(824,572),(817,602),(947,600),(976,627),(989,651),(1006,643,1015,638,1026,642),
      (1069,654),(1275,666),(1275,183),())
  # Construct the few millimetres of cheek, hair and chin that the
  # moving rim of sugar alternately hides and reveals. Paint underneath
  # so the edge of the holdout never shows sky through her cheek.
  v.curve([(888,343),(900,342),(911,335,920,318,921,302),
      (923,324,911,346,902,350),
      (908,362,921,374,927,376),(917,376,912,373,905,368),
      (909,378,914,391,914,398),(901,414),(867,412),(882,361),()],N)
  v.curve([(933,282),(960,327,925,366,917,360),
      (939,348,944,317,933,282)],N)
  cheek=[(902,377),(916,404,926,436,910.7,500),
         (905,524,899,545,895,562),(891,584,875,584,852,584),
         (839,584,823,584,806,584)]
  v.curve(cheek+[(830,526),(869,488),(864,377),()],0xfffdf3e2)
  v.curve(cheek,N,5.05)
  # Open one small holdout at the fingertips. The unbroken stem goes
  # behind both fingers. At a low angle it hides behind the middle one.
  slot=shape((942.,635.),(1000.,605.),(1132.,628.),(1106.,741.),
      (1046.,731.),(1020.,713.),(1007.,706.),(974.,726.),(953.,713.),
      (944.,689.),())
  with v.at():
   v.clipshape(opening,True)
   v.clipshape(slot,True)
   draw_cel(v,'floss',face,w,h,pm(WH),sampler('best'))

def holds(v):
 with v.at():
  lead=[(915.8,737.),(923.,724.,930.,709.,939.,693.),(948.,677.,949.,667.,961.,661.),
       (985.,650.,1007.,639.,1019.,642.),
       (1036.,646.,1040.,647.,1057.,652.),
       (1066.,654.,1057.,675.,1019.,668.6),
       (1010.,674.,999.,680.,988.,684.),
       (986.,690.,981.2,700.,975.8,710.8)]
  cover=[(944.,728.),(956.,722.,966.,716.,975.8,710.8),
       (988.,703.,1005.,693.,1013.,695.),
       (1024.,695.,1042.,714.,1050.,730.)]
  v.curve(lead+[(960.,724.),(944.,727.),(933.,734.),(917.,748.),()],0xfffdf3e2)
  v.curve(cover+[(1052.,739.),(1013.,721.),(965.,741.),(939.,736.),()],0xfffdf3e2)
  v.curve(lead,N,4.55)
  v.curve([(917.,749.),(932.,728.),(954.,722.),(962.,732.),(930.,753.)],0xfffdf3e2)
  v.curve([(920.,745.),(932.,734.,939.,728.,948.,723.),
           (949.,728.),(937.,735.,926.,744.,920.,745.)],N)
  v.curve(cover+[
       (1053.,736.,1054.,740.,1054.,747.)],N,4.33)
def lamp(v):
 with v.at():
  angle=ANGLE(v.t);s=SQUISH(v.t)
  with v.at(1013.5,644.5,1.,angle):
   v.line(-12.16,60.,30.71,-151.5,N,22.7)
   v.line(-12.16,60.,30.71,-151.5,FROST,14.25)
  with v.at(1013.5,644.5,1.,angle):
   v.c.translate(-1013.5,-644.5)
   with v.at(1064.,420.,1.-.014*s,0.,1.+.024*s):
    v.c.translate(-1064.,-420.)
    field=puff(s)
    v.path(field,FROST)
    v.path(field,N,5.13)
    folds(v,s=s)


def position(v,p,draw):
 with v.at(*easel(p)):
  v.c.translate(-627.,-1254.)
  draw(v)
def girl(v,p):
 with v.at(*easel(p)):
  v.c.translate(-627.,-1254.)
  coat(v); lamp(v); holds(v)
