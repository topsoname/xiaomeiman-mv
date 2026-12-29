"""#393   The kitten's first glance travels to the flower, then rests on print 06.

Append after the existing cat or print stack. Stay on the jump cel, after
facial posing and before the moving mesh. Keep the toe release, the split blink
and the downward nod in their original clocks. No edit of the sleeping cat.
"""
from functools import wraps
import sys
import cv2
import motion_eyes
import flutter6_lids as lids
from flutter6_lids import C, INK, Paper, S, lerp, shape, _clear_ink, _surface

FAR = .83

def _mix(a,b,u):
    return tuple(lerp(x,y,u) for x,y in zip(a,b))

def _track(f):
    # The field is mirrored when staged. The flower comes down to eye level.
    # End the shift before the still exposure, 71.296 s, including reprints.
    return .11+.50*S(f,4246.,4261.6)+.39*S(f,4262.,4277.2)

def _ink(side,g,q):
    eye,closed = lids.EYES[side][:2]
    if side:
        # Near eye. Keep the outside lash. Turn the trailing rim of the iris.
        path=(eye[0],eye[1],eye[2],
              (553.,339.,547.-1.*g,317.,530.-3.8*g,299.),
              (542.-6.*g,332.+3.*g,518.-5.*g,351.+3.*g,503.-5.*g,359.+g),
              (489.,348.+2.*g,476.,344.+g,465.,342.))
    else:
        # Far eye. The sliver of paper between iris and lid narrows in
        # perspective, then goes under the lid ahead of the main highlight.
        w=FAR*(1.-S(q,.06,.43))
        top=eye[1][-2:]*3
        rim=(407.-2*g,280.+3*g,396.-5*g,298.+3*g,380.-6*g,311.+2*g)
        path=(eye[0],eye[1],
              _mix(top,(407.,273.,403.3,284.3,394.9,294.8),w),
              _mix(top,(400.1,284.1,402.8,268.5,395.6,262.6),w),
              _mix(rim,(397.7-1.8*g,277.9+2*g,392.-4.*g,298.+2*g,380.-6*g,311.+2*g),w),
              (364.-2*g,307.+3*g,355.,310.+2*g,340.23,311.54))
        end=closed[1][-2:]*3
        closed=(closed[0],closed[1],end,end,closed[2],closed[3])
    return shape(*(_mix(p,r,q)for p,r in zip(path,closed)),())

def _highlights(side,g):
    # Compensate for the narrower eye on the far cheek. Keep the lower
    # spots small enough to leave a fine dark rim even in the distant print.
    if side:
        return ((507.8-2.4*g,303.+2.5*g,22.8,26.,24.),
                (482.6-.9*g,331.+.9*g,11.7,14.8,34.))
    return ((386.4-2.4*g-1.7*FAR,268.+2.5*g,16.,21.,23.),
            (360.-.9*g,292.+.9*g,10.7,15.5,28.))

def _paint(out,t,closure):
    sf=_surface(out)
    c=sf.getCanvas()
    v=Paper(c,t)
    g=_track(60.*t)
    for side,(_,_,mask,bounds,_) in enumerate(lids.EYES):
        q=closure[side]
        x,y,r,b=bounds
        _clear_ink(c,shape(*mask,()),out[y:b,x:r],x,y)
        path=_ink(side,g,q)
        v.path(path,INK)
        a=1.-S(q,.341,.789)
        if a<=.001:continue
        with v.at():
            v.clipshape(path)
            for k,(xc,yc,wd,ht,rot) in enumerate(_highlights(side,g)):
                xc=lerp(xc,(369.,499.)[side],q*.584)
                yc=lerp(yc,(285.,331.)[side],q)
                with v.at(xc,yc,1.-.47*q,rot,1.-.76*q):
                    v.oval(0.,0.,wd,ht,C,a)
                if not k and 60.*t<4252.:
                    # Retain the tiny glint from the opening shutter in
                    # its existing phase, now attached to the main dot.
                    eye=motion_eyes.EYES['jump'][side]
                    ox,oy,_=eye.glint
                    with v.at(xc,yc,.73 if not side else .77):
                        motion_eyes._shine(c,eye,t,-ox,-oy,side)

def _clear_caches():
    for module, names in (
        ('flutter6_pose','fixed'),
        ('flutter6_print','negative'),
        ('encore226_pass','fixed film'),
        ('prints','printglass masterpixels print_tile'),
        ('reelfield30','material'),
        ('album','negative'),
        ('voyage_photos','memory')):
        target=sys.modules.get(module)
        for name in names.split():
            clear=getattr(getattr(target,name,None),'cache_clear',None)
            if clear is not None:clear()

def install():
    original=lids.blink
    if getattr(original,'_pollen393',False):
        return

    @wraps(original)
    def glance(out,t):
        f=60.*t
        if not 4230.55<f<4346.51:
            return original(out,t)
        closure=(lids.CLOSE(t),lids.CLOSE(t-.0036))
        fade=(S(f,4230.55,4234.17)*(1.-S(f,4336.,4346.51))
              *(1.-S(min(closure),.63,.81)))
        if fade<1.e-7:
            return original(out,t)
        if fade<1.:
            original(out,t)
            block=out[229:378,321:574]
            prior=block.copy()
        _paint(out,t,closure)
        if fade<1.:
            cv2.addWeighted(block,fade,prior,1.-fade,0.,dst=block)

    glance._pollen393=True
    lids.blink=glance
    # The living print binds the old function by value. Later imports use
    # the new public entry, without importing or enabling the bedroom here.
    for module in ('encore226_pass','posy304_pass'):
        target=sys.modules.get(module)
        if getattr(target,'blink',None) is original:target.blink=glance
    _clear_caches()
