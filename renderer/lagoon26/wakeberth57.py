"""Pass the back of the pier on the ferry's true waterline.
The pier keeps the original camera, field and deck occlusion."""
from dataclasses import replace
from paper import *
from chine55 import Well
import swash55 as wake
import postmarks as pmk,shorefocus as shore,surf6_quay as board
from relay import pool,wavelet
pick=4
def clock(s):
    # 76 design pixels/s, 10 units/metre, 7.9 metres/s through the water.
    # Estimate the logged ocean time with a centred quadrature through
    # the yaw range. The shot begins with the flag just crossing the mat.
    mid=.129+1.56*.418
    step=.381*76./(.733*10.*7.9)
    x=(s-1.56)*step
    for _ in range(3):
        u=mid+x*.5
        x=(s-1.56)*step/cos(radians(21.-17.4*S(u,.0,3.4)))
    return mid+x
class Cutwater:
    def __init__(self,v,s):self.v=v;self.s=s
    def __getattr__(self,k):return getattr(self.v,k)
    def bar(self,x,y,w,a,c,h,*args,**kw):
        if w==263. and y==3. and x==-23.:return
        if a==0. and h==2.6 and 793.<y<851.:return
        if pick>=4 and h in (2.,3.,4.) and 777.8<y<865. and a==.0 and c in (C,L):
            # The ambient wind ripples die down just behind the propeller.
            d=x-(502.+76.*self.s)
            around=1.-S(abs(d+41.),129.,276.)
            if around>.0:
                alpha=args[0] if args else 1.
                away=.33+.67*S(abs(d+67.)*.22+abs(y-832.),21.,54.)
                if around<1.:self.v.bar(x,y,w,a,c,h,alpha*(1.-around))
                return wavelet(self.v,x,y,.66*w,1.32*h,c,alpha*away*around)
        return self.v.bar(x,y,w,a,c,h,*args,**kw)
def lantern(g,v,s):
    h=g.boat
    front=h.cabin
    def glazed(cv):
        front(cv)
        k=.83 if pick==5 else .49
        crest=1.747 if pick==5 else 1.14
        with cv.at():
            cv.c.concat(h.plane(14.))
            for j in range(4):
                x=-16.2+15.5*j
                t=crest-.089*j
                level=k*event(s,t-.41,.82)
                if level>.0:
                    cv.sq(x,-66.,7.4,7.68,0xffffe4ae,1.3,level)
                    pool(cv,x+.87,-66.,13.,14.,P,.429*level)
            cv.line(-32.47,-75.18,46.1,-75.18,0xffffd59d,1.76,.8*k)
        with cv.at():
            cv.c.concat(h.plane(18.))
            cv.line(-68.,-53.97,56.5,-53.97,0xffffce80,1.7,.74*k)
    h.cabin=glazed
    with v.at():
        for j in range(3):
            k=event(s,1.178-.092*j,.713) if pick==5 else event(s,.634-.067*j,.712)
            x=5.+12.*sin(4.9*s-.78*j)
            wavelet(v,x,19.6+j*5.82,15.4+j*1.4,4.4,0xffffd686,(.458-.1*j)*k)
def silver(v,x,y,w,h,c,a):
    if not isinstance(v,Cutwater) or pick<4:return before(v,x,y,w,h,c,a)
    nose=502.+76.*v.s
    k=1.-S(abs(y-761.),5.,34.)
    if w>=126. and k>.0:
        # A smooth fall-off steers the lower edge of the sun road past
        # the high corner of the pennant without a travelling halo.
        start=x-w
        dx=max(0.,nose+59.-start)
        reach=min(.71*w,.46*dx)
        x+=reach
        w-=reach
        a*=1.-.34*S(v.s,.91,2.42)
    else:
        a*=.41+.59*S(abs(x-nose)+abs(y-781.)*.8,50.,152.)
    return before(v,x,y,w,h,c,a)
def ferry(v,x,y,z,*args):
    if not pick or not isinstance(v,Cutwater):return saved(v,x,y,z,*args)
    s=v.s
    u=.129+.418*s if pick<=2 else clock(s)
    tilt=2.6*sin(s*3.9-.32)
    heave=4.*sin(s*4.1)/.733
    g=Well(u);F=wake.plans[13]
    if pick==1:tilt,heave=0.,0.
    elif pick==2:heave*=.685
    else:
        heave*=.836
        F=replace(F,wake=.846,length=15.465,width=.346,shade=.66,leap=4.32,ripples=.914,spray=.862)
    with v.at(x,y,z,-tilt):
        with v.at(.0,-heave):
            wake.reflection(v,g,F)
            wake.openwork(v,g,F)
            if pick>=5:lantern(g,v,s)
            g.hull(v)
            wake.curl(v,g,F)
def install():
    global saved,before
    if shore.boat is ferry:return
    old=board.original
    saved=shore.boat
    def scene(v,u,r=1.):
        if not pick or not 181.55<v.t<184.827:return old(v,u,r)
        return old(Cutwater(v,u),u,r)
    before=pmk.wavelet
    pmk.wavelet=silver
    board.original=scene
    shore.boat=ferry
