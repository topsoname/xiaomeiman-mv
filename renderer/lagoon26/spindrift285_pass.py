"""The morning gull reflected in the sunlit port.
The cel that flies above the cat is the source for every reflected ray.
Use the moving water horizon, then let the bright crests pass in front.
No drawing or exposure change to the sky or the cat.
"""
from functools import wraps,lru_cache
from math import pi,sqrt,cos,sin
from dataclasses import dataclass
import numpy as np,cv2
from paper import S,Paper,sk
import windward as bay
import shore20_scene as wings
@dataclass(frozen=True)
class Breeze:
    slope:float
    nod:float
    strength:float
    softness:float
    edge:float
    length:float=1.
    sun:float=.2
    head:float=.0
    start:float=309.
    full:float=342.
    fade:float=380.
    stop:float=405.
    speed:float=.89
    angle:float=0.
    wave:float=.71
    low:float=0.
    high:float=.0
wind=Breeze(.00143,-.029,.718,.84,.298,.765,.536,angle=-.123,wave=.93,
    low=.248,high=.119,fade=370.,stop=398.,start=302.,full=343.)

def shade(a,b,x):
    t=np.clip((x-a)/(b-a),.0,1.)
    return t*t*(3.-2.*t)

def wingspan(u):
    x,y,z,r,_,_=wings.course(u,0)
    cv=sk.Surface(768,640)
    canvas=cv.getCanvas()
    canvas.clear(0)
    canvas.scale(4.,4.)
    canvas.translate(96.-x,80.-y)
    view=Paper(canvas,u+4.388,4.)
    wings.glide(view,u,0)
    return x,y,np.asarray(cv.makeImageSnapshot())[:,:,3].astype('f')/255.

@lru_cache(12)
def beam(sw,sh,k):
    return ((np.arange(sw,dtype='f')+.5)[None,:]/k,
        (np.arange(sh,dtype='f')+.5)[:,None]/k)

def reflection(u,H,sun,p,k):
    u,H,sun,k=map(float,(u,H,sun,k))
    focal=1406.
    x,y,gull=wingspan(u)
    centre=H+(H-y)+2.*p.nod*focal
    x0=int(x)-126
    y0=int(centre)-136
    sw,sh=round(252*k),round(282*k)
    i,j=beam(sw,sh,k)
    dx=x0+i-960.
    dy=y0+j-H
    height=3.8
    depth=(focal*height)/np.maximum(39.,dy)
    X=depth*dx/focal
    X=X+.478*u
    # Four incident wave trains under the same morning breeze.
    # The slowest also directs the caustic. Orientation is the analytic
    # normal of the sum. Capillary ripples only break the tip of the mark.
    ax,az=p.head,p.nod
    for L,D,weight,phase in [(2.175,.166,1.,.731),(1.671,-.243,.493,.87),(.735,.38,.242,2.8),(.431,-.63,.132,4.46)]:
        a,b=sin(D+p.angle),cos(D+p.angle)
        rate=2.*pi/(L*p.length)
        theta=rate*(a*X+b*depth)+p.speed*sqrt(9.81*rate)*u+phase
        crest=np.cos(theta)
        if weight==1.:
            glaze=shade(-.686,.92,np.sin(theta-.627))
        f=p.slope*weight*crest
        ax=ax-f*a
        az=az-f*b
    # Intersect the reflected ray with the direction of the original
    # wing in the sky. All coordinates are in the lens of the first shot.
    par=2.*(dx*ax-dy+focal*az)/(1.+ax*ax+az*az)
    inv=focal/(focal-par*az)
    offx=960.+(dx-par*ax)*inv-x
    offy=H+(dy+par)*inv-y
    source=cv2.GaussianBlur(gull,(0,0),max(.45,p.softness*4.))
    feather=cv2.remap(source,(offx+96.)*4.-.5,(offy+80.)*4.-.5,cv2.INTER_LINEAR)
    if p.wave:
        feather=cv2.GaussianBlur(feather,(0,0),p.wave*k,.0,borderType=cv2.BORDER_REPLICATE)
    # Cut the silhouette with the white surface dashes and lose it again
    # in the wash. The sun response is widest at the nearest glints.
    feather*=1.-p.edge*glaze
    feather*=1.-p.sun*shade(203.,38.,np.abs(960.+dx-sun))
    feather*=shade(0.,12.,i)*shade(252.,240.,i)
    feather*=shade(0.,24.,j)*shade(282.,258.,j)
    # A handful of crests, already between the bird and the camera,
    # see the sun for a short stretch as the dark reflection passes.
    when=S(u,1.033,1.39)*(1.-S(u,1.655,1.95))
    soft=shade(233.,38.,np.abs(960.+dx-sun))
    glint=(p.low*shade(.5,.99,glaze)+p.high)*soft**1.02*when
    glint*=shade(86.,19.,np.abs(offx-3.))
    glint*=shade(39.,8.,np.abs(offy+17.))
    glint*=shade(.78,.11,feather)
    return x0,y0,feather,glint

def drift(v,u,sun,h,p):
    f=60.*float(v.t)
    a=p.strength*S(f,p.start,p.full)*(1.-S(f,p.fade,p.stop))
    if a<=.00025:return
    k=2.
    x0,y0,mask,glint=reflection(u,h,sun,p,k)
    # Paper colour is untouched between fragments.
    h0,w0=mask.shape
    arr=np.empty((h0,w0,4),'uint8')
    arr[:,:,:3]=[16,38,91]
    if p.low or p.high:
        amount=mask+glint
        cream=np.clip(glint/np.maximum(.001,amount),0.,1.)
        arr[:,:,:3]=(np.array([16.,38.,91.],'f')+np.array([239.,204.,111.],'f')*cream[:,:,None]+.5).astype('uint8')
    else:amount=mask
    arr[:,:,3]=np.clip(amount*(a*255.)+.5,0,255).astype('uint8')
    tile=sk.Image.fromarray(arr,colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType,copy=True)
    v.c.drawImageRect(tile,sk.Rect.MakeXYWH(x0,y0,w0/k,h0/k),sk.SamplingOptions(sk.FilterMode.kLinear))
def install():
    base=bay.lights
    if getattr(base,'_spindrift285',None):return
    @wraps(base)
    def sea(v,u,sun,h):
        if 5.<v.t<6.7:
            drift(v,u,sun,h,wind)
        return base(v,u,sun,h)
    sea._spindrift285=True
    bay.lights=sea
