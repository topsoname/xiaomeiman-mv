"""The moon's last reflection travels with the vessel only as it comes
forward. Do not relight the earlier wide shot or the sky beyond the rim.
Use after nightquay + harbor6_cut or ns_scene, on their respective rolls.
"""
from paper import S, op, sk, WH, C, J, event, polygon, shape
from relay import pool
import starwell as jar
import numpy as np

START, END = 130.50, 132.996
STARS = 1.
LEVEL = .854
NIGHT = 0xff173261
BLUE = 0xff255093
SILVER = 0xffcdeafb
WARM = 0xffffd780


def rise(v):
    t = v.t
    if not START<t<END:
        return 0.
    return LEVEL*S(t,START,131.288)*(1.-S(t,132.787,END))


def tone(v, start, end, inks, k):
    p=sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeLinear([start,end],
        [op(col,a*k) for t,col,a in inks],[t for t,col,a in inks]))
    v.c.drawPaint(p)


def ribbon(v,k):
    # The same arc on the dry shoulder and the submerged wall. Fade
    # both ends while retaining the sharp rim of a drawn reflection.
    with v.at():
        v.clipshape(shape(
            (-112.,-157.),(-142.,-102.,-213.,-95.,-218.,-24.),
            (-214.,49.,-208.,176.,-203.,243.),
            (-193.,246.,-179.,238.,-176.,223.),
            (-174.,171.,-173.,57.,-174.,-26.),
            (-175.,-83.,-118.,-105.,-88.,-157.),()))
        tone(v,(0.,-157.),(0.,246.),[
            (0.,SILVER,.001),(.128,SILVER,.112),(.39,SILVER,.159),
            (.758,SILVER,.125),(.928,SILVER,.038),(1.,SILVER,.001)],k)


def wall(v, m, k):
    with v.at():
        v.clipshape(polygon(m.silhouette(6.)))
        with v.at(0.,0.,1.,m.angle):
            v.clip(-246.,-188.*m.k,492.,518.)
            tone(v,(-241.,0.),(242.,0.),[
                (0.,NIGHT,.35),(.027,J,.237),(.136,SILVER,.112),
                (.302,J,.013),(.703,BLUE,.031),(.914,NIGHT,.452),
                (.977,J,.147),(1.,J,.038)],k)
            ribbon(v,k)
            v.curve([(-132.,-150.),(-64.,-153.,67.,-153.,130.,-150.),
                (128.,-126.,-112.,-125.,-132.,-150.),()],NIGHT,0.,.318*k)
    # The crescent on the far rim is inside the ink and behind sparks.
    p=m.hoop(jar.LIP,jar.samples(3.85,5.48,42),-19.)+m.axis(0.,2.63)
    v.poly(p,J,2.71,.421*k)


def liquid(v, m, section, k):
    back,front=section
    with v.at():
        v.clipshape(polygon(m.silhouette(jar.INNER)))
        with v.at():
            # Extend along gravity. The bottom and two tangent points
            # are allowed to rotate past the initial framing rectangle.
            v.clipshape(polygon(np.vstack([(-633.,front[0,1]),front,
                (634.,front[-1,1]),(634.,627.),(-633.,627.)])))
            y=float(m.h)
            tone(v,(0.,y),(0.,390.),[
                (0.,SILVER,.36),(.131,BLUE,.053),(.40,BLUE,.197),
                (.852,BLUE,.462),(1.,NIGHT,.513)],k)
            with v.at(0.,0.,1.,m.angle):
                tone(v,(-236.,0.),(236.,0.),[
                    (0.,NIGHT,.507),(.056,NIGHT,.254),(.125,J,.188),
                    (.215,SILVER,.055),(.523,BLUE,.021),(.867,BLUE,.146),
                    (.959,NIGHT,.293),(1.,NIGHT,.431)],k)
                ribbon(v,k)
            v.poly(m.hoop(272.,jar.samples(.54,2.69,60),-17.),
                   SILVER,5.85,.282*k)
        with v.at():
            v.clipshape(polygon(np.vstack([back,front[::-1]])))
            tone(v,(float(back[0,0]),0.),(float(back[-1,0]),0.),[
                (0.,BLUE,.45),(.125,WH,.188),(.437,SILVER,.113),
                (.675,SILVER,.074),(.924,BLUE,.221),(1.,BLUE,.371)],k)
            # The fragment of moon on the surface moves relative to
            # the cast of the jar, staying level as the shoulder rolls.
            lean = S(-m.angle,5.,40.)
            band = front*.533+back*.467
            px = -.158+.35*lean
            x = px*484.+(band[0,0]+band[-1,0])*.5
            y = float(np.interp(x,band[:,0],band[:,1]))
            pool(v,x,y,86.,21.,WH,.296*k)
            # The base animation has a pearl streak on the right.
            # Let the traveling streak narrow into it as the jar rolls.
            fuse = S(float(band[5*len(band)//9,0])-x,29.,75.)
            if fuse>.001:
                xx = np.linspace(x-34.*fuse,x+34.*fuse,35)
                run = np.column_stack([xx,np.interp(xx,band[:,0],band[:,1])])
                v.poly(run,WH,3.7,.616*fuse*k)


def suspended(v,m,x,y,r,scale,i,k):
    if i not in (1,3,5) or scale<.02:
        return
    t=v.t
    # Only the three existing points of gold catch the light. The
    # sparkle coming from the moon has a separate cue in harbor6_honey.
    end={3:jar.SEND[3],1:jar.SEND[4],5:jar.SEND[5]}[i]
    comes=event(t,end-.442,.294)
    z=scale*S(t,131.,131.421)*k*STARS
    if z<.001:
        return
    with v.at():
        v.clipshape(polygon(m.silhouette(jar.INNER+3.)))
        pool(v,x,y,1.934*r,1.571*r,WARM,(.197+.241*comes)*z)
        pool(v,x,y,1.02*r,1.03*r,C,(.259+.213*comes)*z)


def ascent(v,q,k):
    for j,(when,i) in enumerate(zip(jar.SEND,(3,5,1,3,1,5))):
        age=q.t-when
        if not -.23<age<.112:
            continue
        x,y=jar.outpath(q,when,i,0.,j*3,.284)
        z=event(age,-.23,.342)*k*STARS
        if z<.001:
            continue
        # The main sparkle is in focus. Let its warm return soften
        # across the water first, and leave its two small echoes clear.
        with v.at():
            v.clipshape(polygon(q.m.silhouette(jar.INNER)))
            pool(v,x,y,69.,68.,WARM,.264*z)
            pool(v,x,y,37.,32.,C,.221*z)


def tie(v,m,angle,tab,k):
    x,y=m.hoop(-166.,.48,1.)
    with v.at():
        v.clipshape(polygon(m.silhouette(5.)))
        with v.at(x+5.1,y+7.5,1.,angle):
            with v.at(0.,54.,1.,tab):
                v.curve([(-40.,-9.),(-28.,-21.),(28.,-21.),(40.,-9.),
                    (40.,90.),(40.,96.,35.,96.),(-35.,96.),(-40.,96.,-40.,90.),
                    ()],NIGHT,0.,.324*k)


def install():
    if getattr(jar,'_bay7_moon',False):
        return
    jar._bay7_moon=True
    body, lights, fly, face=jar.fluid,jar.drift,jar.exhale,jar.shine
    def wet(v,m,t,impact=0.,night=False):
        k=rise(v) if night else 0.
        if k>.001:
            wall(v,m,k)
        section=body(v,m,t,impact,night)
        if section is not None and k>.001:
            liquid(v,m,section,k)
        return section
    def nightlight(v,m,t,i,x,y,r,a=1.):
        k=rise(v)
        if k>.001:
            suspended(v,m,x,y,r,a,i,k)
        return lights(v,m,t,i,x,y,r,a)
    def leave(v,q):
        k=rise(v)
        if k>.001 and STARS:
            ascent(v,q,k)
        return fly(v,q)
    def wallfront(v,m,t,night=False,sway=-15.,tab=-10.):
        k=rise(v) if night else 0.
        if k>.001:
            tie(v,m,sway,tab,k)
        out=face(v,m,t,night,sway,tab)
        if k>.001:
            v.poly(m.hoop(-205.,jar.samples(.362,.948,23),17.),
                   J,5.05,.464*k)
            v.poly(m.hoop(-205.,jar.samples(2.415,2.792,25),18.),
                   WH,6.2,.697*k)
        return out
    jar.fluid,jar.drift,jar.exhale,jar.shine=wet,nightlight,leave,wallfront
