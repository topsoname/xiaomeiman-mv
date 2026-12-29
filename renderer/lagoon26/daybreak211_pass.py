"""The keeper's light across the bay, behind the girl's approaching hand.

Append after SunGate54_02, Daywater53_03, Daywater53_04. Reuse the harbour
tower and its revolving glazing in the existing, undisturbed dawn camera.
"""
from functools import wraps
from math import sin, cos, atan2, degrees
from paper import S, sk, rect4, C, WH
from relay import pool, wavelet
from cape28 import Lantern
import sunroad

def map_basis(q,az,z,height):
    x=z*(az-960.)/q.f
    foot=q.point(x,z)
    needle=q.point(x,z,-height)
    line=needle-foot
    roll=degrees(atan2(line.real,-line.imag))
    return foot,abs(line)/251.,roll

def chroma(keep,tint,sat):
    vals=[]
    for i,shift in enumerate([16,8,0]):
        for j,w in enumerate([.2126,.7152,.0722]):
            vals.append(keep*((1.-sat)*w+sat*(i==j)))
        vals.extend([.0,(1.-keep)*((tint>>shift)&255)/255.])
    vals.extend([0.,0.,0.,1.,0.])
    return sk.ColorFilters.Matrix(vals)

def beam(v,l,k):
    if k<.0001:return
    x,y=l.pivot
    s=l.flash
    x*=.78
    with v.at(x,y):
        pool(v,0.,0.,136.,113.,0xffffbf78,.29*k*s)
        pool(v,0.,0.,78.,64.,0xffffedb6,.39*k*s)
        pool(v,0.,0.,34.,29.,0xfffff2d6,.83*k*s)
        v.oval(0.,0.,61.*s,4.77,C,.83*k*s)
        v.dot(0.,0.,9.5*s,WH,.92*k*s)

def footing(v):
    # The waterline is horizontal. The edge of the longer breakwater
    # foreshortens as seen along the bay from much farther inland.
    v.poly([(-92.,188.),(-58.,154.),(-2.,149.),(69.,173.),(89.,178.),(96.,185.),
            (36.,187.),(-52.,188.)],0xff1c3059)
    v.poly([(-40.,160.),(-52.,162.),(-78.,174.),(-38.,169.),(-15.,165.)],0xff2f4679)
    v.poly([(10.,161.),(32.,162.),(73.,172.),(36.,167.)],0xff274279)
    v.line(34.,163.,49.,166.,0xfff1bb93,1.29,.76)

def water(v,l,offset,level):
    # Project the mirrored lantern, then break the light in the same breeze
    # as the fine offshore ripples. Keep the water unbroken in front.
    t=l.t
    pool(v,-2.,192.,94.,9.2,0xff21458e,.446)
    pool(v,-7.,206.,62.,26.,0xff2456a8,.188)
    d=offset.imag
    for i,ink in enumerate((0xff284a88,0xff283867,0xff355890,0xffffebd0,C,0xfff8755a,
                        0xffee7667,0xff436390,C,0xff345487,0xff426083)):
        k=2.714*t+i*4.374
        f=.049*i+.019
        x=(5.7+2.24*i)*cos(.8031*k)+offset.real*f
        y=188.+d*f+1.33*sin(k)
        strength=(.46+.222*cos(k))*(.811-.049*i)
        wavelet(v,x,y,24.+10.*cos(k*1.32),5.1+1.141*sin(k*1.47),ink,strength)
    for i in range(3):
        k=3.71*t+4.02*i
        wavelet(v,-51.+i*51.+8.*cos(k),188.7+1.06*sin(k*.81),19.7+7.31*cos(k*1.07),
                    2.51,0xffd9e2f5,.36+.213*sin(k*.93))
    a=level*l.onwater
    if a<.003:return
    pool(v,offset.real*.83,188.+d*.81,33.,.376*d,0xffffca72,.252*a)
    for i in range(7):
        phase=3.33*t+i*2.61
        f=.564+.081*i
        wavelet(v,offset.real*f+(8.4+i)*sin(phase),188.+f*d+3.77*cos(phase*.727),
                13.+7.*sin(phase*1.213),4.11+1.43*cos(phase),WH,a*(.514+.218*cos(phase*.97)))

def far_light(v,q):
    # Project the base and cap separately. Keep the breakwater on the
    # water plane, converging only the verticals in the pitched lens.
    f=q.t*60.
    a,z,h=513.1,264.,21.12
    k,col,sat=.704,0xffbed0dd,.995
    amp,peak,fall,focus,level=1.417,978.1,.115,1.21,1.112
    pt,w,roll=map_basis(q,a,z,h)
    # Use a continuous part of the earlier calibrated turn, with one
    # broad pass as the open ocean comes into view.
    l=Lantern('harbour',(293.66+f-peak)/60.)
    reflection=(q.point(z*(a-960.)/q.f,z,h*188./251.)-pt)/w
    to_hand=S(f,1008.,1046.)
    with v.at(pt.real,pt.imag,w):
        v.c.translate(0.,-188.)
        paint=sk.Paint(Alpha=255)
        if to_hand*focus>.023:
            sigma=to_hand*focus/w
            paint.setImageFilter(sk.ImageFilters.Blur(sigma,sigma,sk.TileMode.kDecal))
        v.c.saveLayer(rect4(-176.,-154.,353.,641.),paint)
        water(v,l,reflection,level)
        p=sk.Paint(ColorFilter=chroma(k-to_hand*fall,col,sat),Alphaf=1.)
        v.c.saveLayer(rect4(-115.,-90.,255.,289.),p)
        footing(v)
        with v.at(0.,188.,1.,roll):
            v.c.translate(0.,-188.)
            l.tower(v)
        v.c.restore()
        with v.at(0.,188.,1.,roll):
            v.c.translate(0.,-188.)
            beam(v,l,amp)
        v.c.restore()

def through_glass(v,q):
    # The lens edge travels past the tower between frames 931 and 936.
    # Keep diffusion for the next few frames while the edge clears the sky.
    weight=S(q.t*60.,930.12,943.38)
    if weight>=1.:
        return far_light(v,q)
    paint=sk.Paint(Alphaf=.437+.563*weight)
    blur=2.426*(1.-weight)
    if blur>.023:
        paint.setImageFilter(sk.ImageFilters.Blur(blur,blur,sk.TileMode.kDecal))
    v.c.saveLayer(sk.Rect.MakeLTRB(117.,372.,409.,786.),paint)
    try:
        far_light(v,q)
    finally:
        v.c.restore()

def install():
    prior=sunroad.sea
    if getattr(prior,'_daybreak211',False):return

    @wraps(prior)
    def sea(v,q,e):
        prior(v,q,e)
        # Start under the edge of the camera lens. Leave the set while
        # the wrist still covers the last tip of the jetty.
        if 929.81<q.t*60.<1061.38:
            through_glass(v,q)

    sea._daybreak211=True
    sunroad.sea=sea
