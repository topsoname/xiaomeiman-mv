"""A single warm brush of starlight on the existing raised shutter bevels.
Independent of conch20_aperture. Neither painter changes the world, cutout,
clock, geometry, perspective or exposure. Cape07, after ns_scene+clarity28.
"""
from math import exp
from paper import S,C,P,event
from relay import pool
import ns_harbor as night
import rooflight as roof
APRICOT=0xffffcc83
BISQUE=0xffffdfa0
IVORY=0xffffeabe
SILK=0xfffff4d1

def _tip(v,right,y,length,w,col,a):
    if a<=.001 or length<=.03:return
    with v.at(right-length,y):
        v.curve([(.0,.0),(.35*length,-w*.49,.82*length,-w*.52,length,-w*.43),
                 (length,w*.42),(.69*length,w*.53,.54*length,w*.48,.0,.0),()],col,0.,a)

def _hold(t,start,attack,rest,stop):
    return S(t,start,attack)*(1.-S(t,rest,stop))

def _bevels(v,wave,wing,y):
    # Delayed by distance to the key. No free-floating rays or extra stars.
    for j in range(6):
        yy=-275.+64.*j
        gap=abs(yy-y)
        u=wave-133.804-.032*(gap/64.)
        weight=exp(-((yy-y)/116.)**2)*wing
        alpha=_hold(u,.0,.128,.161,.431*.969+.066)*weight
        if alpha<.002:continue
        far=S(u,.019,.329)
        spread=7.+far*201.
        radius=(spread+100.)**2-(1.18*gap)**2
        if radius<=9801.:continue
        length=min(220.,radius**.5-99.)
        if length<.4:continue
        alpha*=S(length,.0,24.)
        flux=1.-.358*far
        end=254.5
        h=23.*flux
        with v.at(end-length,yy):
            v.curve([(0.,0.),(length,0.),(length,h),
                     (.73*length,h*.81,.38*length,h*.19,0.,0.),()],APRICOT,0.,alpha*.485)
        _tip(v,end,yy+.7,length,7.86*flux,BISQUE,.921*alpha)
        _tip(v,end,yy+.1,length*.72,3.71*flux,C,.935*alpha)
        _tip(v,end,yy-.92,length*.945,2.81*flux,IVORY,.778*alpha)
        v.line(end,yy+.1,end,yy+19.*flux,APRICOT,2.76,.47*alpha)

def _brush(v,t,side,theta):
    lamp=_hold(t,133.736,133.926,134.039,134.549)
    if lamp<.0001:return
    x=roof.WIDTH
    y=roof.YKEY
    wave=t-(.025 if side==1 else .0)
    wing=1.-S(theta,.141,.95)
    reflect=_hold(wave,133.75,133.937,134.004,134.496)*wing
    star=event(wave,133.756,.379)
    pool(v,x+6.,y,227.,261.,P,lamp*.267)
    pool(v,x-11.,y,154.,178.,APRICOT,reflect*.226)
    pool(v,x-32.,y,91.,112.,IVORY,.127*star)
    v.path(roof.CLIP,C,7.5+2.*star,.83*lamp)
    _bevels(v,wave,wing,y)
    # The brass catches the light only after the starlight arrives.
    travel=S(wave,133.828,134.029)
    if travel>.0:
        yy=roof.K2+113.*travel
        warm=_hold(wave,133.823,133.96,134.047,134.369)*.784
        if warm>.001:
            v.line(x-2.76,roof.K2,x-2.76,yy,IVORY,4.56,warm)
            pool(v,x-2.,yy,20.,43.,APRICOT,.32*warm)
    touch=_hold(wave,133.824,133.992,134.09,134.442)*wing
    if touch>.001:
        a=touch*.856
        pool(v,305.,73.,39.,56.,P,.473*a)
        v.dot(305.,73.,11.82,SILK,a)
        v.dot(305.,73.,22.65,P,.491*a,1.73)

def install():
    original=night.Louver.face
    if getattr(original,'_afterlight',False):return
    def face(self,v,side,theta,front,i):
        if i!=3 or not front or not 133.712<=self.t<134.592:
            return original(self,v,side,theta,front,i)
        # Replace the one existing spill pass; don't stack it over the old pass.
        roof.Lens.face(self,v,side,theta,front,i)
        with v.at():
            v.c.concat(self.matrix(theta,side,roof.THICK))
            v.clip(.0,-roof.HEIGHT,roof.WIDTH,2.*roof.HEIGHT)
            v.clipshape(roof.CLIP,True)
            _brush(v,self.t,side,theta)
    face._afterlight=True
    night.Louver.face=face
