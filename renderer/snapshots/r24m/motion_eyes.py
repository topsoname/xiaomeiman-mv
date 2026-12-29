"""Hand-traced eye cels and expression timing.

The dark upper lash is a new tapered ribbon on a cubic Bézier. Its curve
interpolates from the drawing to the blink pose. The original pupil and
lower lid slide behind that new shape. Only the eye socket is painted over,
leaving crossing locks, eyelashes on the other eye and the camera untouched.
"""
from dataclasses import dataclass, replace
from functools import lru_cache
from math import sin,cos,tau,pi,exp
import cv2
import numpy as np
import skia as sk
from acting_curves import gaze as directed_look
from acting_eyes import paint as ink_pupil
from acting_ink import ink as ink_mouth
from acting_cat import blink as pet_blink, approach as lean_in, smile as pet_smile, leap as pet_leap

_BGRA = sk.ColorType.kBGRA_8888_ColorType
_PREMUL = sk.AlphaType.kPremul_AlphaType
_FILTER = sk.SamplingOptions(sk.FilterMode.kLinear)
_INK = 0xFF162745
_SKIN = 0xFFFDF2E1


def _s(a,b,x):
    u=max(0.,min(1.,(x-a)/(b-a)))
    return u*u*(3-2*u)


def _path(points):
    p=sk.Path()
    for v in points:
        if len(v)==2:
            if p.isEmpty(): p.moveTo(*v)
            else: p.lineTo(*v)
        elif len(v)==4: p.quadTo(*v)
        elif len(v)==6: p.cubicTo(*v)
    return p.close()


def _paint(color,alpha=1):
    p=sk.Paint(Color=color,AntiAlias=True)
    if alpha<1:p.setAlphaf(max(0,alpha))
    return p


@dataclass(frozen=True)
class Eye:
    clear: tuple       # outline of the original lash and iris
    iris: tuple        # original pupil and bottom lash cutout
    opened: tuple      # lower edge of the upper eyelid, outer to inner
    closed: tuple
    width: float
    gaze: tuple        # centre and radii of the mobile iris
    glint: tuple       # largest specular reflection
    lift: float
    lashes: int=3


EYES={
    'fitting':(
        Eye(((405.7,213),(408,209),(405,204),(412.2,198),(415,184),
             (426,176),(442,172),(454,173),(461.8,181),(463,197),
             (461,210),(445,221),(428,223),(416,220)),
            ((422,192),(441,180),(458,201),(453,214),(435,220),(421,210)),
            (422,218,416.9,194.7,440.9,178,460.5,190.5),
            (412,213,423,204,443,202,458.4,208),
            7.9,(439.2,202.6,14,17),(437.9,195.5,3.65),17,3),
        Eye(((498.5,170),(497.4,161.5),(502,151),(517.8,147.5),
             (537.6,148),(548.1,157.5),(551.2,168.8),(547,182),
             (535,189.8),(511,193.2),(501.9,188)),
            ((503,164),(514,158),(532,169),(532,186),(511,192),(504,181)),
            (541.5,179.8,542.1,159,514.8,151,499.7,173.1),
            (543,177,529.1,176.3,509.7,181.7,500.5,186.6),
            7.31,(517.6,175.5,13.15,16),(516.2,169.9,3.45),14.8,3),
    ),
    'turning':(
        Eye(((374.3,208.8),(378,204),(373.3,198),(380,189),(384,178),
             (396,166),(414,162),(426,162.7),(435,174),(434,197.8),
             (410,216.5),(395,216.2),(383,213)),
            ((390,191),(406,177),(420,184),(427,199),(408,211),(399,211)),
            (393,211,382.6,188.2,410,166,432,181),
            (379,208.8,389,198,414,192,431,199.5),
            8.3,(408.1,195,15.1,17),(407.3,187.8,3.9),17.6,3),
        Eye(((469,159),(469,149),(484,135),(502,133.8),
             (512.4,138),(525,157),(516,173.4),(508,177.3),
             (482,182),(475,174)),
            ((474,154),(492,145),(505,154),(505,176),(483,180)),
            (515.2,166.8,511.5,143,482.4,141.1,472,165.4),
            (515.4,166,504,161,485.5,167.2,472.7,175),
            7.37,(489.6,165.2,13.6,16),(488.5,158.7,3.4),14.5,3),
    ),
    'peace':(
        Eye(((376,475),(376,455),(390,448),(399,440),(413,431),
              (429,429),(446,416),(482,407),(499,411),(518,426),
              (525,447),(518,482),(461,513),(424,513),(411,506),
              (392,501),(378,495)),
            ((422,458),(461,422),(487,432),(507,467),(497,486),(451,511)),
            (417,501,389,469,461,388,520,442),
            (392,494,414,459,478,444,513,466),
            17,(461,463,37,41),(441.5,447,10),37),
    ),
    'iris':(
        Eye(((337,362),(354,349),(366,338),(379,324,399,315),
             (418,307,445,310),(473,319),(469,378),(401,407),(369,403),
             (348,398),(337,385)),
            ((377,372),(377,344),(409,326),(432,331),(458,349),
             (462,374),(397,407),(375,402)),
            (375,395,351,361,418,301,465,340),
            (359,390,373,363,431,349,459,364),
            15,(408,362,35,40),(393,349,9.1),35),
        Eye(((553,320),(554,299),(567,280,581,271),(597,264,614,265),
             (626,265),(632,269),(647,266),(654,277),(660,286),
             (665,306),(666,316),(663,334),(625,342),(569,344)),
            ((558,319),(572,282),(607,279),(640,299),(650,330),
             (632,342),(568,344)),
            (645,325,657,287,583,263,558,319),
            (644,322,625,305,578,307,559,326),
            13,(594,311,32,33),(581,298,8.6),30),
    ),
    'finder':(
        Eye(((347,458),(347,435),(364,429),(367,423),(389,421),
             (423,399,465,413,503,442),(509,499),(463,506),(414,506),
             (396,500),(369,497),(350,469)),
            ((387,465),(390,436),(436,425),(470,443),(484,500),(417,506),
             (395,498),(384,494)),
            (387,490,357,454,438,400,500,469),
            (366,480,391,447,468,445,498,478),
            18,(439,463,42,43),(425,443,12),40),
    ),
    'frame':(
        Eye(((446,427),(450,403),(457,380),(477,382),(511,366,535,375),
             (556,382,577,397),(580,447),(504,461),(470,451),(452,436)),
            ((480,439),(484,393),(517,381),(548,399),(561,449),
             (507,459),(474,451)),
            (476,444,451,407,524,361,574,416),
            (459,442,482,413,542,406,570,433),
            15,(521,422,35,38),(510,402,10.2),35),
    ),
    'lean':(
        Eye(((490,274),(489,258),(500,246),(522,255),(535,263),
             (557,282),(577,298),(590,318),(584,337),(481,343),
             (481,322),(496,285)),
            ((482,340),(491,305),(516,269),(535,280),(544,339)),
            (547,336,581,316,526,263,498,277),
            (566,327,542,337,508,320,489,301),
            12,(513,302,19,37),(514,289,6),28),
    ),
    'floss':(
        Eye(((612,394),(631,376),(635,349),(659,345),(681,324,708,319),
             (731,299),(747,313),(774,320),(771,398),(703,430),(637,431),
             (622,420)),
            ((689,393),(693,347),(718,335),(751,341),(771,399),
             (696,425),(662,424),(658,411)),
            (676,416,631,399,693,301,761,348),
            (638,414,666,384,727,365,766,379),
            18,(732,376,37,40),(740,357,10),38),
        Eye(((824,331),(828,288),(849,281),(858,280),(868,282),(879,277),
             (883,309,881,343,892,363),(884,370),(852,376)),
            ((839,319),(843,294),(865,300),(879,322),(887,364),(854,375)),
            (882,332,877,284,839,282,833,329),
            (888,350,869,341,851,341,837,356),
            11,(861,340,19,35),(866,321,6),20,2),
    ),
    'touch':(
        Eye(((559,358),(576,355),(591,349),(624,348),(646,345),
             (675,350),(685,363),(663,394),(640,423),(614,432),
             (572,400),(560,395),(558,376),(570,368)),
            ((584,370),(602,359),(624,384),(642,405),(618,431),(583,399)),
            (647,393,663,355,591,356,578,392),
            (658,384,643,404,611,407,579,395),
            12,(606,392,20,33),(602,380,6),25,3),
    ),
    'sail':(
        Eye(((436,227),(438,199),(447,192),(450,185),(463,188),
             (474,192),(490,207),(490,229),(437,231)),
            ((439,225),(442,207),(459,192),(471,205),(467,230)),
            (471,225,491,215,458,181,445,203),
            (482,223,469,221,451,213,441,210),
            6.7,(456,211,9,15),(457,204,2.4),13,2),
    ),
    'jump':(
        Eye(((335,314),(336,276),(379,241),(410,249),(411,281),
             (386,317),(341,315)),
            ((335,314),(336,276),(379,241),(410,249),(411,281),
             (386,317),(341,315)),
            (342,311,347,271,397,226,405,270),
            (342,309,354,283,382,281,395,307),
            7.5,(373,283,36,35),(386,270,9),24,0),
        Eye(((452,347),(471,281),(507,270),(554,282),(570,329),
             (553,371),(525,379),(489,371)),
            ((451,345),(471,291),(510,273),(549,283),(568,327),
             (546,375),(494,363)),
            (543,367,580,302,488,243,463,341),
            (543,363,534,331,492,316,461,341),
            8.8,(496,325,41,38),(506,304,12),24,0),
    ),
    'clip':(
        Eye(((410,504),(428,502),(433,493),(452,494),(479,491),(504,490),
             (532,497),(557,515),(570,534),(555,574),(478,586),(459,574),
             (421,551),(413,540),(407,520)),
            ((462,512),(487,497),(530,497),(551,530),(552,571),(482,584),
             (459,576),(458,543)),
            (462,566,412,526,496,468,562,535),
            (434,551,462,522,521,519,556,546),
            16,(505,532,42,38),(487,517,11),38),
        Eye(((671,521),(668,495),(691,478),(708,463),(727,450),
             (754,447),(779,449),(798,448),(805,463),(808,476),
             (807,494),(783,528),(752,551),(695,551)),
            ((687,512),(691,480),(718,458),(763,462),(789,518),
             (760,552),(692,550)),
            (777,518,800,477,733,430,671,517),
            (794,514,771,487,710,490,677,521),
            16,(726,503,39,43),(712,487,10.5),37),
    ),
    'print':(
        Eye(((857,328),(872,315),(892,320),(904,309),(915,318),
             (930,309),(953,311),(978,325),(989,338),(1000,347),(1000,358),
             (997,370),(979,384),(965,387),(950,413),(902,396),(875,368)),
            ((896,376),(921,346),(950,343),(973,355),(955,405),(939,410)),
            (892,369,868,332,970,330,979,377),
            (881,356,892,379,931,393,956,390),
            13,(936,372,29,33),(952,363,7),19),
        Eye(((989,453),(999,424),(1024,399),(1047,394),(1064,412),
             (1045,431),(1037,438),(1029,448),(1017,467),(1008,469)),
            ((996,454),(1005,426),(1031,413),(1039,423),
             (1027,450),(1016,466)),
            (1041,438,1053,413,1020,406,1005,429),
            (1026,432,1022,440,1006,449,994,443),
            6.4,(1021,437,16,24),(1025,431,4.1),16,1),
    ),
    'swim':(
        Eye(((471,202),(473,167),(476,155),(490,155),(501,159),
             (515,167),(527,184),(525,200),(492,203)),
            ((471,202),(477,174),(489,163),(502,169),(498,201)),
            (503,197,520,185,492,157,479,168),
            (514,194,503,196,489,193,474,185),
            6.8,(486,184,12,18),(487,173,2.4),13,3),
    ),
    'tear':(
        Eye(((269,530),(269,508),(274,496),(295,495),(307,485),
             (329,478),(358,474),(396,482),(434,499),(434,555),
             (330,584),(289,574),(282,557)),
            ((310,550),(319,499),(364,483),(410,498),(424,554),
             (325,581),(309,569)),
            (313,566,281,521,372,454,430,521),
            (293,556,333,573,392,551,426,537),
            16,(370,527,47,44),(357,509,11),10),
        Eye(((529,503),(533,486),(553,473),(579,454),(616,455),(636,458),
             (660,449),(659,460),(688,459),(695,472),(701,494),
             (703,515),(679,542),(548,542)),
            ((548,496),(566,469),(613,467),(650,482),(676,531),
             (655,542),(558,542)),
            (673,526,701,479,594,441,535,511),
            (680,520,649,540,581,541,547,526),
            16,(609,501,48,43),(599,484,12),8),
    ),
}

# Time at which the lashes meet, hold duration, speed multiplier. A wink
# remains closed a little longer. A small left/right offset breaks symmetry.
CUES={
    'fitting':((118.445,.061,1.07),),
    'turning':((180.448,.076,1.10),),
    'iris':((8.95,.051,1),(11.78,.035,1)),
    'finder':((14.53,.081,1),(68.74,.054,.98)),
    'lean':((18.81,.059,1.22),),
    'frame':((53.64,.105,1),),
    'floss':((38.178,.241,1.206),),
    'jump':((71.64,.051,.97),(105.62,.036,1),(177.65,.055,1)),
    'touch':((125.31,.295,1.61),(195.727,.493,1.71),(197.388,1.81,1.872)),
    'sail':((170.29,.046,.91),),
    'tear':((200.27,.148,1.82),),
    'print':((95.82,.083,1.28),),
    'clip':((115.54,.052,1.10),),
    'crown':((99.48,.208,1.15),),
    'swim':((146.37,.05,.96),),
}


# Same smile across the two drawings. On the second visit (#75)
# she closes her eyes much more slowly, in the opposite curvature.
RESTING=tuple(replace(eye,closed=line) for eye,line in zip(EYES['tear'],(
    (290.,543.2,321.3,511.4,392.3,510.5,424.,541.8),
    (670.7,523.5,631.3,496.5,584.3,501.1,546.3,538.9))))
def settle(t):
    return _s(189.425,189.536,t)*_s(189.816,189.621,t)
def _blink(name,t):
    if name=='frame' and t<52.409:
        return _s(52.409,52.226,t)
    if name in ('peace','tear') and 189.33<t<190.:
        return settle(t)
    for when,hold,k in CUES.get(name,()):
        d=t-when
        if -.071*k<=d<=hold+.147*k:
            return _s(-.071*k,0,d)*_s(hold+.147*k,hold,d)
    return 0.


@lru_cache(maxsize=40)
def _eye_assets(eye):
    clear,iris=_path(eye.clear),_path(eye.iris)
    bounds=clear.computeTightBounds()
    l,u,r,b=(int(bounds.left())-3,int(bounds.top())-3,
             int(bounds.right())+4,int(bounds.bottom())+4)
    x,y,rx,ry=eye.gaze
    xx,yy=np.meshgrid(np.arange(l,r,dtype='f'),np.arange(u,b,dtype='f'))
    q=((xx-x)/rx)**2+((yy-y)/ry)**2
    weight=np.clip((1.17-q)*1.34,0.,1.)
    weight*=weight*(3-2*weight)
    uv=np.stack((xx-l,yy-u),axis=-1)
    return (l,u,r,b),clear,iris,uv,weight


def _surface(out):
    h,w=out.shape[:2]
    return sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(w,h,_BGRA,_PREMUL),out,w*4)


def _point(q,u):
    v=1-u
    x0,y0,x1,y1,x2,y2,x3,y3=q
    x=x0*v**3+3*x1*v*v*u+3*x2*v*u*u+x3*u**3
    y=y0*v**3+3*y1*v*v*u+3*y2*v*u*u+y3*u**3
    dx=v*v*(x1-x0)+2*u*v*(x2-x1)+u*u*(x3-x2)
    dy=v*v*(y1-y0)+2*u*v*(y2-y1)+u*u*(y3-y2)
    orient=1 if x3>x0 else -1
    n=orient/max(.01,(dx*dx+dy*dy)**.5)
    return x,y,dy*n,-dx*n


def _ribbon(c,q,thick,count,alpha,close):
    # A rounded weight on the outer third, a needle point at the inner end.
    ink=_paint(_INK,alpha)
    def sample(u,w=1):
        x,y,nx,ny=_point(q,u)
        u0=min(1,max(0,u))
        width=w*thick*(1-u0)**.71*(.06+2.89*u0)
        return x+nx*width,y+ny*width
    p=sk.Path()
    p.moveTo(*q[:2])
    p.cubicTo(*q[2:])
    for j in range(32,-1,-1):p.lineTo(*sample(j/32))
    p.close()
    c.drawPath(p,ink)
    if count<=0:return
    orient=1 if q[0]<q[6] else -1
    # Follow the lid tangent continuously on the way through a blink.
    # A switch at the curve inflection produced a one-frame lash pop.
    fall=_s(-.56,.68,(q[3]-q[1])/thick)*_s(.13,.63,close)
    for j in range(count):
        u=.091+j*.126
        ax,ay=sample(u-.062,.44)
        bx,by=sample(u+.066,.32)
        x,y=sample(u,.76)
        reach=(1.22-.204*j)*thick*orient
        tx=x-reach
        ty=y+((.05-.42*j-.17*close)*(1-fall)-fall*(.56+.17*j))*thick
        c.drawPath(_path(((ax,ay),
                   (x-(.39+.19*fall)*reach,y+(.45-.33*fall)*thick,tx,ty),
                   (x-(.35+.10*fall)*reach,y+(.33-.64*fall)*thick,
                    x,y+(.01-.06*fall)*thick,bx,by))),ink)
    # A fine echo of the lid, tapering to nothing at both ends.
    ax,ay=sample(.44,1.29)
    bx,by=sample(.92,1.51)
    x,y=sample(.67,1.85)
    c.drawPath(_path(((ax,ay),(x,y,bx,by),
                     (x,y-thick*.22,ax,ay))),ink)


def _shine(c,eye,t,dx,dy,phase):
    x,y,r=eye.glint
    # A brief sweep of light catches the reflection. It never leaves the eye.
    u=cos(tau*.512*t+.25*phase-.70)
    a=max(0,u)**9
    if a<.01:return
    c.save()
    c.translate(x+dx,y+dy)
    c.rotate(11*sin(t*2.8))
    radius=r*(1.35+.48*a)
    c.scale(radius,radius*1.14)
    p=_path(((0,-1),(.065,-.09,.12,-.055,1,0),
             (.11,.055,.06,.14,0,1),(-.06,.14,-.11,.055,-1,0),
             (-.12,-.055,-.065,-.09,0,-1)))
    c.drawPath(p,_paint(0xFFFFFBEF,a))
    c.restore()


_FRINGE={
    # Taper the ends of the few locks which originally crossed an eyelash.
    ('iris',1):(((635,257),(637,265,638,273,642,277),
                 (640,269,639,260,638,256)),),
    ('clip',0):(((430,488),(434,497,440,502,456,505),
                 (447,500,442,497,435,488)),
                ((469,482),(476,496,481,500,497,507),
                 (488,498,481,491,477,482))),
    ('clip',1):(((674,470),(681,476,693,481,710,482),
                 (697,478,686,471,677,466)),),
    ('print',1):(((1040,439),(1045,418,1054,413,1062,409),
                  (1054,417,1046,430,1040,439)),),
    ('touch',0):(((547,356),(559,366,566,368,580,371),
                  (567,364,562,362,550,353)),),
    ('tear',0):(((293,470),(299,482,304,491,321,493),
                 (307,486,303,481,297,470)),),
    ('floss',0):(((615,358),(625,373,637,383,646,385),
                  (631,374,628,367,620,358)),),
    ('floss',1):(((877,274),(880,291,877,324,886,345),
                  (884,322,887,295,882,274)),),
}


def _draw_eye(c,name,eye,t,out,assets,close,side):
    bounds,clear,iris,uv,weight=assets
    x,y,r,b=bounds
    crop=out[y:b,x:r]
    if name=='print':
        from readink import draw
        draw(c,t,side,eye,close,lambda:_clear_ink(c,clear,crop,x,y))
        return
    if ink_pupil(c,name,t,eye,side,close,
                 lambda:_clear_ink(c,clear,crop,x,y),_ribbon,_FRINGE.get((name,side),())):return
    strength=min(1,eye.gaze[2]/35)
    dx,dy=directed_look(name,t,strength)
    gaze=np.empty_like(uv)
    gaze[:,:,0]=uv[:,:,0]-dx*weight
    gaze[:,:,1]=uv[:,:,1]-dy*weight
    crop[:]=cv2.remap(crop,gaze,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if close<.53:_shine(c,eye,t,dx,dy,side)
    if close<=.001:return
    # Clip a clean eye texture under the moving lash and lift the lower lid
    # slightly. The upper lid travels further, as in a natural blink.
    ir=sk.Image.fromarray(np.ascontiguousarray(crop),_BGRA,_PREMUL,copy=True)
    q=tuple(a+(b-a)*close for a,b in zip(eye.opened,eye.closed))
    amount=_s(.003,.105,close)
    _clear_ink(c,clear,crop,x,y,amount)
    if close<.989:
        lift=eye.lift*close**1.19
        p=sk.Path()
        p.moveTo(q[0],q[1]-.86)
        p.cubicTo(q[2],q[3]-.86,q[4],q[5]-.86,q[6],q[7]-.86)
        ext=1 if q[0]<q[6] else -1
        p.lineTo(q[6]+24*ext,q[7]+6)
        p.lineTo(q[6]+24*ext,b+10)
        p.lineTo(q[0]-8*ext,b+10)
        p.lineTo(q[0]-8*ext,q[1]+7)
        p.close()
        c.save()
        c.clipPath(p,True)
        c.translate(0,-lift)
        c.clipPath(iris,True)
        c.drawImage(ir,x,y,_FILTER,_paint(0xffffffff,_s(.989,.944,close)))
        c.restore()
    _ribbon(c,q,eye.width*(1+.065*close),eye.lashes,amount,close)
    for lock in _FRINGE.get((name,side),()):
        c.drawPath(_path(lock),_paint(_INK,amount))


def _clear_ink(c,path,crop,x,y,amount=1):
    # Keep the paper grain and skin untouched wherever the original ink
    # wasn't present. Sample the local ivory, which differs between cels.
    clean=crop.copy()
    skin=(clean[:,:,0]>209)&(clean[:,:,1]>230)&(clean[:,:,2]>244)
    if skin.any():
        col=np.rint(np.mean(clean[skin],axis=0)).astype(np.uint8)
        # Preserve the soft colour of the surrounding paper, while clearing
        # negative-space reflections along with the dark pigment.
        clean[:]=col
        solid=cv2.erode(skin.astype(np.uint8),None,iterations=7)
        soft=cv2.GaussianBlur(solid.astype('f'),(13,13),3.1)
        clean[:]=np.rint(clean+(crop.astype('f')-clean)*soft[:,:,None]).astype(np.uint8)
    else:
        clean[:]=[224,241,252,254]
    image=sk.Image.fromarray(clean,_BGRA,_PREMUL,copy=False)
    c.save()
    c.clipPath(path,True)
    p=_paint(0xffffffff,amount)
    if amount>=1:p.setBlendMode(sk.BlendMode.kSrc)
    c.drawImage(image,x,y,_FILTER,p)
    c.restore()


def _crown(c,out,t):
    close=_blink('crown',t)
    if close<=.001:return
    for x,y in [(516,197),(632,174)]:
        cut=sk.Path()
        cut.addCircle(x,y,14.7)
        _clear_ink(c,cut,out[y-16:y+16,x-16:x+16],x-16,y-16)
        c.save()
        c.translate(x,y)
        c.rotate(-10.8)
        c.scale(1+.27*close,1)
        arch=6.2*close
        thickness=11.15-8.83*close
        p=_path(((-11,arch),(-11,arch-1.32*thickness-2*arch,
                  11,arch-1.32*thickness-2*arch,11,arch),
                 (11,arch+1.32*thickness-2*arch,
                  -11,arch+1.32*thickness-2*arch,-11,arch)))
        c.drawPath(p,_paint(_INK))
        c.restore()


def _prepare_cheek(c,out):
    # Reconstruct the dry cheek and outer lower lid underneath the original
    # painted tear. The three blush strokes to the left are outside this mask.
    mask=_path(((610,537),(620,529),(643,526),(659,527),(671,539),
                (669,549),(659,565),(659,617),(670,663),(653,697),
                (619,689),(620,643),(640,608),(644,576),(639,558),(614,551)))
    _clear_ink(c,mask,out[522:698,606:675],606,522)
    c.drawPath(_path(((586,536),(607,533,639,533,658,538),
                      (644,539,623,537,586,536))),_paint(_INK))


def _tear(c,t):
    # On the first cut a bead gathers along her lower eyelid. On the return
    # it lingers, then breaks surface tension just as her eyelids meet.
    blink=_blink('tear',t-.0045)
    pool=_s(189.771,189.928,t)
    if pool<.001:return
    wet=_s(189.49,190.94,t)
    rush=_s(199.22,200.27,t)
    flow=.61*_s(200.25,201.44,t)+.39*_s(200.87,201.87,t)
    drain=_s(201.26,201.94,t)
    x=640.5+sin(t*5.9)*.44
    y=535.6-4.15*blink
    half=7+10*wet+5*rush-10*drain
    deep=3+3*wet+2*rush-4.8*drain
    c.save()
    c.translate(x,y)
    if pool<1.:c.scale(pool,pool)
    c.rotate(.55-2.5*blink)
    # One outline for the bead and the runnel keeps the join continuous.
    p=sk.Path()
    p.moveTo(-half,0)
    p.cubicTo(-half,-deep*.94,-half*.58,-deep*1.10,2,-deep*.75)
    p.cubicTo(half*.60,-deep*1.66,half*.97,-deep*.34,half,0)
    p.quadTo(half+.8,deep*1.22,half*.51,deep)
    length=146*flow
    body=_s(.0,.115,flow)
    dx=1.83+6.5*sin(3.42*flow)-2*flow
    radius=8.15*body
    cx=half*.24+dx
    cy=deep+length
    if flow>.001:
        stream=.25*half+body*(8.4+2*sin(flow*pi))
        bulb=min(23,length*.50)
        neck=cx+body*3.5
        p.cubicTo(stream+4*body,deep,stream+5*body,deep+(length-bulb)*.48,neck+2*body,cy-bulb)
        p.cubicTo(neck+body,cy-bulb*.65,cx+radius,cy-bulb*.37,cx+radius,cy)
        p.cubicTo(cx+radius,cy+radius*1.57,cx-radius,cy+radius*1.57,cx-radius,cy)
        p.cubicTo(cx-radius,cy-bulb*.38,neck-3*body,cy-bulb*.66,neck-2*body,cy-bulb)
        p.cubicTo(stream+.5*body,deep+(length-bulb)*.48,stream-3.5*body,deep,half*.06,deep)
    p.cubicTo(-half*.4,deep,-half,deep*.96,-half,0)
    p.close()
    c.drawPath(p,_paint(0xFFE5F4F3,.93))
    border=_paint(_INK,.92)
    border.setStyle(sk.Paint.kStroke_Style)
    border.setStrokeWidth(1.65)
    border.setStrokeJoin(sk.Paint.kRound_Join)
    c.drawPath(p,border)
    c.drawOval(sk.Rect.MakeXYWH(-.79*half,-.56*deep,.54*half,.74*deep),
               _paint(0xFFFFFDF5))
    if radius>.2:
        c.drawOval(sk.Rect.MakeXYWH(cx-radius*.72,cy-.42*radius,.63*radius,1.11*radius),
                   _paint(0xFFFFFEFC))
        c.drawCircle(cx+radius*.35,cy+.55*radius,radius*.18,_paint(0xFFFFFFFF))
    c.restore()


def animate_face(name,t,out,outside,mirrored=False):
    sf=_surface(out)
    if name=='snooze':
        from daydoze import sleeping_face
        from paper import Paper
        sleeping_face(Paper(sf.getCanvas(),t),t)
        return
    if name=='sail':
        from elation import draw,ZERO
        from paper import Paper
        draw(Paper(sf.getCanvas(),t),t-ZERO)
        return
    if name=='aeronaut':
        from rideface import original
        original(sf.getCanvas(),t)
        from hushsong import draw as sing
        from paper import Paper
        sing(Paper(sf.getCanvas(),t),True)
        return
    if name=='lunar':
        from moonwatch import original
        original(sf.getCanvas(),t)
        return
    ink_mouth(sf.getCanvas(),name,t,out,outside)
    if name=='peace' and not outside(576,275,795,475):
        from sunwink import reply
        reply(out,t)
    if name=='peace' and not outside(45,445,389,731):
        from victory import pose_hand
        pose_hand(sf.getCanvas(),t)
    if name=='frame':
        from framehands import hands
        hands(sf.getCanvas(),t)
        if t<52.241 and not outside(637,395,766,470):
            # Let the close-up draw the wink until its outer corner
            # comes to rest under the fringe, then recover the ink.
            rim=((642.,459.),(643.,427.),(662.,414.),(672.,410.),(689.,404.),
                 (703.,403.),(714.,399.),(725.,403.),(727.,414.),(741.,413.),(747.,414.),
                 (748.,421.),(758.5,426.),(758.5,432.),(757.9,434.),(755.,441.),(749.,457.),(688.,467.))
            _clear_ink(sf.getCanvas(),_path(rim),out[395:470,637:766],637,395,_s(52.241,52.179,t))
    if name=='hug':
        pet_smile(sf.getCanvas(),t,out)
    elif name=='jump':
        pet_leap(sf.getCanvas(),t,out,mirrored)
    elif name=='swim' and not outside(391,421,439,478):
        from acting_cat import sea
        sea(sf.getCanvas(),t,out)
    if name=='swim' and not outside(402,210,524,319):
        from hushsong import draw as sing
        from paper import Paper
        sing(Paper(sf.getCanvas(),t))
    elif name=='touch':
        pet_blink(sf.getCanvas(),t,out)
        lean_in(out,t)
    if name=='crown':
        from crownhand import remove
        from catpress import draw as knead
        remove(sf.getCanvas())
        if not outside(353,231,535,472):knead(sf.getCanvas(),t)
        if not outside(491,154,650,217):
            sf=_surface(out)
            _crown(sf.getCanvas(),out,t)
        return
    if name not in EYES:return
    sf=None
    tear=name=='tear' and not outside(602,506,686,733)
    if tear:
        sf=_surface(out)
        canvas=sf.getCanvas()
        _prepare_cheek(canvas,out)
    eyes=RESTING if name=='tear' and t<191.55 else EYES[name]
    for side,eye in enumerate(eyes):
        assets=_eye_assets(eye)
        if outside(*assets[0]):continue
        if sf is None:
            sf=_surface(out)
            canvas=sf.getCanvas()
        _draw_eye(canvas,name,eye,t,out,assets,_blink(name,t-side*.0045),side)
    if name=='jump' and 70.19<t<73.41:
        from acting_cat import leap_blush
        if sf is None:sf=_surface(out)
        leap_blush(sf.getCanvas(),t)
    if tear:_tear(canvas,t)
