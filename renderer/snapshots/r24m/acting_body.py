"""Chest, jaw, brows, fingertips and cat joints driven by the acting track.
Ordinary pivots are computed in reverse sample coordinates. Rotation is
separated from translation so that the area around a joint stays rigid.
"""
import numpy as np
from math import sin,cos,radians
from acting_curves import C,pulse,S,MOUTH,SMILE

def ramp(a,b,x):
    u=np.clip((x-a)/(b-a),0,1)
    return u*u*(3-2*u)
def bell(x,y,cx,cy,rx,ry):
    return ramp(1,.19,((x-cx)/rx)**2+((y-cy)/ry)**2)
def hinge(f,x,y,weight,deg,track):
    theta=radians(deg)
    a,b=f.x-x,f.y-y
    # supply delta to the backward sampling field
    f.pose(lambda t:sin(theta*track(t)),-b*weight,a*weight)
    f.pose(lambda t:1-cos(theta*track(t)),a*weight,b*weight)
def translation(r,bounds,dx,dy,track,anchor=None,gap=7):
    p=r.patch(bounds,gap)
    w=anchor(p.x,p.y) if anchor else np.ones_like(p.x)
    p.pose(track,dx*w,dy*w)
    return p

# The clock is the final performance. Eye contact precedes the visible
# shoulder motion. Wide smiling poses lift the cheek and chin together.
LEAN={
 'iris':C(7.43,-.86,7.89,-.54,8.34,-.34,8.78,-.4,8.97,-.62,9.28,.29,9.65,.13,10.17,.19,10.83,-.13,11.5,-.47,11.82,-.61,12.25,.3,12.96,.03,13.32,.67,13.75,.59),
 'finder':C(13.49,-.84,14.05,-.63,14.34,-.69,14.56,-.27,14.89,.39,15.23,.27,15.91,.61,16.13,.44,66.91,-.87,67.43,-.62,67.81,-.34,68.26,.1,68.74,-.03,69.2,.73,69.58,.54,70.21,.72,70.67,.64),
 'frame':C(52.27,-.76,52.74,-.24,53.11,.05,53.52,-.21,53.68,-.42,54.14,.49,54.49,.3,55.03,.36),
 'lean':C(17.25,-.60,17.87,-.58,18.41,.17,18.9,.05,19.45,.42,20.65,.23),
 'touch':C(123.7,-.43,124.38,-.26,124.95,.08,125.43,.78,125.73,.7,126.25,.15,126.80,.22,127.43,.43,127.97,.38,194.31,-.28,194.93,-.04,195.45,.14,195.87,.65,196.28,.57,196.63,.12,197.25,.32,197.5,.31),
 'clip':C(113.81,-.72,114.41,-.58,114.91,-.02,115.23,.13,115.56,-.22,116.03,.41,116.38,.23,116.85,.56),
 'tear':C(189.54,-.46,189.98,-.25,190.44,.19,190.92,.28,191.33,.04,199.02,.11,199.57,.27,199.97,.06,200.35,-.60,200.67,-.52,201.13,.11,201.73,.18),
 'peace':C(188.03,-.84,188.37,.53,188.75,.16,189.13,.59,189.63,.09),
 'print':C(94.59,-.4,95.18,-.23,95.52,.17,95.88,.57,96.24,.53,96.49,.28,96.79,.25),
 'crown':C(98.21,-.43,98.67,.41,98.89,-.15,99.18,.52,99.58,-.47,99.94,.72,100.31,.21,100.72,.35,101.21,-.04,101.63,.17),
 'hug':C(205.49,-.7,205.99,-.12,206.34,.4,206.81,.19,207.22,.61,207.68,.28,208.14,.41,208.51,.35),
 'wind':C(64.22,-.48,64.68,-.32,65.17,.17,65.52,.06,66.21,.51,66.67,.47,67.24,.33,197.34,-.37,197.62,.24,197.97,.06,198.38,.56,198.73,.29,199.1,.18),
 'still':C(202.18,-.23,202.99,.61,203.29,.72,203.73,.13,204.14,-.25,204.87,-.37,205.36,.11,205.74,.16)
}
# x, y pivot, bounds, rigid falloff in y, head roll, horizontal & vertical
# travel per unit and the influence of x on the neck seam.
NECK={
 'iris':(528,605,(37,0,1030,775),476,716,1.75,7,-13,-.10),
 'finder':(580,731,(51,0,1100,849),489,589,1.14,4,6,0),
 'frame':(597,677,(122,0,1001,841),482,759,-1.19,6,-8,0),
 'lean':(677,512,(292,0,1166,696),373,614,-1.28,-2,-5,-.11),
 'clip':(632,833,(162,0,1159,967),618,903,1.78,7,-8,.034),
 'tear':(521,813,(30,0,1095,1021),661,936,1.40,-5,-13,.024),
 'peace':(626,747,(91,0,1093,859),601,812,-2.07,6,-12,-.25),
 'print':(792,561,(367,0,1223,751),458,707,2.46,6,9,.034),
 'crown':(662,821,(234,0,1098,1042),710,984,1.81,3,-15,-.1),
 'hug':(610,707,(184,0,1061,950),582,897,-1.45,-6,-11,-.054),
 'wind':(519,537,(135,0,1326,729),353,632,2.5,1,-11,-.1),
 'still':(605,769,(119,0,1121,998),592,943,-1.42,1,-13,0),
}
BROWS={
 # outer edge left, centre of left, centre of right, outer edge right;
 # tapered influence prevents pulling a fringe through the lash.
 'iris':((367,254,141,33),(559,206,97,31)),
 'finder':((462,352,142,52),(700,386,123,38)),
 'frame':((518,321,119,37),(717,372,96,33)),
 'clip':((489,450,119,37),(719,404,118,35)),
 'tear':((337,431,135,42),(603,399,137,40)),
 'peace':((440,358,122,34),(682,311,130,32)),
 'touch':((627,305,119,32),),
 'lean':((556,214,82,49),),
 'print':((962,287,122,42),),
 'still':((464,454,137,40),(738,429,109,34)),
 'hug':((433,376,108,34),(583,324,114,40)),
 'crown':((558,458,100,32),(719,416,87,30)),
}
BLUSH={
 'iris':((360,415),(629,376)),
 'finder':((449,530),(659,525)),
 'frame':((507,483),(727,471)),
 'clip':((506,608),(738,571)),
 'tear':((371,607),(588,592)),
 'peace':((465,536),(706,451)),
 'touch':((665,412),),
 'lean':((510,362),),
 'print':((903,414),),
 'still':((476,559),(724,539)),
 'hug':((419,485),(614,421)),
 'crown':((545,567),(740,538)),
 'wind':((395,271),),
}
BROW_TRACK={
 'iris':C(7.37,-.68,8.31,.68,8.86,.38,9.07,-.56,9.56,.11,10.17,.28,11.19,-.13,11.55,.51,11.92,-.67,12.58,.53,12.96,.25,13.29,-.45,13.79,-.34),
 'finder':C(13.49,.27,14.25,.67,14.62,-.75,14.85,-.11,15.38,-.45,16.16,.05,66.91,.61,67.5,.38,68.11,.49,68.78,-.71,69.13,-.48,69.96,-.21,70.67,-.57),
 'frame':C(52.22,.55,52.75,.36,53.28,-.09,53.71,-.59,54.11,.28,54.49,.13,55.07,.3),
 'lean':C(17.24,-.17,18.22,.72,18.54,.35,18.91,-.73,19.59,.68,20.65,.25),
 'tear':C(189.55,.39,189.97,.65,190.42,1,190.82,.53,191.4,.16,199.04,.33,199.88,1.05,200.28,.61,200.66,.36,201.09,-.05,201.7,-.32),
 'touch':C(123.69,.42,124.46,.63,125.27,-.04,125.58,-.44,126.13,.19,126.74,.34,127.94,.23,194.33,.31,195.11,.21,195.83,-.37,196.32,-.29,196.99,.23,197.51,.22),
 'clip':C(113.77,-.32,114.42,.33,114.83,.54,115.17,.18,115.54,-.43,116.15,.56,117.,.18),
 'print':C(94.61,-.36,95.15,-.17,95.49,.65,95.91,.13,96.31,.37,96.63,.71,96.79,.67),
}
def face(r,n):
    if n in NECK:
        cx,cy,bounds,ro,tail,ang,dx,dy,slope=NECK[n]
        f=r.patch(bounds,10)
        gate=ramp(tail,ro,f.y-slope*(f.x-cx))
        # Broad falloffs on either side of the neck protect loose strands
        # that cross a head edge while the neck tilts the opposite way.
        gate*=ramp(bounds[0]+18,bounds[0]+153,f.x)
        gate*=ramp(bounds[2]-18,bounds[2]-148,f.x)
        if n=='crown':
            gate*=ramp(978,930,f.x)
        if n=='frame':
            # arm and chin no longer separate at the finger frame
            gate*=.24+.76*bell(f.x,f.y,577,396,417,435)
        if n=='finder':
            gate*=ramp(516,432,f.y)*(.52+.48*bell(f.x,f.y,569,391,416,297))
        if n=='clip':
            gate*=.35+.65*ramp(348,551,f.x)
        if n=='hug':
            gate*=.23+.77*ramp(321,524,f.x)
        if n=='peace':
            gate*=.18+.82*ramp(205,435,f.x)
        if n=='print':
            gate*=ramp(1185,1080,f.x+.35*(f.y-480))
        move=LEAN[n]
        hinge(f,cx,cy,gate,ang,move)
        f.pose(move,dx*gate,dy*gate)
    if n in BROWS:
        for j,(cx,cy,rx,ry) in enumerate(BROWS[n]):
            d=-1 if j==0 else 1
            f=r.patch((cx-rx-22,cy-ry-24,cx+rx+22,cy+ry+24),4)
            # angled influence over the inner brow; the brow turns without
            # changing the spacing between the eyes.
            slope=(.32*d if n in ('tear','iris','print') else -.076)
            y=f.y-(f.x-cx)*slope
            m=bell(f.x,y,cx,cy,rx,ry)
            rake=1.+(.75 if n=='tear' else .28)*d*(cx-f.x)/rx
            amplitude=7.35 if n in ('tear','clip') else 5.8
            key=BROW_TRACK.get(n,LEAN[n])
            f.pose(lambda t,q=key,j=j:q(t-.029*j),-d*1.6*m,-amplitude*rake*m)
    for j,(cx,cy) in enumerate(BLUSH.get(n,())):
        f=r.patch((cx-93,cy-73,cx+93,cy+78),4)
        z=bell(f.x,f.y,cx,cy,74,49)
        goal=SMILE.get(n,MOUTH.get(n,LEAN.get(n)))
        if goal:
            amp=1.54 if n in ('touch','tear','finder') else 4.45
            f.pose(lambda t,h=goal,j=j:h(t-.039-.011*j)-.45,(-1+2*j)*amp*.29*z,-amp*z)

def finger_and_camera(r):
    # The pads of the index and middle fingers share the forward stroke.
    press=C(13.5,0,14.91,0,15.31,-.15,15.69,.03,15.91,.84,16.08,1,16.22,.46,
            66.93,0,69.25,0,69.74,-.15,70.14,.02,70.46,.40,70.59,1,70.79,.28)
    f=r.patch((286,441,605,660),4)
    weight=bell(f.x,f.y,409,522,112,67)*ramp(567,542,f.y)*ramp(468,445,f.x)
    f.pose(press,weight*.75,weight*5.04)
    f=r.patch((74,490,1082,1254),10)
    tr=ramp(467,521,f.y)
    breath=C(13.48,-.24,13.83,-.42,14.56,.64,15.12,.93,15.46,.81,15.95,.89,16.19,.71,
             66.91,-.59,67.44,-.63,68.04,.67,68.45,.42,68.81,.54,69.52,1,70.55,.78,70.81,.53)
    f.pose(breath,-2.4*tr,-4.6*tr)

def pose_touch(r):
    # Her kitten reaches for a kiss. The ear lifts first, then the neck
    # advances and the paw tucks up. She leans in after that invitation.
    ear=C(123.72,0,124.13,0,124.29,-.34,124.43,.97,124.60,-.21,124.82,.23,125.12,.04,
          125.57,.51,126.25,-.11,126.79,.08,127.19,0,127.87,.04,194.22,0,195.24,0,195.43,.34,195.62,.43,195.84,-.46,196.03,.86,196.21,-.19,196.43,.14,196.66,.06,197.53,.03)
    # The ear nearer the viewer starts before its partner.
    onset=C(197.34,0.,197.459,-.163,197.612,.581,197.797,-.127,198.039,.074,
            198.248,.057,198.51,.244,198.69,-.32,198.898,.156,199.129,.05)
    original=ear
    ear=lambda t:original(t)+onset(t)
    answer=C(123.75,-.68,124.29,-.52,124.65,-.16,124.95,.51,125.28,.95,125.52,1,125.83,.81,126.33,.08,127.,.18,127.63,.39,127.97,.39,
             194.28,-.23,194.93,-.11,195.51,.42,195.80,.92,196.1,1,196.38,.57,196.79,.25,197.34,.48,197.51,.46)
    # The final three millimetres at the nose are a separate cel.
    # See acting_cat.approach, which preserves both outlines at contact.
    f=r.patch((120,337,432,620),5)
    rotary=ramp(568,444,f.y)*ramp(394,322,f.x)
    hinge(f,328,520,rotary,8.6,ear)
    f=r.patch((339,301,501,517),4)
    mask=bell(f.x,f.y,392,414,76,68)
    hinge(f,389,471,mask,10.9,lambda t:ear(t-.064))
    f=r.patch((418,461,681,790),6)
    m=ramp(702,568,f.y)*ramp(508,556,f.y)*ramp(646,617,f.x)
    f.pose(lambda t:answer(t-.115),-3*m,-6*m)
    f=r.patch((477,51,1185,787),8)
    neck=ramp(697,524,f.y)*ramp(550,639,f.x)
    f.pose(LEAN['touch'],-6.1*neck,4.8*neck)

def crown(r):
    flick=C(98.16,0,98.58,-.1,98.77,-.46,98.95,.77,99.13,-.24,99.37,.04,99.67,.22,100.12,.1,100.38,-.24,100.53,.68,100.71,-.17,100.93,.13,101.43,.06)
    tilt=C(98.21,-.24,98.76,.42,99.28,-.06,99.57,-.81,99.89,.35,100.2,.58,100.51,.26,100.83,.17,101.13,.04,101.68,.12)
    f=r.patch((298,0,892,349),6)
    m=ramp(312,213,f.y)*ramp(849,627,f.x)
    hinge(f,547,252,m,4.2,tilt)
    f.pose(tilt,4*m,-8*m)
    f=r.patch((295,0,541,237),4)
    m=ramp(184,94,f.y)*ramp(502,426,f.x)
    hinge(f,454,155,m,9.5,flick)
    f=r.patch((509,0,759,185),4)
    m=ramp(147,58,f.y)*ramp(530,611,f.x)*ramp(731,653,f.x+.37*(f.y-61))
    hinge(f,644,115,m,-7.9,lambda t:flick(t-.087))
    from catpress import other,push
    # A little weight through each shoulder. The paw by the red flower is
    # inked separately before the head carries all the layers along with it.
    f=r.patch((290,0,901,467),6)
    w=ramp(402,231,f.y)*ramp(321,404,f.x)*ramp(858,705,f.x)
    roll=lambda t:other(t-.029)-push(t-.025)
    hinge(f,546,261,w,1.84,roll)
    f.pose(roll,2.67*w,.91*w)
    f=r.patch((516,159,755,442),4)
    m=bell(f.x,f.y,619,315,103,112)
    f.pose(lambda t:tilt(t-.103),2.5*m,3.8*m)
    s=m*ramp(224,290,f.y)
    f.pose(other,-5*s+s*.081*(f.x-614),s*12.6-.081*(f.y-313)*s)
    # The tucked tail settles just after the forepaws instead of rocking
    # in parallel with them. Keep the hair highlight beside the tip clean.
    f=r.patch((632,147,949,539),5)
    w=bell(f.x,f.y,798,365,131,135)*ramp(231,343,f.y)
    bend=lambda t:roll(t-.139)+.36*tilt(t-.158)
    hinge(f,870,266,w,5.48,bend)

def kitten(r,n):
    if n=='jump':
        # The two wings of the bow and the reaching paws retain exactly the
        # same trajectories, so the falling contact and star hit stay locked.
        flick=C(70.4,.12,70.92,.66,71.24,.18,71.48,-.33,71.63,.92,71.79,-.18,72.09,.25,72.74,-.08,
                176.36,.1,177.21,.58,177.53,.21,177.67,.94,177.81,-.19,178.08,.16,178.48,.05,179.27,-.4,179.48,.07)
        f=r.patch((274,51,588,317),5)
        m=ramp(244,154,f.y)*ramp(304,350,f.x)
        hinge(f,423,231,m,11.2,flick)
        f=r.patch((558,102,782,502),5)
        m=ramp(608,684,f.x)*ramp(421,312,f.y)
        hinge(f,595,346,m,-8.6,lambda t:flick(t-.049))
    elif n=='hug':
        flick=C(205.48,0,205.91,-.27,206.14,.75,206.31,-.19,206.63,.16,206.97,.49,207.26,-.12,207.94,.05,208.48,.15)
        f=r.patch((23,371,312,623),5)
        m=bell(f.x,f.y,154,502,122,98)
        hinge(f,180,554,m,8.8,flick)
        f=r.patch((0,306,582,877),7)
        m=ramp(819,621,f.y)*ramp(525,387,f.x)
        # Leave the free curl in front of her cheek independent of his ear.
        m*=ramp(359,464,f.y)*ramp(49,129,f.x)
        lift=C(205.49,-.46,205.93,-.18,206.46,.77,206.78,.48,207.14,.94,207.66,.54,208.43,.68)
        f.pose(lift,10*m,-11*m)
        hinge(f,267,679,m,2.83,lift)
    elif n in ('snooze','mooncat'):
        if n=='snooze':
            flutter=C(72.61,0,73.62,0,73.89,-.27,74.09,.91,74.29,-.26,74.5,.21,74.84,.03,75.25,0)
            f=r.patch((69,386,544,752),6)
            m=bell(f.x,f.y,282,561,135,112)
            hinge(f,318,606,m,8.9,flutter)
            # The other tip rises just under the flower and settles later.
            m=bell(f.x,f.y,420,513,86,84)
            hinge(f,430,548,m,-6.7,lambda t:flutter(t-.069))
        else:
            flutter=C(151.56,.1,152.16,-.07,152.49,.08,153.13,0,153.37,-.27,153.59,.93,153.75,-.11,153.93,.17)
            f=r.patch((37,209,524,740),6)
            m=bell(f.x,f.y,213,502,183,168)
            hinge(f,313,546,m,8.9,flutter)

def swim(r):
    # She draws her near elbow in before the far wrist turns over.
    # Everything holding the kitten shares the forearm translation.
    close=C(145.13,.06,145.52,.52,145.82,.42,146.176,.05,146.422,.18,
            146.82,1,147.047,.89,147.343,.66,147.55,.73,148.234,.02)
    f=r.patch((218,298,839,784),6)
    x,y=f.x,f.y
    cradle=ramp(353,430,y+.32*(x-396))*ramp(732,650,y)
    cradle*=ramp(782,642,x)*ramp(717,563,x-.53*(y-468))
    arm=ramp(437,583,y)*ramp(761,668,y)*ramp(773,647,x)
    fore=ramp(757,564,x-.41*(y-582))
    pin=ramp(383,417,x+1.02*(y-427))
    h=np.maximum(cradle,arm)*pin
    f.pose(close,13.3*h,-(7.4+4.3*fore)*h)
    # Aimed at the star, not at the camera. The root of his head
    # stays inside the red collar. He follows the flick a moment late.
    lift=C(145.22,-.26,145.81,.2,146.32,.37,146.79,-.46,
           147.166,.23,147.49,.44,147.73,.96,147.846,.77,148.034,-.61,148.21,-.37,148.411,-.45)
    mask=ramp(367,420,y)*ramp(555,502,y)*ramp(341,382,x)*ramp(573,505,x)*pin
    hinge(f,469,510,mask,4.28,lift)
    f.pose(lift,-2.2*mask,.61*mask)
    # Far paw softens on her thumb. The nearer ear flicks on release.
    m=bell(x,y,389,540,55,49)
    sink=C(145.29,0,145.58,.38,146.24,-.32,146.671,.13,146.932,.91,
           147.26,.32,147.64,-.64,147.91,.55,148.3,0)
    f.pose(sink,1.2*m,3.1*m)
    ear=bell(x,y,495,423,49,61)
    flick=C(145.26,0,145.97,.25,146.733,-.21,147.09,.03,147.433,-.15,
            147.59,1.,147.716,-.29,147.879,.18,148.181,.02)
    hinge(f,489,458,ear,8.01,flick)
    f.pose(lambda t:flick(t-.081),1.8*ear,.45*ear)
    # Keep a triangle of sky above the kitten's nose. The near rim
    # of this cuff is inked on the arm plate.
    f=r.patch((314,337,446,492),3)
    rim=ramp(357,411,f.y)*ramp(444,430,f.y)*ramp(406,386,f.x)
    f.pose(lambda t:1.,0.*rim,-5.8*rim)
    # Counterturn in the loose sleeve. Keep the far arm flush at its cuff.
    f=r.patch((472,240,884,653),8)
    m=bell(f.x,f.y,641,449,152,169)
    hinge(f,685,421,m,-2.58,close)
    f.pose(close,3.3*m,1.1*m)

def rig(r,n):
    face(r,n)
    if n=='peace':
        from sunwink import cheeks
        cheeks(r)
    if n=='touch':pose_touch(r)
    if n=='swim':swim(r)
    if n=='finder':finger_and_camera(r)
    if n=='crown':crown(r)
    if n in ('hug','jump','snooze','mooncat'):kitten(r,n)
    if n=='print':
        # The print is held between the fingers and rotates rigidly around
        # the thumbnail. Neither hair nor head motion bends its top edge.
        f=r.patch((972,311,1519,997),8)
        m=ramp(1100,1193,f.x+.35*(f.y-480))*ramp(973,749,f.y)*ramp(391,454,f.y)
        study=C(94.59,.92,95.02,.57,95.56,-.68,95.83,-.55,96.12,-.76,96.42,.03,96.88,.69)
        hinge(f,1233,692,m,4.7,study)
    if n=='still':
        inhale=C(202.16,-.21,202.84,.73,203.23,1.,203.52,.89,203.96,.34,204.61,-.24,205.01,-.37,205.59,-.23,205.79,-.18)
        f=r.patch((93,555,1168,1254),10)
        chest=ramp(606,853,f.y)*ramp(1248,1011,f.y)
        f.pose(inhale,(f.x-601)*.013*chest,-13*chest)
    if n=='peace':
        f=r.patch((0,382,438,1021),6)
        m=ramp(923,681,f.y)*ramp(391,263,f.x)*ramp(375,507,f.y)
        salute=C(188.01,-.38,188.22,-.26,188.47,.56,188.68,.12,188.95,-.31,189.19,.52,189.5,.21,189.65,.18)
        hinge(f,287,836,m,6.34,salute)
