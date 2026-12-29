"""A point-of-view reverse through her finder, from palms to the backs of her hands.

Append after the physical reel spec on SoftEye70_02, SunDial68_01 and
StoryLight62_01–02. The portrait, solar disc, reflected glints, lyrics,
lighthouse and shutter times stay on their own clocks.
"""
from contextvars import ContextVar
from contextlib import contextmanager
from functools import wraps
from copy import copy
import numpy as np
from paper import S,N,P,sk,shape,lerp,mix
from reflection import density
from relay import pool
import daygate26 as gate
import throughhands as view
from dayframe26 import shade
projection=ContextVar('quay242',default=None)


def reach(ops):
    # In her view the upper (left) index points to screen right. The three
    # knuckles arc away from the index along the far edge of the hand.
    return [(884.,337.),(914.,361.,942.,393.,968.,424.)]+ops[2:7]+[
        (1005.,306.,983.,276.,952.,254.),
        (903.,218.,869.,194.,827.,190.),
        (801.,187.,776.,187.,759.,190.),
        (739.,194.,731.,207.,728.,219.),
        (710.,221.,700.,237.,698.,251.),
        (684.,256.,677.,273.,681.,290.),
        (643.,295.,615.,299.,575.,303.)]+ops[14:-2]+[
        (852.,330.,868.,324.,884.,337.),()]

def frame(ops):
    # The inner arch is broad at the thumb base, then tapers into the forearm.
    x=8.25
    return [(220.-x,685.),(249.-x,652.,265.-x,638.,273.-x,614.),
            (281.-x,590.,283.-x,559.,300.,545.),
            (306.,539.,310.,535.,316.,532.),
            (316.,516.,323.,502.,339.,500.),
            (348.,480.,360.,475.,378.,481.),
            (397.,470.,417.,367.,423.8,334.)]+ops[6:8]+[
            (425.,524.,428.,539.,433.82,555.4)]+ops[9:13]+[
            (415.,643.,380.+x,654.,349.+x,681.),
            (308.+x,716.,261.+x,768.,237.,827.),
            (200.,951.,181.,1062.,115.,1176.),(-101.,1073.),
            (30.,916.,143.,782.,220.-x,685.),()]

def ridges(v,j,k):
    ink=mix(0xff844c3c,N,.94)
    if not j:
        lines=[
          [(681.,289.),(691.,285.,706.,284.,717.,288.),(703.,287.,692.,289.,680.,293.),()],
          [(698.,251.),(709.,247.,724.,247.,738.,252.),(719.,249.,707.,252.,697.,255.),()],
          [(728.,217.),(738.,214.,751.,213.,763.,219.),(748.,216.,737.,218.,726.,221.),()],
          [(890.,294.),(882.,297.,877.,300.,870.,309.),(875.,298.,884.,294.,890.,294.),()]]
        soft=[[(732.,270.),(753.,266.,772.,263.,790.,263.),(771.,265.,751.,269.,732.,270.),()],
          [(756.,234.),(777.,228.,794.,228.,820.,234.),(791.,230.,776.,231.,756.,234.),()]]
    else:
        lines=[
          [(377.,480.),(389.,483.,398.,492.,400.,503.),(396.,496.,384.,486.,374.,483.),()],
          [(339.,499.),(352.,497.,365.,508.,370.,519.),(358.,510.,349.,502.,337.,502.),()],
          [(315.,532.),(327.,530.,340.,537.,343.,549.),(337.,541.,324.,535.,311.,535.),()],
          [(337.,652.),(349.,650.,356.,643.,360.,640.),(357.,647.,350.,650.,337.,652.),()]]
        soft=[[(393.,513.),(390.,527.,382.,541.,371.,552.),(379.,539.,386.,526.,393.,513.),()],
            [(336.,577.),(329.,589.,320.,607.,306.,615.),(321.,602.,328.,587.,336.,577.),()]]
    for p in lines:v.curve(p,ink,.0,k)
    for p in soft:v.curve(p,0xff945e52,.0,.42*k)

def upper_ink(v,b,k):
    ridges(v,0,k)
    v.curve([(633.,302.2),(639.,304.,640.,309.,638.,312.),(637.,306.,636.,305.,633.,302.2),()],0xffbd755b,.0,.68*k)
    v.curve([(594.,308.),(597.,312.,596.,320.,596.,321.5),(592.,317.,594.,313.,594.,308.),()],0xffbe6d53,.0,.64*k)
    p=[(561.,314.),(566.,309.,576.,308.,584.,309.),(589.,311.,590.,319.,586.,321.),
         (577.,323.,568.,323.,562.,320.),(560.,319.,560.,316.,561.,314.),()]
    nail(v,p,k)
    nail(v,b.path([(773.,465.),(773.,460.,780.,455.,787.,455.),(789.,466.,788.,476.,784.,479.),(777.,478.,773.,471.,773.,465.),()]),.68*k)

def lower_ink(v,b,k):
    ridges(v,1,k)
    v.curve([(416.,407.),(423.,407.,429.,411.,437.,414.),(426.,415.,421.,411.,416.,407.),()],0xffaf6758,.0,.54*k)
    v.curve([(422.,369.),(427.,373.,435.,373.,443.,372.),(435.,376.,428.,375.,422.,369.),()],0xffaf6955,.0,.64*k)
    nail(v,[(427.,353.),(427.,345.,429.,331.,433.,329.),(439.,327.,442.,331.,443.,339.),(444.,346.,444.,351.,442.,357.),(436.,358.,431.,357.,427.,353.),()],k)
    nail(v,b.path([(561.,585.),(567.,583.,581.,587.,584.,594.),(584.,599.,578.,601.,570.,600.),(565.,599.,562.,594.,561.,585.),()]),.68*k)

def nail(v,p,k):
    v.curve(p,0xffffdfcb,0.,k*.816)
    v.curve(p,0xffbe7556,1.05,k*.662)

def draw_thumb(pose,ops,delta):
    # Ease the right thumb open, turning both phalanges at the saddle joint.
    b=copy(pose[1])
    angle=np.radians(delta)
    c,s=np.cos(angle),np.sin(angle)
    rot=np.array([[c,-s],[s,c]])
    b.upper,b.lower=rot@b.upper,rot@b.lower
    outline=b.path([(445.,582.,463.,582.,501.,578.2),
       (537.,574.8,569.,575.9,585.,588.7),
       (594.,596.2,590.,607.6,575.5,608.),
       (540.,608.7,489.,606.6,456.,623.4)])
    return (pose[0],b),ops[:9]+outline+ops[13:]

def back(v,j,pose,ops,sea,light,k):
    b=pose[j]
    hull=(reach,frame)[j](ops)
    v.curve(hull,gate.hand.CREAM)
    with v.at():
        v.clipshape(shape(*hull))
        # The sea only tints the back of the wrist. Keep the silhouette quiet.
        if j:
            shade(v,[(345.,500.),(331.,516.,328.,537.,323.,544.),(300.,554.,303.,582.,285.,616.),
              (264.,657.,229.,702.,171.,833.),(126.,960.,92.,1067.,28.,1169.),(-109.,1126.),(55.,827.),(283.,508.),()],.184*k)
            shade(v,b.path([(421.,644.),(456.,606.,495.,602.,562.,603.),(580.,604.,584.,602.,594.,597.),
               (591.,631.,521.,646.,469.,663.),()]),.317*k)
            shade(v,[(389.,478.),(405.,465.,423.,395.,426.,364.),(420.,414.,414.,457.,403.,483.),(397.,481.,392.,480.,389.,478.),()],.276*k)
        else:
            shade(v,[(734.,195.),(761.,170.,841.,167.,882.,192.),(1004.,264.,1170.,399.,1221.,480.),
               (1080.,379.,985.,319.,893.,245.),(840.,202.,782.,203.,745.,201.),(738.,201.,735.,199.,734.,195.),()],.194*k)
            shade(v,[(556.,323.),(580.,331.,627.,320.,693.,323.),(744.,324.,773.,329.,775.,349.),
              (766.,335.,742.,332.,703.,335.),(618.,338.),(556.,335.),()],.27*k)
            shade(v,b.path([(781.,487.),(788.,477.,784.,441.,793.,401.),(804.,366.,826.,348.,851.,333.),
              (817.,379.,800.,440.,797.,485.),()]),.285*k)
        ex,ey=b.p(562.,594.)if j else b.p(778.,451.)
        pool(v,ex,ey,177.,103.,P,light*.147)
        pool(v,337. if j else 889.,669. if j else 273.,176.,163.,0xffacd3eb,sea*.217)
        (upper_ink,lower_ink)[j](v,b,k)
    v.curve(hull,N,3.64,.28+.72*k)

def matrix(v):
    return np.array(v.c.getTotalMatrix().get9(),dtype=np.float64).reshape(3,3)

def lift(v,t,j,pose,ops,sea,light,world):
    # Follow the actual 3D projection for each wrist, reversing the view
    # about the sun, independently of the frame scale and album crop.
    f=t*60.
    k=S(f,3269.+.75*j,3276.45+.75*j)
    n=matrix(v)
    x=lerp(945.,948.,S(f,3269.,3276.45))-5.1*S(f,3297.,3318.)
    reverse=np.array([[-1.,.0,x*2.],[.0,1.,.0],[.0,.0,1.]])
    reverse[0,2]+=(1. if j else -1.)*11.*(1.-k)
    reverse[1,2]+=(1. if j else -1.)*4.*(1.-k)
    if j:
        relax=S(f,3274.,3291.75)*(1.-S(f,3298.,3318.))
        reverse[0,2]+=7.
        reverse[1,2]+=7.5
        pose,ops=draw_thumb(pose,ops,3.08*(.365+.635*relax))
    affine=world@reverse@np.linalg.inv(world)@n
    with v.at():
        v.c.concat(sk.Matrix.MakeAll(*(np.linalg.inv(n)@affine).ravel()))
        back(v,j,pose,ops,sea,light,k)

@contextmanager
def softness(v,a):
    if a<.27:yield;return
    p=sk.Paint()
    p.setImageFilter(sk.ImageFilters.Blur(a,a,sk.TileMode.kDecal))
    v.c.saveLayer(None,p)
    try:yield
    finally:v.c.restore()

def install():
    old_hands=view.hands
    old_ink=gate.drawn
    if getattr(old_hands,'_back242',False):return
    @wraps(old_ink)
    def paint(v,t,j,pose,ops,sea,light):
        ctx=projection.get()
        if ctx is not None:
            return lift(v,t,j,pose,ops,sea,light,ctx)
        return old_ink(v,t,j,pose,ops,sea,light)
    @wraps(old_hands)
    def shoot(v,t,x,y,r,pan):
        f=60.*t
        if not 3263.7<f<3324.:return old_hands(v,t,x,y,r,pan)
        # Let the two palms fall away with the face, then recover the
        # reverse in the existing flash. The two views never overlap.
        before=1.-S(f,3263.7,3268.8)
        if before>.001:
            with density(v,before):old_hands(v,t,x,y,r,pan)
        # Pull focus to the port just as its lamp clears the left thumb.
        # Stop seeing the hands before the mask can isolate a fingertip.
        after=S(f,3269.,3274.8)*(1.-S(f,3310.73,3317.21))
        if after<.001:return
        drop=5.8*S(f,3308.1,3316.64)
        token=projection.set(matrix(v))
        try:
            soften=drop+11.*(1.-S(f,3269.,3276.45))
            with v.at():
                if soften>=.27:v.disc(x,y,r)
                with density(v,after),softness(v,soften):
                    old_hands(v,t,x,y,r,pan)
        finally:projection.reset(token)
    shoot._back242=True
    view.hands,gate.drawn=shoot,paint
