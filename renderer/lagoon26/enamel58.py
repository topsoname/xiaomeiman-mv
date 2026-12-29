"""Carry one five-petal pin through the paper gate. The underside, rim
and pearl are separate pieces from the moving Blender mesh. The sweep
follows the original colour change from the negative to the print."""
from paper import *
import numpy as np, cv2
import aureole,heliograph
from relay import tint,pool
from pathlib import Path
from functools import lru_cache
import hashlib
from math import degrees,atan2
pick=2
root=Path(__file__).parent
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
@lru_cache(None)
def plates():
    p=root/'blender'/'CamelliaSailA-flight.npz'
    if sha(p)!='15266e6dbbc06fa6f29639e2a8df92dab50914ca70e208e9ebb239982b419381':raise ValueError('flight plates')
    with np.load(p)as q:
        assert np.array_equal(q['shape'],[8,16,6,72])
        return tuple(q[k].astype(float) for k in ('P','axes','K','A','pin'))
def sample(t):
    s=(t*60.-11244.)*4.
    i=int(s);d=s-i
    def inter(row):
        a,b,c,e=row[i-1:i+3]
        return b+.5*d*((c-a)+d*(2.*a-5.*b+4.*c-e+d*(3.*(b-c)+e-a)))
    return tuple(inter(p if k==4 else p[(pick-1)%3]) for k,p in enumerate(plates()))
def ring(pts):
    # Reconstruct each cubic from four points on the projected boundary.
    # Never smooth one petal tip through its neighbour's crease.
    p=pts[:,:2]
    a=p[::4];e=np.roll(a,-1,axis=0)
    u=64.*p[1::4]-27.*a-e
    w=64.*p[3::4]-a-27.*e
    cmd=np.column_stack(((3.*u-w)/72.,(3.*w-u)/72.,e))
    path=sk.Path()
    path.moveTo(*a[0])
    for r in cmd.tolist():path.cubicTo(*r)
    path.close()
    return path
def enamel(v,path,t,c,r,colors):
    a,b,d,e=colors
    turn=res(t,187.635,187.809)
    if turn<=.0:return v.path(path,a)
    if turn>=1.:return v.path(path,e)
    loc=lerp(-1.361,1.361,turn)
    ray=np.array([cos(radians(54.7)),sin(radians(54.7))])*r
    ink=sk.Paint(pm(WH))
    ink.setShader(sk.GradientShader.MakeLinear([tuple(c+ray*(loc-.164)),tuple(c+ray*(loc+.159))],
                 [e,d,b,a],[.0,.442,.607,1.]))
    v.c.drawPath(path,ink)
def wet_ink(values,phase):
    w=.5+.5*phase[:,None]
    u=1.-w
    a,b,c,d=values
    return a*u**3+3.*b*u*u*w+3.*c*w*w*u+d*w**3
def shine(v,p,k,a,c,layer,sec,pin):
    # Match the ink stroke, including which side of the lobe it is on,
    # to the opening drawing before letting the key light take it.
    join=S(sec*60.,11245.42,11255.68)
    def flat(leaf,strokes):
        angle=radians(pin[3]+leaf*72.)
        x,y=cos(angle),sin(angle)
        return c+np.array(strokes)@np.array([[x,y],[-y,x]])*pin[2]
    # One lacquer stroke on the turned lip. Compute its position from
    # the lamp as seen by the evaluated rim, not a screen-aligned flare.
    rim=p[-2,:,:2];start=p[0,:,:2]
    # Centroid of the projected softbox on the rim. Let it travel
    # through an entire cubic, including the gaps between sample points.
    H=k[1]
    vec=H-.67*a*(H@a)
    view=np.array([vec[0],-vec[1]])
    vref=np.array([-.336,-.66])
    view+=.204*vref
    view/=max(.025,np.linalg.norm(view))
    for i in range(5):
        j=i*32;axis=j+16
        direct=rim[axis]-c
        direct/=np.linalg.norm(direct)
        cross=np.array([-direct[1],direct[0]])
        centre=16.+6.7*(cross@view)
        slope=sat((direct@view+1.02)*.495)
        luma=layer*(.084+.744*slope**1.56)
        phase=np.linspace(-1.,1.,17)
        t=centre+phase*8.19
        ix=t.astype(int)
        w=(t-ix)[:,None]
        def row(k):
            return p[k,ix+j,:2]*(1.-w)+p[k,ix+j+1,:2]*w
        inner=row(-4)
        stop=row(-2)
        d=(stop-inner)
        band=stop-.278*d
        trace=band-d*(.28+.104*slope)*(1.-phase[:,None]**2)**1.52
        if join<1.:
            edge=flat(i,[[-.291,-.55],[-.29,-.802],[-.185,-.941],[-.041,-.945]])
            back=flat(i,[[-.291,-.55],[-.239,-.774],[-.164,-.888],[-.041,-.945]])
            tilt=.52+.451*cos(radians(pin[3]+72.*i+26.))
            luma=lerp(.77*tilt,luma,join)
            # Slide the gleam along the oval rim instead of cutting
            # a chord through the middle of the petal.
            origin=flat(i,[[0.,-.48]])[0]
            axes=flat(i,[[.3475,0.],[0.,.53]])-c
            inverse=np.linalg.inv(axes)
            def glide(v0,v1):
                m=(v0-origin)@inverse
                n=(v1-origin)@inverse
                r=lerp(np.linalg.norm(m,axis=1),np.linalg.norm(n,axis=1),join)
                start=np.arctan2(m[:,1],m[:,0])
                delta=np.arctan2(m[:,0]*n[:,1]-m[:,1]*n[:,0],(m*n).sum(axis=1))
                a=start+join*delta
                return origin+(r[:,None]*np.column_stack((np.cos(a),np.sin(a))))@axes
            band=glide(wet_ink(edge,phase),band)
            trace=glide(wet_ink(back,phase),trace)
        v.poly(np.vstack((band,trace[::-1])).tolist(),mix(0xffffd072,0xffffc569,join),.0,luma,True)
        # Keep the root marks curved and taper them to nothing before
        # they reach the pearl. All positions come from surface rings.
        u=rim[j]-c
        tangent=(rim[(j+5)%160]-rim[(j-5)%160])*.85
        base=c+u*.395
        tip=c+u*.927
        p0=c+.542*u+.17*tangent
        p1=c+.907*u+.125*tangent
        p2=c+.802*u-.148*tangent
        p3=c+.619*u-.141*tangent
        if join<1.:
            previous=flat(i-1,[[.13,-.215],[.145,-.36],[.204,-.491],[.281,-.508],
                              [.244,-.409],[.212,-.286]])
            base,p3,p2,tip,p1,p0=lerp(previous,np.array([base,p3,p2,tip,p1,p0]),join)
        v.curve([tuple(base),(*p0,*p1,*tip),(*p2,*p3,*base),()],
                mix(0xffe1ae69,0xffdf9a3f,join),a=lerp(.352,.313,join)*layer)
def cameo(v,t):
    p,q,key,angle,pin=sample(t)
    tilt,axis,shift,flex,late,edge=q
    c=pin[:2];r=pin[2]
    heat=1.-S(t,187.646,187.804)
    ret=sat(abs(tilt)/36.)
    if heat>.001:pool(v,*c,1.85*r,1.81*r,P,.194*heat)
    lobes=p[:1440].reshape(9,160,3)
    hub=p[1440:-3].reshape(7,72,3)
    rim=ring(lobes[-2])
    if edge>.015:
        base=ring(lobes[-1])
        enamel(v,base,t,c,r,(0xfff1bc7e,0xffffad64,0xfff2763b,0xffbb342d))
        side=ring(.51*lobes[-1]+.49*lobes[-2])
        enamel(v,side,t,c,r,(0xffffcb8d,0xffffc482,0xffff9455,0xffdf4028))
    enamel(v,rim,t,c,r,(C,0xfffff0cb,0xffffb46f,R))
    with v.at():
        v.clipshape(rim)
        shine(v,lobes,key,angle,c,lerp(1.,.943,S(t*60.,11245.42,11255.68))*heat+.133*ret,t,pin)
    # The edge of the pearl picks up the warm light a fraction later.
    cap=ring(hub[-2])
    if flex>.04:
        shadow=ring(hub[-1])
        v.path(shadow,0xffcb5b29,.045*r,.365*flex)
    enamel(v,cap,t,c,r,(R,0xffffb46f,0xfffff0cb,C))
    u=res(t,187.635,187.809)
    v.path(cap,0xffffd37f,.026*r,.653*event(u,.281,.422))
    if heat>.001:
        equator=hub[-2]
        mid=np.mean(equator[:,:2],axis=0)
        border=mid+1.084*(equator[:,:2]-mid)
        v.path(ring(border),P,.021*r,.615*heat)
        L=key[1]
        ray=np.array([L[0]+(mid[0]-960.)*L[2]/2220.,-L[1]+(mid[1]-540.)*L[2]/2220.])
        ray/=max(.12,np.linalg.norm(ray))
        target=.593*np.array([-.59,-.826])+.407*ray
        target/=max(.385,np.linalg.norm(target))
        tangent=(equator[:,:2]-mid)
        # Move the highlight on the pearl's dome even while its
        # setting rolls in the opposite direction.
        h=tangent@target
        u=np.exp((h-h.max())/max(.001,r*.045))
        offset=.465*(u[:,None]*tangent).sum(axis=0)/u.sum()
        dot=.70*mid+.30*p[-2,:2]+offset
        pool(v,*dot,.148*r,.129*r,0xffffcc73,.762*heat)
        with v.at():
            v.clipshape(cap)
            v.oval(*dot,.123*r,(.123-.015*ret)*r,WH,.742*heat)
def replace(v,t,old):
    f=t*60.
    a=S(f,11245.3,11249.52)*(1.-S(f,11270.45,11276.88))
    if not pick or a<=.001:return old(v,t)
    if a>=.999:return cameo(v,t)
    _,_,_,_,pin=sample(t)
    x,y,r=pin[:3]
    with v.at():
        v.clip(x-2.39*r,y-2.39*r,4.78*r,4.78*r)
        n=round(a*255.)
        v.c.saveLayer(None,None)
        v.c.saveLayerAlpha(None,255-n)
        old(v,t);v.end()
        blend=sk.Paint(BlendMode=sk.BlendMode.kPlus)
        blend.setAlpha(n)
        v.c.saveLayer(None,blend)
        cameo(v,t);v.end();v.end()
@lru_cache(None)
def section():
    # The drawing is translated with the incoming centre up to f11277.
    # Cover just the old pin. Leave the long strands on either side alone.
    z=heliograph.INKED
    site=np.array([(w.real,w.imag) for w in z])*64.46
    p=sk.Path()
    p.moveTo(*site[0])
    for i in range(0,30,3):
        p.cubicTo(*site[i+1],*site[i+2],*site[(i+3)%30])
    p.close()
    return p
def under(v,t):
    f=t*60.
    if not pick or f<=11263.8 or f>=11276.88:return
    k=S(f,11263.8,11265.55)*(1.-S(f,11275.7,11276.88))
    z=heliograph.brooch(t)[0]
    with v.at(z.real,z.imag,1.,353.31):
        # The navy in the actual, slightly warm backlit cut.
        path=section()
        if k<1.:v.c.saveLayerAlpha(None,round(k*255.))
        v.path(path,0xff172848)
        v.path(path,0xff172848,5.35)
        if k<1.:v.end()
def install():
    if getattr(aureole,'_cameo58',False):return
    older=aureole.development
    landing=heliograph.arc_light
    # The late pin has the reflected catchlights for the restored drawing.
    # Confine them to the projected rim during the handover.
    import sys
    g=sys.modules.get('gilt27h')
    if g is not None and getattr(heliograph,'_gilt27',False):
        facets=g.roundel
        def glint(v,t):
            if not pick or not 11265.5<t*60.<11276.88:return facets(v,t)
            p=sample(t)[0][:1440].reshape(9,160,3)[-2]
            with v.at():
                v.clipshape(ring(p))
                facets(v,t)
        g.roundel=glint
    print_face=heliograph.paper
    def hair(v,t):
        print_face(v,t)
        under(v,t)
    heliograph.paper=hair
    def lift(v,t):return replace(v,t,older)
    def wear(v,t):return replace(v,t,landing)
    aureole.development=lift
    heliograph.arc_light=wear
    aureole._cameo58=True
