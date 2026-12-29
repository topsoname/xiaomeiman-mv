"""Ink the features on the original cel before their secondary movement.

Corners of each mouth are traced separately from the jaw hinge. The soft
face-colour underpainting only removes the original isolated mouth marks.
The adjacent outline, bangs and whiskers stay on the upper layer.
"""
from math import radians, cos,sin,pi
from functools import lru_cache
import numpy as np
import cv2
import skia as sk
from acting_curves import MOUTH,SMILE,C,S
_BGRA=sk.ColorType.kBGRA_8888_ColorType
_PREMUL=sk.AlphaType.kPremul_AlphaType
_FILTER=sk.SamplingOptions(sk.FilterMode.kLinear)
INK=0xFF152646
MELON=0xFFFB563B
TOOTH=0xFFFFF9EB

@lru_cache(32)
def pen(col):
    return sk.Paint(Color=col,AntiAlias=True)
def fill(c,col,*pts):
    p=sk.Path()
    p.moveTo(*pts[0])
    for a in pts[1:]:
        if len(a)==2:p.lineTo(*a)
        elif len(a)==4:p.quadTo(*a)
        else:p.cubicTo(*a)
    p.close()
    c.drawPath(p,pen(col))
    return p
def oval(c,x,y,rx,ry,angle,col):
    c.save()
    c.translate(x,y)
    if angle:c.rotate(angle)
    c.drawOval(sk.Rect.MakeXYWH(-rx,-ry,2*rx,2*ry),pen(col))
    c.restore()

_cache={}
def erase(c,out,key,rect,mask_pad=3,threshold=218):
    x,y,r,b=rect
    image=_cache.get(key)
    if image is None:
        p=out[y:b,x:r]
        dark=np.uint8((p[:,:,1]<threshold)&(p[:,:,3]>210))
        # Connected components crossing this crop belong to nearby contours.
        k,ids,stats,_=cv2.connectedComponentsWithStats(dark,8)
        accepted=np.zeros(k,np.uint8)
        for i,(x0,y0,w,h,pixels) in enumerate(stats):
            if i and pixels>5 and x0>0 and y0>0 and x0+w<r-x and y0+h<b-y:
                accepted[i]=255
        alpha=cv2.dilate(accepted[ids],None,iterations=mask_pad)
        contours,_=cv2.findContours(alpha,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(alpha,contours,-1,255,thickness=-1)
        alpha=cv2.GaussianBlur(alpha,(3,3),.47)
        # Estimate the local paper colour on a thin ring around the ink.
        ring=(cv2.dilate(alpha,None,iterations=3)>10)&(alpha==0)&(p[:,:,1]>225)&(p[:,:,2]>244)
        paper=np.mean(p[ring,:3],axis=0) if np.any(ring) else np.array([224,241,252])
        layer=np.zeros_like(p)
        layer[:,:,3]=alpha
        layer[:,:,:3]=np.round(alpha[:,:,None]*(paper[None,None,:]/255.)).astype(np.uint8)
        image=sk.Image.fromarray(layer,_BGRA,_PREMUL,copy=True)
        _cache[key]=image
    c.drawImage(image,x,y,_FILTER)

# Source window, corner baseline, roll, half-width, depth, crown of upper lip,
# and the visible height of the upper teeth.
LAUGH={
 'fitting':((473,223,535,267),504.3,238.7,-19.45,26.9,28.4,4.23,3.82),
 'turning':((449,214,512,265),480.2,229.5,-19.4,27.4,34.5,5.8,4.7),
 'iris':((487,418,620,522),552,449,-16.8,56,65,16,10),
 'frame':((552,511,677,598),614,526,-4.2,53,63,6,10),
 'hug':((472,477,621,614),542,517,-23,66,90,17,13),
 'peace':((538,521,698,660),617,559,-17.8,71,93,15.5,13),
 'crown':((571,599,742,747),656,635,-10.5,74,99,22,17),
 'clip':((596,655,697,703),646,673,-8.2,40.5,19,1.8,0),
}

SMALL={
 'floss':((851,434,897,499),870.6,466.3,5.8,19.2,19.2,6.2,3.65),
 'tear':((445,655,577,697),510,674,-5.6,57,41,9,3.7),
 'still':((558,623,662,658),610,635,-4.9,40.5,29,8,3.3),
 'print':((911,481,969,527),940,507,29.8,21.2,17,3.4,3.3),
 'touch':((599,482,641,516),617,499,-36,15.6,16,3.2,2.9),
}

def laugh(c,n,t):
    _,cx,cy,ang,w,h,arch,teeth=LAUGH[n]
    a=max(0.,MOUTH[n](t))
    d=1-min(1,a)
    w*=1-.125*d
    c.save()
    c.translate(cx+1.7*d,cy+(.044*h+arch*.19)*d)
    c.rotate(ang+1.52*d)
    rim=max(1.05,.019*h)
    bend=(h*.071+2.6)*d
    top=bend-arch*a
    depth=bend+max(2.1*rim,h*a)
    open_h=depth-top
    # Distinct control points on the lower jaw keep the smile rounded as
    # the cheek corners come together and pass through the closed pose.
    rounded=S(.07,.51,a)
    q=.46+.54*rounded
    path=fill(c,INK,(-w,0),(-q*w,.61*top,-.52*w,top,0,top),
              (.56*w,top,.98*w,.79*top,w,0),
              (1.015*w,.36*depth,.51*w,depth,.04*w,depth),
              (-.53*w,depth,-1.025*w,.28*depth,-w,0))
    c.save()
    c.clipPath(path,True)
    if a>.038:
        tt=min(teeth*S(.05,.32,a)*(.75+.25*a),.34*open_h)
        # A tapering tongue and elliptic teeth remain inside the lip ink,
        # even on the narrowest contact drawing.
        W=w*(.56+.333*rounded)
        peak=top+tt+2.4*rim
        if not teeth:peak=top+2.4*rim
        bottom=depth-.58*rim
        z=S(.038,.18,a)
        if peak<bottom and z>0:
            mid=.5*(peak+bottom)
            peak=mid+(peak-mid)*z
            bottom=mid+(bottom-mid)*z
            corner=peak+.22*(bottom-peak)
            fill(c,MELON,(-W,corner),(-.94*W,peak,-.36*W,peak,.04*W,peak),
                 (.62*W,peak,.95*W,peak,W,corner),
                 (.88*W,.32*corner+.68*bottom,.47*W,bottom,.054*W,bottom),
                 (-.46*W,bottom,-.81*W,.43*corner+.57*bottom,-W,corner))
        if tt>.2:
            y=top+rim*1.75
            wt=(.45+.280*rounded)*w
            oval(c,-.008*w,y+.5*tt,wt,.50*tt,-.17,TOOTH)
    c.restore()
    c.restore()

def gentle(c,n,t):
    if n=='touch' and t>=197.162:
        from breaksmile import exhale
        return exhale(c,t)
    _,cx,cy,angle,w,depth,bend,thick=SMALL[n]
    a=MOUTH[n](t)
    k=SMILE[n](t)
    c.save()
    c.translate(cx+.83*(1-k),cy+bend*.86*(1-k))
    c.rotate(angle+1.23*(1-k))
    w*=.739+.261*k
    lift=k*bend
    split=n=='tear' or n=='still'
    top=lift-.28*depth*a
    bot=lift+.80*depth*a
    def contour():
        return fill(c,INK,(-w,0),(-w,-thick*.68,-.86*w,.22*top,-.67*w,.57*top),
                 (-.34*w,1.12*top,.27*w,top*1.2,.79*w,.27*top),
                 (.934*w,-.038*top,w,-.70*thick,w,-.07*thick),
                 (w,.17*thick,.965*w,.66*thick,.78*w,.35*bot+.69*thick),
                 (.46*w,bot+.81*thick,.05*w,bot+.82*thick,-.17*w,bot+.77*thick),
                 (-.49*w,.91*bot+.91*thick,-w,.6*bot+thick,-w,0))
    if split:
        # The painted line tapers at each end of the broken highlight.
        # On parting, the two tips merge, then the lower lip drops.
        join=S(.013,.064,a)
        gap=.104*w*(1-join)-.43*join
        y0=top*.95
        y1=bot+.845*thick
        pinch=(.5*(y1-y0)-.12)*(1-join)
        for sign in (1,-1):
            c.save()
            c.scale(sign,1)
            fill(c,INK,(gap,y0+pinch),
                 (.39*w,y0+pinch*.26,.75*w,top*.45,w,-.18*thick),
                 (w,.65*thick,.59*w,y1,gap,y1-pinch))
            c.restore()
    else:contour()
    if a>.15:
        f=S(.15,.29,a)
        width=w*.67*f
        peak=top+thick*.47
        bottom=peak+max(0.,(bot-peak+.35*thick)*f)
        fill(c,MELON,(-width,peak),(-width*.53,peak-.46,width*.57,peak-.38,width,peak),
             (.34*width,bottom+.1*thick,-width*.26,bottom+.1*thick,-width,peak))
    c.restore()

def ink(c,n,t,out,outside):
    data=LAUGH.get(n) or SMALL.get(n)
    if data is not None and not outside(*data[0]):
        erase(c,out,('mouth',n),data[0])
        if n in LAUGH:laugh(c,n,t)
        else:gentle(c,n,t)
