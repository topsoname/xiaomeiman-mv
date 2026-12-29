"""Sunwash. The double hem, a strip of wet sand and a line of light
under the travelling sun. Coordinates are in the matched Mistral camera."""
from paper import *
from hn_tint import pool,stroke,wash
import hn_heat as ht
import broadcloth33 as deck
from functools import lru_cache
from indicate import keys
from dataclasses import dataclass,replace

pick=11

@dataclass(frozen=True)
class Style:
    wash:float=.85
    reach:float=1.
    glow:float=.84
    salt:float=.70
    stitch:float=.893
    ink:float=.84
    glint:float=.71
    shore:int=0
    mode:int=0
    pulse:float=0.
    def new(self,**kw):
        return replace(self,**kw)
A=Style()
looks=[None,A.new(wash=.45,glow=.81,salt=.33,stitch=.92,ink=.62,glint=.53),
       A,A.new(wash=1.06,reach=1.19,glow=1.,salt=.94,stitch=.64,ink=.96,glint=1.),
       A.new(wash=.68,reach=.97,glow=1.,salt=.51,stitch=.3,ink=.74,glint=.0),
       A.new(wash=.91,reach=.99,glow=1.,salt=.731,stitch=.67,ink=.74,glint=.882,shore=1),
       A.new(wash=.96,reach=1.04,glow=1.,salt=.66,stitch=.79,ink=.81,glint=.766,shore=2),
       A.new(wash=.95,reach=.9,glow=.995,salt=.75,stitch=.60,ink=1.,glint=.77,shore=3)]

looks.extend([looks[5].new(mode=1),looks[5].new(mode=2,glint=.781,ink=.94,salt=.61),
              looks[5].new(mode=3,glint=.699,ink=.77,salt=.54)])
looks.extend([looks[8].new(pulse=1.,glint=.772),looks[8].new(pulse=.756,stitch=.511,wash=.942,glint=.648),
              looks[8].new(pulse=1.18,stitch=.981,reach=.836,wash=.684,salt=.61,glint=.836)])
def hold(t,a,b,c,d):
    return S(t,a,b)*(1.-S(t,c,d))
def shore(f,x,y):
    return ht.waterline(f/60.-ht.noon.DAY,x,y,14.,1052.,99.)
def lvl(f):return 795.+470.*(1.-S(f/60.,76.308,77.213))
@lru_cache(160)
def ledge(f,depth=0):
    geo=deck.interpolation(deck.reel()[0][:,0,depth],f/60.)
    return deck.proj(geo)
def height(f,x,j=0):
    top=ledge(f,j)
    return np.interp(x,top[:,0],top[:,1])
def account(f):
    x,sy,r=ht.noon.sky(f/60.)
    e=shore(f,x,lvl(f))
    return x,r,e,height(f,x)
def measured():
    a,b=4600.,4619.
    for _ in range(50):
        f=.5*(a+b);x,r,y,s=account(f)
        if y>s:a=f
        else:b=f
    return .5*(a+b)
@lru_cache(None)
def meet():
    return measured()

def wisp(v,x,y,w,h,c,a,tilt=.0):
    if a<.003 or h<.075 or w<.37:return
    with v.at(x,y,w*.5,tilt,h):
        v.curve([(-1.,0.),(-.58,-.38,-.4,-.37,-.065,-.29),
           (.29,-.21,.315,-.68,1.,-.01),(.6,.185,.36,.709,.0,.463),
           (-.482,.381,-.499,.257,-1.,0.),()],c,a=a)
def crest(v,f,sx,z):
    # Enter a few frames after the previous twinkle has gone.
    h=hold(f,4581.,4596.,4611.,4617.)
    if h<=.0005:return
    tx,ty=ledge(f).T
    y=height(f,sx)
    clip=deck.rim(ledge(f)[None])
    with v.at():
        v.clipshape(clip)
        pool(v,sx,y+43.,263.,121.,P,.323*h*z.glow)
        pool(v,sx,y+21.,134.,67.,0xfffff4d8,.571*h*z.glow)
        # Gilded lip, following the projected swell.
        x=np.linspace(sx-430.,sx+430.,149)
        y0=np.interp(x,tx,ty)
        m=np.exp(-((x-sx)/151.)**2)
        edge=np.column_stack((x,y0+1.14*m))
        lo=np.column_stack((x,y0+8.37*m))
        v.poly(np.vstack((edge,lo[::-1])).tolist(),WH,0.,h*.77*z.glow,True)
        for i in range(13):
            phase=i*3.04+.139*(f-4600.)
            side=1 if i%2 else -1
            xq=sx+side*(15.+8.9*i)+16.*cos(phase)
            k=.666+.321*sin(phase*.567+.3*i)
            wisp(v,xq,height(f,xq,2+i)+4.,36.+16.*k,3.+3.55*k,0xfffff4d2,h*z.salt*k)

def curves(f,y,sx,z):
    x=np.linspace(-18.,1938.,337)
    a=f/60.-ht.noon.DAY
    hi=y+14.*(np.sin((x+a*99.)*tau/1052.)+.23*np.sin((x-a*99.)*tau/(1052.*.58)+1.6))
    e=f-meet()
    w=61.+9.1*np.sin(.007*x+2.65*a)+8.42*np.cos(.011*x+4.09*a)
    w+=4.78*np.sin(.017*x-2.19*a+.443)+4.83*np.cos(.033*x+5.73*a)
    w+=16.5*np.exp(-((x-sx)/357.)**2)
    w+=8.7*np.cos(.005*x+3.35*a)
    w*=.87+.13*np.cos(a*2.78)
    if not z.shore:return x,hi,hi+w*z.reach
    # A low sandbar in the middle of the frame separates the tide from
    # the footprints. The last wash reaches further on either side.
    run=S(f,4606.,4669.)
    retreat=S(f,4605.,4693.)
    offset=687.+259.*run
    lip=25.+1.4*np.sin(.037*x+4.8*a)+1.42*np.cos(.057*x-3.57*a)
    if z.shore==1:
        d=(x-offset-107.)/391.
        tone=np.exp(-d**4)
        cap=lip+2.73*np.sin(6.*a+.008*x)
        w=lerp(w*z.reach,cap,tone)
    elif z.shore==2:
        d=(x-offset+23.)/233.
        tone=np.exp(-d**2)
        w=lerp(w*z.reach,lip,tone)
    else:
        q=1.-.51*retreat
        d=(x-921.)/532.
        tone=np.exp(-d**4)
        cap=lip+(3.+12.*q)*(1.+.62*np.cos(.014*x+5.9*a))
        w=lerp(w*z.reach,cap,tone)
    if z.pulse:
        t=hold(f,4614.65,4617.85,4636.,4649.)
        crest=lerp(12.,4.,S(f,4622.,4644.))
        bias=37.*S(f,4612.,4632.)*(1.-S(f,4638.,4667.))
        w+=z.pulse*t*crest*np.exp(-((x-sx-bias)/117.)**2)
        # Recession continuing toward the shoulders of the cove, with a
        # quieter wash as the tip of the tail crosses the bright seam.
        w-=3.75*hold(f,4673.,4693.,4729.,4738.)*np.exp(-((x-1128.)/186.)**2)
    return x,hi,hi+w
def outline(x,a,b):
    return polygon([*zip(x,a),*zip(x[::-1],b[::-1])])
def rinsed(v,f,y,sx,z,a):
    if a<.001:return
    x,hi,low=curves(f,y,sx,z)
    edge=outline(x,hi+.81,low)
    left=(sx-430.,0.);right=(sx+430.,0.)
    # Spent waves leave translucent colour in the upper sand. No foam
    # or speckles below the tip of the paws.
    gold=a*z.wash
    v.path(edge,0xfff2ab57,a=.325*gold)
    mask=stroke(left,right,[op(WH,0.),op(0xffffdf8b,.78*gold),
                            op(0xfffffbeb,.93*gold),op(0xffffdf8b,.78*gold),
                            op(WH,0.)],[0.,.28,.50,.72,1.])
    v.c.drawPath(edge,mask)
    u=f/60.-ht.noon.DAY
    # Small beginnings and endings inside the rim; avoid another hard line.
    half=2.4+1.31*np.sin(x*.047+2.5*u)+.51*np.cos(x*.086+3.09*u)
    thin=1.+.94*np.sin(x*.009+1.5*u)
    v.path(outline(x,low-.5*half,low+half*thin),WH,a=.95*gold)
    v.path(outline(x,low+half*thin,low+half*thin+.98*half),0xffe7a051,a=.264*gold)
    for j in range(14):
        q=(58.+147.*j)+31.*sin(u*3.11+2.61*j)
        z1=2.321*j+2.27*u
        k=.55+.41*sin(z1)
        e=np.interp(q,x,low)
        y0=e+6.+4.*cos(1.2*j+5.*u)
        wisp(v,q,y0,15.+45.*k,2.13+2.87*k,0xfff0a659,z.salt*a*.275*k,.994*sin(z1))
        if j%3!=1:
            wisp(v,q+9.,e-3.-4.2*k,29.+38.*k,3.+1.34*k,WH,z.salt*a*.93*k)
            v.dot(q-27.-24.*k,e+1.,1.2+1.9*k,WH,z.salt*a*.813*k)
    with v.at():
        v.clipshape(edge)
        pool(v,sx,y+10.,254.,96.,WH,.752*a*z.glow)
        for i in range(15):
            phase=i*3.722+u*(3.111+.51*(i%3))
            k=.496+.413*cos(phase)
            width=151.+69.*k
            xx=sx+width*sin(1.44*i+.197*u)+31.*cos(phase*.685)
            top=shore(f,xx,y)
            where=(.118+.83*((5+9*i)%23/23.))
            p=lerp(top,np.interp(xx,x,low),where)
            wisp(v,xx,p,41.+k*55.,3.58+k*3.9,
                 WH if i%5 else 0xffffc777,k*z.salt*a*.92)
    # Carry the warm colours past the seam and stop short of the footprint.
    pool(v,sx,y+90.,397.,107.,0xffffd782,a*z.glow*.314)
    pool(v,sx,y+76.,165.,134.,WH,a*z.glow*.76)

@lru_cache(4)
def timespec(which):
    b=meet()
    stop=account(b)[2]
    # A reflection on the far sea is still moving down when the rising
    # near lip meets it. Bend its path just before it meets the lip.
    def far(t):
        x,_,_,p=account(t)
        return p+16.
    def sand(t):
        x=ht.noon.sky(t/60.)[0]
        return shore(t,x,lvl(t))
    def rate(fn,t):return (fn(t+.013)-fn(t-.013))/.026
    i=4599.;j=4635.
    if which==1:
        return [(i,far(i),rate(far,i)),(b-4.,stop-14.7,5.98),
                (b,stop,.0),(b+4.53,stop-22.2,-9.24),
                (b+10.,stop-83.73,-11.87),(b+16.,stop-142.8,-6.58),(j,sand(j)+24.,rate(sand,j))]
    if which==2:
        return [(i,far(i),rate(far,i)),(b-4.,stop-11.6,5.23),
                (b,stop,.0),(b+4.,stop-11.88,-6.212),
                (b+10.8,stop-74.12,-10.629),(b+17.5,stop-138.7,-6.6),(j,sand(j)+28.,rate(sand,j))]
    return [(i,far(i),rate(far,i)),(b-5.2,stop-16.34,5.126),
            (b,stop,.0),(b+5.1,stop-18.93,-7.477),
            (b+11.,stop-76.9,-10.895),(b+17.5,stop-140.15,-6.71),(j,sand(j)+27.,rate(sand,j))]
def drop_path(f,mode):
    route=timespec(mode)
    if f<=route[0][0]:
        return account(f)[3]+16.
    if f>=route[-1][0]:
        x,_,_=ht.noon.sky(f/60.)
        return route[-1][1]+shore(f,x,lvl(f))-account(route[-1][0])[2]
    return keys(f,route)
def point(v,f,x,y,z,stage):
    k=event(f,4588.6,54.48)*z.glint
    if k<.001:return
    b=meet()
    # A last glint on the incoming wave meets the rising double stitch.
    d=f-b
    s=stage==1
    if s:
        if d<=-5.45:return
        w=S(d,-4.,.7)
        o=33.*S(d,-2.7,14.3)+8.*S(d,7.,34.)
        yt=shore(f,x,y)
        yp=yt+o
    else:
        if d>=.7:return
        w=1.-S(d,-4.,.7)
        yp=height(f,x)+.5+18.34*(1.-S(d,-15.,-2.))
    if z.shore:
        # Leave a single point of light on the moving seam. Both planes
        # share a position while the lens looks across them.
        prev=height(f,x)+15.3*(1.-S(d,-12.,-1.))
        rim=shore(f,x,lvl(f))+23.*S(d,-1.,17.)
        yp=lerp(prev,rim,S(d,-2.9,3.9))
        if s:w=S(d,-5.4,-1.9)
        else:w=1.-S(d,-5.4,-1.9)
    if z.mode:
        yp=drop_path(f,z.mode)
        # Take over the surface draw once. No duplicate star even for the
        # fractional samples on either side of the film splice.
        w=1. if s==(d>-3.5) else .0
        if z.mode>1:
            high=hold(f,4588.61,4608.83,4611.24,4642.)
            k=z.glint*(.662*high+.338*k/z.glint)
    if z.pulse:
        k*=1.-.73*S(d,6.,29.)
    w*=k
    if w<.004:return
    pool(v,x,yp,129.,51.,0xffffdf8f,.59*w)
    with v.at(x,yp):
        wisp(v,.0,.0,133.*w+21.,4.9,WH,.94*w)
        v.star(.0,.0,19.+11.*k,0xfff59b3c if z.shore else 0xffffc15a,(.96 if z.shore else .71)*w,-5.+d*.37,1.17)
        v.star(.0,.0,15.+7.89*k,WH,.993*w,-5.+d*.37,1.29)
def install():
    if getattr(ht,'_sunwash59',False):return
    before=ht.harbour
    coast=ht.hem
    def harbour(v,t):
        before(v,t)
        z=looks[pick]
        if not z or not 4580.<t*60.<4618.:return
        x,_,r=ht.noon.sky(t)
        crest(v,t*60.,x,z)
        point(v,t*60.,x,0.,z,0)
    def hem(v,t,dy,sx):
        f=t*60.
        z=looks[pick]
        y=795.+dy
        a=hold(f,4600.,4610.,4706.,4737.)
        if not z or a<.0001 or y>1120.:return coast(v,t,dy,sx)
        u=t-ht.noon.DAY
        ht.surf(v,u,y,14.,1052.,99.,C,0xfffff2dc)
        pool(v,sx,y+91.,556.,74.,WH,.427)
        rinsed(v,f,y,sx,z,a)
        s=lerp(1.,z.stitch,a)
        ht.surf(v,u,y+10.,14.,1052.,99.,0xfff5a160,C,w=4.4,opacity=.86*s)
        ht.surf(v,u,y+18.,14.,1052.,99.,0xffffae67,C,w=1.86,opacity=.88*s)
        point(v,f,sx,y,z,1)
        ht.walker(v,t,y+232.,sx)
    ht.harbour=harbour;ht.hem=hem
    ht._sunwash59=True
