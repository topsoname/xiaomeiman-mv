"""The sixth print comes to rest on the quilt.

The flower keeps its existing flight to the hairpin. One moving cat settles
into the album pose on the left. The printed eyes open first, then the kitten
on the pillow wakes on the original cue. Append to the original scene stacks.
"""
from contextvars import ContextVar
from functools import lru_cache, wraps
from math import pi, sin

import cv2
import numpy as np

import paper
from paper import sk, Paper, S, shape, op, C, N, R, WH, L
from hn_tint import wash
import hn_nap as bedroom
import petalcatch as petal
import flutter6_print as jump
import flutter6_hand as paw
import flutter6_pose as pose
import flutter6_sky as sky
from flutter6_lids import blink
import motion
import noon70_follow as face

_held = ContextVar('encore226_held', default=False)


def quilt(v):
    # Follow the exact top seam of the sheet already in the shot. Keep
    # its woven border intact. The new fold ends before the pillow.
    a=np.asarray([[-40.,963.],[279.,896.],[501.,1010.],[810.,955.]])
    t=.745
    b=a[:-1]*(1.-t)+a[1:]*t
    c=b[:-1]*(1.-t)+b[1:]*t
    end=c[0]*(1.-t)+c[1]*t
    r=np.array([0.,3.])
    p=shape((-46.,671.),(158.,713.,285.,589.,429.,648.),
        (533.,676.,518.,903.,*tuple(end+r)),(*tuple(c[0]+r),*tuple(b[0]+r),*tuple(a[0]+r)),())
    with v.at():
        v.clipshape(p)
        wash(v,(6.,652.),(.0,934.),[C,0xfffaf3e7,C],[.0,.64,1.])
        v.curve([(395.,636.),(529.,669.,515.,865.,577.,945.),
                 (486.,796.,512.,693.,395.,636.),()],0xffeed6b9,0.,.55)
        v.curve([(-32.,809.),(29.,738.,49.,770.,159.,703.),
                 (66.,779.,46.,741.,-32.,837.),()],0xffe3d4c4,0.,.47)
        wash(v,(149.,732.),(259.,925.),[op(0xff9eceed,.096),op(C,.0)])

def ease(a, b, p):
    return a + (b - a) * p

def cap(n):
    # Preserve screen velocity on approach. Relax to the held photograph
    # without ever asking the original timeline to play in reverse.
    if n<=4328.:return n/60.
    t=min(1.,(n-4328.)/19.)
    return (4328.+19.*(.5*t+.5/pi*sin(pi*t)))/60.

def window(n):
    # Interpolate motion fields on a single pose.
    return S(n,4325.2,4352.6)

@lru_cache(1)
def rig():
    def put(r):
        pose.follow(r)
        face.mount(r)
    r=motion._Rig('jump',put)
    r.name='flutter6_reach'
    for f in r.fields:
        draw=f.evaluate
        hold=draw(petal.SNAP,f.buf).copy()
        def same(t,work,draw=draw,hold=hold):
            amt=window(t*60.)
            if amt>=1.:
                out=work[:hold.shape[0]*hold.shape[1]].reshape(hold.shape)
                np.copyto(out,hold)
                return out
            out=draw(cap(60.*t),work)
            if amt>0.:cv2.addWeighted(out,1.-amt,hold,amt,0.,dst=out)
            return out
        f.evaluate=same
    return r

def play(v,t):
    # One value per joint. The soft paw keeps all four pads on the
    # hand through the foreshortened part of the turn.
    n=t*60.
    amt=window(n)
    frame=cap(n)
    arm=paw.Arm(frame)
    target=paw.Arm(petal.SNAP)
    for k in ('length','rotation','curl','press','elbow'):
        setattr(arm,k,ease(getattr(arm,k),getattr(target,k),amt))
    arm.rotation2=arm.rotation+arm.curl
    arm.pivot=paw.ROOT+(paw.WRIST-paw.ROOT)*arm.length*paw.turn(arm.rotation)
    arm.B=paw.turn(arm.rotation2)
    src=paper.imagefile('jump')
    data=np.array(src)
    sf=pose.motion_eyes._surface(data)
    w=Paper(sf.getCanvas(),frame)
    arm.draw(w)
    w.c.drawImage(pose.light(),0.,0.)
    del sf,w
    motion.animate_face('jump',frame,data,lambda *args:False,True)
    blink(data,71.487+.182*S(n,4332.1,4347.7))
    img=sk.Image.fromarray(data,src.colorType(),src.alphaType(),copy=True)
    z,h,r=[ease(a,b,amt)for a,b in zip(pose.pounce(frame),pose.pounce(petal.SNAP))]
    with v.at(z.real,z.imag,-1.,r,1.):
        v.c.translate(-.5*h,-.5*h)
        rig().render(v.c,t,img,h,h,sk.Paint(AntiAlias=True),paper.sampler('linear'),True)

@lru_cache(1)
def fixed():
    src=pose.surface(petal.SNAP)
    ink=np.array(src)
    ink.setflags(write=False)
    return src,ink

def eyes(v,stamp):
    # Render the approved jump rig at its own shutter time. Animate only the
    # eyelids using the existing expression from the earlier flower tap.
    old,base=fixed()
    ink=base.copy()
    blink(ink,stamp)
    src=sk.Image.fromarray(ink,old.colorType(),old.alphaType(),copy=True)
    z,h,a=pose.pounce(petal.SNAP)
    with v.at(z.real,z.imag,-1.,a,1.):
        v.c.translate(-.5*h,-.5*h)
        rig().render(v.c,73.,src,h,h,sk.Paint(AntiAlias=True),paper.sampler('linear'),True)

def negative(v,k):
    if k>=1.:
        v.c.drawPicture(jump.negative())
        return
    with v.at():
        petal.snap(v)
        sky.air(v)
        sky.floret(v)
        eyes(v,71.707+(.197*k))

@lru_cache(2)
def film(k):
    s=sk.Surface(1206,1344)
    c=s.getCanvas()
    c.clear(C)
    c.scale(1.5,1.5)
    c.translate(402.,448.)
    v=Paper(c,petal.SNAP,1.5)
    with v.at(0.,-44.):negative(v,k)
    return s.makeImageSnapshot().withDefaultMipmaps()

def gust(t):
    n=t*60.
    # One shallow rise softens as the real kitten wakes. The hem follows.
    return S(n,4389.,4414.)*S(n,4446.,4414.)+.47*S(n,4479.,4506.)

def warp(corners):
    target=np.array(corners,np.float32)
    src=np.array([[-402.,-448.],[402.,-448.],[402.,448.],[-402.,448.]],np.float32)
    return sk.Matrix.MakeAll(*cv2.getPerspectiveTransform(src,target).flatten())

@lru_cache(None)
def table(ng):
    u,w=np.meshgrid(np.linspace(0.,1.,ng),np.linspace(0.,1.,ng))
    order=np.arange(ng*ng).reshape(ng,ng)
    idx=np.concatenate([order[0],order[1:,-1],order[-1,-2::-1],order[-2:0:-1,0]]).tolist()
    verts=(order[:-1,:-1].ravel()[:,None]+np.array([[0,1,ng+1,ng+1,ng,0]])).ravel().tolist()
    uv=list(zip((u*1206.).ravel(),(w*1344.).ravel()))
    return idx,verts,uv,u.ravel(),w.ravel()

def outline(x,y):
    idx,*_=table(23)
    return shape(*zip(map(float,x[idx]),map(float,y[idx])),())

ROLL=[(66.,736.),(405.,684.),(518.,909.),(152.,958.)]
def surface(t):
    idx,verts,uv,a,b=table(23)
    n=60.*t
    p=S(n,4320.41,4377.51)
    w,h=804.*1030./720.,896.*1030./720.
    initial=[(633.+w*u,483.+h*v+44.*1030./720.)for u,v in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]
    corners=[(ease(x,X,p)-19.*sin(pi*p),ease(y,Y,p)+5.*sin(pi*p))
             for (x,y),(X,Y)in zip(initial,ROLL)]
    # As the print faces the bed, the near edge comes into frame
    # sooner. Hold clear of the outer viewfinder and the petal.
    pulse=sin(pi*p)**2
    close=p+2.80*p*(1.-p)*(1.-p)
    off=[52.,-27.,25.,90.]
    corners=[(x+off[j]*pulse,(ease(initial[j][1],ROLL[j][1],close) if j>1 else y))
            for j,(x,y) in enumerate(corners)]
    M=warp(corners)
    raw=np.asarray(M.get9()).reshape(3,3)@np.array([a*804.-402.,b*896.-448.,np.ones_like(a)])
    px=raw[0]/raw[2]
    py=raw[1]/raw[2]
    z=gust(t)
    height=(30.*z+7.)*(1.-a)**2.6*(1.-b)**2.17+1.85*b**3*a**4
    height*=S(n,4364.,4379.)
    x=px+(.105+.10*z)*height
    y=py-.945*height
    return x,y,height,M

def intro(v,n):
    # Off-paper sky overhang at the start belongs to the same colour stock.
    phase=window(n)
    te=ease(cap(n),petal.SNAP,phase)
    extra=68.*S(n,4351.,4335.)
    with v.at(0.,-44.):
        v.clip(-360.-extra,-360.,720.+extra,720.)
        v.c.scale(720./1030.,720./1030.)
        v.c.translate(-633.,-483.)
        q=Paper(v.c,te,v.k)
        sky.air(q)
        a=S(n,4346.,4356.)
        if a>.0:
            v.c.saveLayerAlpha(None,round(255.*a))
            sky.floret(q)
            v.end()
        play(v,n/60.)

def place(v):
    n=v.t*60.
    x,y,h,M=surface(v.t)
    frame=outline(x,y)
    edge=S(n,4340.9,4354.)
    shade=S(n,4353.,4374.)
    if edge:
        for o,k,spread,alpha in [(4.6,1.08,6.2,.193),(1.7,.79,1.36,.154)]:
            d=h*k
            sx,sy=x-.65*d-1.32*o,y+1.39*d+1.53*o
            ink=paper.pm(0xff485d8b,alpha*edge)
            ink.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,spread))
            v.c.drawPath(outline(sx,sy),ink)
        v.path(outline(x-.75,y+1.94),0xffe0c9af,0.,edge)
    # Blend the two sampling methods only after pose and camera coincide.
    # The paper starts curling after this hand-off, never during it.
    splice=round(255.*S(n,4355.,4363.))
    if splice<255:
        with v.at():
            v.c.concat(M)
            v.sq(0.,0.,804.,896.,C,4.)
            intro(v,n)
    if splice>0:
        idx,verts,uv,_,_=table(23)
        ink=sk.Paint(AntiAlias=True)
        ink.setAlpha(splice)
        k=S(n,4397.,4428.)
        ink.setShader(film(k).makeShader(samplingOptions=sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)))
        grid=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,
              list(zip(x.tolist(),y.tolist())),uv,None,verts)
        with v.at():
            v.clipshape(frame)
            v.c.drawVertices(grid,ink)
    if edge:
        with v.at():
            v.clipshape(frame)
            with v.at():
                v.c.concat(M)
                v.latin('06',-330.,381.,33.,N,'mono',.08,edge)
                v.line(-280.,381.,263.,381.,N,2.28,edge)
                v.flower(318.,380.,26.*edge,R,C,-11.)
            if shade>0.:
                wash(v,(86.,734.),(469.,871.),[op(0xffadd0f7,.145*shade),op(WH,.089*shade),op(0xffffe7a3,.147*shade)],[.0,.52,1.])
                ray=36.*gust(v.t)
                v.curve([(293.+ray,602.),(325.+ray,609.),(150.+ray,1034.),(110.+ray,1021.),()],WH,0.,.138*shade)
        v.path(frame,0xff284669,1.69,.677*edge)
        v.path(outline(x,y+1.59),WH,.64,.75*edge)


def install():
    prior = petal.sleep
    if getattr(prior, '_encore226', False):
        return
    room = bedroom.room
    scene = petal.scene

    @wraps(room)
    def daylight(v, u):
        room(v, u)
        if 4350. < v.t * 60. < 4515.:
            quilt(v)
            if not _held.get():
                place(v)

    @wraps(scene)
    def lower(v, option=1, still=False):
        if option != 1 or still or not 4320.41 < v.t * 60. < 4378.:
            return scene(v, option, still)
        v.all(C)
        if not _held.get():
            place(v)
            # During the dissolve the original compositor draws this same
            # blossom on top. Keep its antialiased boundary single there.
            petal.floret(v)

    @wraps(prior)
    def flower(v, *args, **kwargs):
        if not 72.367 < v.t < 4390. / 60.:
            return prior(v, *args, **kwargs)
        # One print above the soft dissolve. Keep it out of both underlying
        # pictures until they meet, then let the incoming hem cover the card.
        token = _held.set(True)
        try:
            prior(v, *args, **kwargs)
        finally:
            _held.reset(token)
        place(v)

    flower._encore226 = True
    bedroom.room = daylight
    petal.scene = lower
    petal.sleep = flower
