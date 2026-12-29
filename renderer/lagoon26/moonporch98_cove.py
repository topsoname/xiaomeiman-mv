"""Night ferry. Use the dawn swell and the returning wind, then yield to the jar.
Append to the existing nightquay stack. Only the local lagoon drawing is
intercepted. The village, ship, sky, cat, girl, falling star and glass retain
their own exposures. All reflected points were present on the original plate.
"""
from copy import copy
from functools import wraps
from types import SimpleNamespace
from math import atan, sin, cos
import numpy as np
from paper import C,P,U,D,S,mix
from dawnwater import Water,bands
from morningbay import crest
from voyage_whale import pathxy
from starwell import base

CLEAR=20.46  # room at the raised tail, in drawing coordinates


def amount(t):
    # The sea itself starts to dissolve in at 127.737. It is behind the
    # outgoing postcard, then is out of focus before the next cut.
    if t<=127.737 or t*60.>=7868.32:return 0.
    return 1.-S(t*60.,7848.3,7868.32)


def smooth(x,a,b):
    m=np.clip((x-a)/(b-a),0.,1.)
    return m*m*(3.-2.*m)


def facets(v,x,y,weights,hue,opacity,ratio=1.):
    r=weights*ratio
    head=np.stack((x,y-.792*r),1)
    tail=np.stack((x,y+.208*r),1)
    v.path(pathxy(np.r_[head,tail[::-1]],True),hue,.0,opacity)


def surf(v,q,k):
    trace={}
    h, mx, u=q.h,q.sx,q.real
    plane=copy(v)
    j=-1
    def edge(path,c,sw=.0,a=1.):
        nonlocal j
        if c!=0xff1949ad:return
        j+=1
        if j>9:return
        pts=path.getPoints()
        xx,yy=np.array([(p.x(),p.y()) for p in pts[:len(pts)//2]]).T
        z=np.interp(mx,xx,yy)-h
        trace[j]=(xx,yy)
        far=1.-S(z,37.,258.)
        below=0xff0d2457
        v.path(path,below,sw,a*(.901-.491*far)*1.03*k)
        if j<1:return

        # A sparse rim where the windward edge catches reflected skylight.
        phase=(xx-960.)/(17.+.286*z)-1.136*u+j*2.53
        ripple=(.64*np.cos(phase)+.37*np.cos(phase*1.843-.62*u+j*1.89))
        air=1.23*np.maximum(.0,ripple)**2*(.371+.0123*z)
        air*=1.-.77*(1.-smooth(abs(xx-(519.-63.*u)),39.,171.))*(1.-S(abs(z-135.),21.,107.))
        air*=.56+.41*smooth(abs(xx-mx),88.,290.)
        facets(v,xx,yy,air,0xff9abdff,.335*k*1.18)
        # The leading bright lip sits on the projecting edge, never on the shadow.
        if z>=309.:return
        d=151.+.154*z
        x=np.linspace(mx-d,mx+d,93)
        y=np.interp(x,xx,yy)
        s=(x-mx)/(11.+.113*z)-1.69*u+j*2.37
        field=.54*np.cos(s)+.32*np.sin(s*2.103-.9*u-.037*z)+.173*np.cos(3.092*s+.21*u+.037*z)
        field=smooth(field,-.10,.836)*(1.-smooth(abs(x-mx),.164*d,.938*d))
        field*=.271+.618*smooth(x,mx-144.,mx-74.)
        field*=1.-.775*smooth(x,mx+39.,mx+121.)
        field*=.381*(1.-.65*S(z,217.,283.))
        if j==6:
            # Long, tapered edge across the near facet. Its right tip is
            # shorter on this side of the bay, under the forearm.
            close=1.-S(abs(u-.812),.045,.881)
            center=mx+7.+17.*sin(1.983*(u-.73))
            offset=x-center
            width=np.where(offset<0.,139.,87.)
            fall=1.-smooth(abs(offset)/width,.019,1.)
            tracery=(.92+.077*np.cos(.092*offset+u*2.52)+.094*np.cos(.1428*offset-u*1.692))
            field=np.maximum(field*.78,fall*tracery*(.134+1.01*close))
        if j==2:
            glint=1.-smooth(abs(x-1001.+CLEAR),1.,61.)
            field=np.maximum(field,.811*glint*(1.-S(abs(u-1.82),.14,.574))*.849)
        if j>=2:
            field*=smooth(x,q.jar+92.,q.jar+126.)
            field*=1.-.927*smooth(x,mx+51.,mx+108.)
        if j==6:
            field*=1.069
        field*=(2.31+.0139*z)*(1.-S(z,259.,309.))
        facets(v,x,y,field,0xffffce87,.425*1.18*k,1.62)
        facets(v,x,y,field,0xfffff4d3,.669*1.18*k,.727)
    plane.path=edge
    with v.at():
        v.clip(-190.,h+1.8,2270.,418.)
        bands(plane,q,Water(ribs=.946,set=.613*q.compress,wind=1.))
    return trace


def bay(v,prior,u,h,mx,*args,**kw):
    t=v.t
    k=amount(t)
    if k<=0.:return prior(v,u,h,mx,*args,**kw)
    level=copy(v)
    ang=atan((h-540.)/1456.)
    # The postcard opens by raising the horizon. During that move the
    # visible distance from horizon to foot of frame grows with the plate.
    ratio=min(1.,(1120.-h)/509.)
    compress=ratio*min(1.,((cos(ang)/.998813)**2))
    q=SimpleNamespace(f=1456.,eye=4.5*compress,h=h,s=sin(ang),c=cos(ang),
        d=-.096,sx=mx,u=11.547-.81*u,real=u,compress=compress,jar=base(u)[0])
    trace={}
    seq=0
    crests=0
    uu,_,ox,_,vv,oy,*_=v.c.getTotalMatrix().get9()
    def hush(p,d,half):
        # Leave room for the rim of the glass and each of the two stars.
        quiet=1.-S(abs(q.jar-p)-.49*half,58.,110.)
        quiet*=S(d,57.,113.)*(1.-.29*S(d,153.,233.))
        main=1.-S(abs(d-214.*ratio),11.,27.)
        main*=(1.-S(abs(p-mx)-.49*half,27.,83.))*(1.-S(abs(u-.786),.183,.878))
        soft=1.-S(abs(d-79.),11.,38.)
        soft*=(1.-S(abs(p-1002.+CLEAR)-.45*half,15.,41.))*(1.-S(abs(u-1.827),.117,.512))
        return 1.-.978*max(.84*quiet,.927*main,.735*soft,.627*S(d,263.,303.))

    def film(ops,c,sw=0.,a=1.):
        # Preserve the harbor windows and cool reflections from the village.
        # Reduce only the pre-existing moon facets behind the path and lip.
        if ops[0]==(-1.,-.07) and c in (C,0xffffd280):
            xx,_,px,_,yy,py,*_=v.c.getTotalMatrix().get9()
            center=(px-ox)/uu
            depth=(py-oy)/vv-h
            if center>694.:
                support=hush(center,depth,xx/uu)
                right=S(center+.413*xx/uu,999.-9.*u,1082.-10.*u)*(1.-S(depth,109.,187.))
                support*=1.-.50*.978*right
                a*=1.-(1.-support)*k
        v.curve(ops,c,sw,a)

    def bars(x,y,w,turn,c,th,a=1.):
        nonlocal seq
        if turn or y<h or c not in (D,U):
            return v.bar(x,y,w,turn,c,th,a)
        seq+=1
        if k<1.:v.bar(x,y,w,turn,c,th,a*(1.-k))
        deep=S(y-h,19.,291.)
        intensity=(.78+.21*deep)*.683
        phase=2.89*seq+2.113*u
        style=(0,5,2,5,1)[seq%5]
        crest(v,x,y+1.84*deep*sin(phase),w*1.16,th*(1.43+.317*cos(phase)),
              mix(c,0xff648fdf if c==U else 0xff102459,.47),a*k*intensity,style,cos(phase))
    def light(x,y,X,Y,c,w=3.,a=1.):
        nonlocal crests
        if c in (C,P) and y>h+3. and y==Y:
            crests+=1
            if k<1.:v.line(x,y,X,Y,c,w,a*(1.-k))
            phase=2.13*u+2.44*crests
            p=(x+X)*.5
            z=y-h
            width=(X-x+w)*1.23
            style=(0,1,5,2,1,2,0)[crests%7]
            height=min(1.+.147*width,w*(1.511+.203*sin(phase+.77)))
            lift=1.+S(z,73.,251.)*1.78
            p+=lift*1.91*cos(phase)
            yy=y+lift*sin(phase*1.23)
            # Yield a little room to the silhouette of the rim and tail.
            edge=1.-S(p,1000.,1097.)
            rim=S(p,898.-14.*u,951.-14.*u)
            quiet=(1.-edge)*.73+(1.-rim)*S(z,69.,126.)*.794
            guard=(1.-quiet*.978)*hush(p,z,.5*width)
            ink=mix(c,0xffffedb3,.203 if c==C else .509)
            crest(v,p,yy,width,height,ink,a*k*.737*guard,style,sin(phase))
            return
        v.line(x,y,X,Y,c,w,a)
        if c==U and abs(y-h)<.001 and X-x>1800:
            trace.update(surf(v,q,k))
    def ray(x,y,r,c,a=1.,turn=0.,thin=.95):
        if x==gx and y==gy and turn==-6.:
            return v.star(x-gutter,y+foot(),r,c,a,turn,thin)
        if abs(thin-1.56)>.0001 or y<h or c!=C:
            return v.star(x,y,r,c,a,turn,thin)
        # Identify the reflection by its original depth, not its screen
        # row, even while the distant sea moves up from behind the album.
        drop=6.+(y-h-6.)/ratio
        if 199.<drop<226.:
            x0=x+1.89*sin(1.82*u-.7)
            if 6 in trace:
                xx,yy=trace[6]
                y+=k*.981*(np.interp(x0,xx,yy)-.993*r-y)
            x+=(x0-x)*k*.981
        wash=(1.-S(drop,69.,167.))*max(1.-S(abs(u-1.846),.054,.648),S(u,2.111,2.701))
        wash=max(wash,1.06*S(drop,252.,293.),.72*(1.-S(abs(drop-119.),4.,34.)))
        fade=max(0.,1.-.945*k*wash)
        return v.star(x,y,r*(.68+.32*fade),c,a*fade,turn,thin-k*.981*.34)

    # Keep both passes of the one existing gold glint together. Its glow and
    # dot share the same position. Nothing touches the visitor above the water.
    gx,gy=1002.+12.*cos(4.3*u),76.+2.*sin(4.13*u)
    gutter=CLEAR*k
    def foot():
        if 2 not in trace:return 0.
        xx,yy=trace[2]
        wave=np.interp(gx-gutter,xx,yy)-h
        return (wave-16.-gy)*k*.849
    place=v.at
    def anchor(x=0.,y=0.,s=1.,r=0.,v=None):
        if (x==gx and y==gy) or (x==1003. and y==76.):
            return place(x-gutter,y+foot(),s,r,v)
        return place(x,y,s,r,v)
    def spot(x,y,r,c,a=1.,sw=0.):
        if x==gx and y==gy:
            return v.dot(x-gutter,y+foot(),r,c,a,sw)
        return v.dot(x,y,r,c,a,sw)
    level.at=anchor
    level.dot=spot
    level.curve=film
    level.bar=bars
    level.line=light
    level.star=ray
    return prior(level,u,h,mx,*args,**kw)


def install():
    import harbor
    prior=harbor.lagoon
    if getattr(prior,'_moonporch98',False):return

    @wraps(prior)
    def water(v,u,y,x,*args,**kwargs):
        return bay(v,prior,u,y,x,*args,**kwargs)

    water._moonporch98=True
    harbor.lagoon=water
