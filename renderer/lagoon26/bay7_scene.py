"""The first exposure of the moon jar, in daylight.

Install after stitch_cut. Reuse the live side profile and both edges of the
moving water plane. The night jar, lyric layer, Iris and shutter stay local
to their existing shots.
"""
from math import cos, sin
import numpy as np
import seaglass as glass
from paper import op, sk, S, WH, C, J, event, polygon
from relay import pool

START, END = 104.292, 106.491
ECHO = 1.
GROUND = 1.
AZURE = 0xff467acc
MILK = 0xffcceaff
BUTTER = 0xffffd47c


def wash(v, start, finish, layers, amount):
    if amount < .001:
        return
    brush = sk.Paint(AntiAlias=True)
    brush.setShader(sk.GradientShader.MakeLinear([start, finish],
        [op(ink, weight*amount) for k, ink, weight in layers],
        [k for k, ink, weight in layers]))
    v.c.drawRect(sk.Rect.MakeLTRB(-262.,-245.,262.,330.),brush)


def echo(t):
    # Let each of the three points of gold brighten in the water first.
    # The later glint is a small echo on the floor of the vessel.
    return sum(.97*event(t,glass.CONTACT[i]+.035,.301)
               for i in (1,3,5))*ECHO


def base(v, m, t, a):
    # The contact is cut out by the jar's own envelope. A transparent
    # object casts two cooler edges and sends a warm patch between them.
    a *= GROUND*(1.-S(t,106.12,106.323))
    if a<.001:
        return
    fill = m.fill/glass.FRACTION
    bounce = echo(t)
    with v.at():
        v.clipshape(polygon(m.silhouette()), True)
        pool(v,7.,326.,218.,30.,AZURE,.277*a)
        v.curve([(-193.,300.),(-154.,287.,131.,284.,184.,302.),
             (221.,322.,177.,340.,76.,345.),(-54.,351.,-211.,330.,-193.,300.),
             ()],0xff74acec,0.,(.171+.153*fill)*a)
        v.curve([(-179.,313.),(-114.,316.,20.,317.,171.,309.),
             (146.,344.,-103.,342.,-179.,313.),()],AZURE,0.,.315*a)
        pool(v,90.,334.,116.,23.,BUTTER,(.29+.25*fill+.26*bounce)*a)
        v.curve([(-3.,340.),(59.,338.,108.,332.,189.,314.),
             (165.,330.,100.,345.,-3.,340.),()],C,0.,(.73+.26*bounce)*a)
        v.curve([(85.,345.),(141.,341.,184.,324.,194.,318.),
             (188.,331.,151.,344.,85.,345.),()],C,0.,.832*a)


def glasswall(v, m, t, a):
    # Leave the central column clear for the falling keepsakes. Narrow
    # blue reflections follow the outer tangent of the two shoulders.
    with v.at():
        v.clipshape(polygon(m.silhouette(5.)))
        v.clip(-248.,-192.,496.,522.)
        wash(v,(-243.,0.),(243.,0.),[
            (0.,AZURE,.39),(.045,J,.43),(.09,MILK,.34),(.155,WH,.36),
            (.345,WH,.12),(.647,BUTTER,.083),(.785,MILK,.12),
            (.89,J,.369),(.961,AZURE,.415),(1.,MILK,.13)],a)
        wash(v,(0.,-188.),(0.,298.),[
            (0.,AZURE,.354),(.095,MILK,.231),(.21,MILK,.02),
            (.645,C,.094),(.958,J,.247),(1.,AZURE,.402)],a)
        v.curve([(-212.,-32.),(-202.,-95.,-133.,-108.,-117.,-155.),
            (-88.,-145.),(-125.,-107.,-158.,-95.,-165.,-41.),
            (-161.,202.),(-200.,227.),(-183.,108.,-182.,21.,-212.,-32.),()],
            WH,0.,.453*a)
        v.curve([(107.,-153.),(126.,-152.),(153.,-97.,215.,-101.,225.,-47.),
            (238.,6.,225.,137.,208.,190.),(193.,67.,211.,-41.,175.,-81.),
            (142.,-105.,111.,-129.,107.,-153.),()],J,0.,.289*a)
        v.curve([(-132.,-152.),(-64.,-155.,67.,-155.,130.,-152.),
            (128.,-123.,-112.,-121.,-132.,-152.),()],AZURE,0.,.137*a)
        v.poly(m.hoop(280.,glass.samples(.55,2.761,60),-22.),
               MILK,10.,.632*a)
    # A blue crescent on the far cut edge. No ink crosses the near one.
    v.poly(m.hoop(-218.,glass.samples(3.819,5.671,46),-18.)+m.axis(0.,2.82),
        AZURE,2.57,.618*a)


def water(v, m, wet, t, a):
    if not wet.liquid or wet.grow < .81:
        return
    q = S(wet.grow,.81,1.)*S(wet.depth,12.,45.)*a
    wetness = min(1.,m.fill/glass.FRACTION)
    blue = 0xff2a62bb
    bounce = echo(t)
    for back, front in wet.section():
        if len(front)<5:
            continue
        with v.at():
            v.clipshape(polygon(m.silhouette(10.)))
            with v.at():
                v.clipshape(polygon(np.vstack([front,(305.,382.),(-305.,382.)])))
                wash(v,(0.,float(m.h)),(0.,306.),[
                    (0.,MILK,.522),(.191,WH,.102),(.47,blue,.056),
                    (.905,blue,.343),(1.,blue,.47)],q)
                wash(v,(-237.,0.),(237.,0.),[
                    (0.,blue,.677),(.049,blue,.422),(.206,C,.04),
                    (.59,MILK,.048),(.844,blue,.211),(.944,blue,.528),
                    (1.,C,.348)],q)
                v.curve([(-214.,-3.),(-131.,0.),(-149.,281.),(-171.,303.),
                    (-203.,300.),(-178.,108.,-203.,40.,-214.,-3.),()],
                    WH,0.,.135*q)
                v.curve([(-236.,252.),(-214.,293.,-67.,292.,195.,271.),
                    (157.,302.,-60.,330.,-236.,252.),()],MILK,0.,.198*q)
                v.poly(m.hoop(270.,glass.samples(.48,2.628,83),-16.),
                       MILK,6.06,.407*q)
                if ECHO:
                    pool(v,80.,273.,121.,45.,BUTTER,
                         (.093*wetness+.172*bounce)*q*ECHO)
            with v.at():
                v.clipshape(polygon(np.vstack([back,front[::-1]])))
                wash(v,(-229.,0.),(221.,0.),[
                   (0.,AZURE,.49),(.128,WH,.37),(.343,WH,.055),
                   (.671,WH,.241),(.864,MILK,.139),(1.,AZURE,.464)],q)
                if ECHO:
                    # The returning light is broken by the near half of
                    # the moving meniscus, away from the impact lane.
                    f=.36+.09*sin(5.4*(t-104.82))
                    paths=back*(1.-f)+front*f
                    x=-150.+27.*cos(6.51*(t-104.82))
                    w=.726+.111*sin(t*5.1)+.28*bounce
                    y=float(np.interp(x,paths[:,0],paths[:,1]))
                    pool(v,x,y,73.*w,21.,BUTTER,
                         (.195+.313*bounce)*q*ECHO)
                    idx=np.abs(paths[:,0]-x)<31.*w
                    if idx.sum()>1:
                        v.poly(paths[idx],C,3.94,(.66+.24*bounce)*q*ECHO)


def keepsake(v, m, t, i, a):
    age=t-glass.CONTACT[i]
    if age<0. or ECHO<.001:
        return
    x,y,r=glass.position(m,t-glass.CONTACT[0],i,age)
    z=S(age,0.,.095)*a*ECHO
    with v.at():
        v.clipshape(polygon(m.silhouette(glass.INNER)))
        if glass.TYPES[i]==1:
            w=event(age,-.026,.234)
            pool(v,x,y,83.,63.,BUTTER,(.196+.337*w)*z)
            pool(v,x,y,46.+10.*w,42.+16.*w,C,(.241+.294*w)*z)
        else:
            pool(v,x+4.,y+10.,r*1.44,r*1.35,0xff204caa,.429*z)


def tab(v, m, t, sway, angle, a):
    # Reuse the real attachment point and both angles, as the tie
    # rocks independently of the small paper seal.
    x,y=m.hoop(-166.,.48,1.)
    with v.at():
        v.clipshape(polygon(m.silhouette(6.)))
        with v.at(x+5.6,y+7.9,1.,sway):
            with v.at(0.,54.,1.,angle):
                v.curve([(-40.,-9.),(-28.,-21.),(28.,-21.),(40.,-9.),
                    (40.,90.),(40.,96.,35.,96.),(-35.,96.),(-40.,96.,-40.,90.),
                    ()],0xff346eae,0.,.223*a)


def gleam(v, m, t, a):
    v.poly(m.hoop(-205.,glass.samples(.345,.901,23),17.),J,5.33,.61*a)
    v.poly(m.hoop(-200.,glass.samples(.312,.719,20),17.),J,3.2,.365*a)
    v.poly(m.hoop(-205.,glass.samples(2.412,2.801,25),18.),MILK,7.8,.86*a)
    if ECHO:
        s=event(t,104.476,.41)
        b=echo(t)
        th=2.105-.362*S(t,104.471,104.816)
        x,y=m.hoop(-218.,th,19.)
        pool(v,x,y,57.,20.,BUTTER,(.439*s+.21*b)*a*ECHO)
        v.poly(m.hoop(-211.1,glass.samples(th-.179,th+.162,18),17.),
               WH,3.86,(.863*s+.424*b)*a*ECHO)
        v.poly(m.hoop(-206.,glass.samples(th-.148,th+.126,19),17.),
               BUTTER,5.61,(.494*s+.4*b)*a*ECHO)


def daylight(v,x,y,scale,t,first,mode):
    # Two eases meet the host glint. Leave the very last, already small
    # reflection entirely to the host when it becomes the blue syllable.
    a=S(t,START,104.552)*(1.-S(t,106.307,106.533))*(1.-S(t,106.415,END))
    m=glass.daystate(t)
    wet=glass.Pool(m,t,glass.CONTACT,glass.LANES)
    with v.at(x,y,scale):
        base(v,m,t,a)
        glass.jarwall(v,m)
        glasswall(v,m,t,a)
        wet.body(v)
        water(v,m,wet,t,a)
        for i, at in enumerate(glass.CONTACT):
            if -.012<t-at<.319:
                for jet in glass.trails(i):
                    jet.draw(v,wet,mode)
        for i in range(len(glass.CONTACT)):
            if first or i:
                keepsake(v,m,t,i,a)
                glass.charm(v,m,t,i)
        sway, angle=glass.swing(t)
        tab(v,m,t,sway,angle,a)
        glass.shine(v,m,t-glass.CONTACT[0],False,sway,angle)
        gleam(v,m,t,a)


def install():
    if getattr(glass,'_bay7_scene',False):
        return
    glass._bay7_scene=True
    master=glass.collect
    def expose(v,x,y,scale,t,first=True,mode=1):
        if mode==1 and START<t<END:
            return daylight(v,x,y,scale,t,first,mode)
        return master(v,x,y,scale,t,first,mode)
    glass.collect=expose
