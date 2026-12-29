"""A soft impression left on the lower scallop as the sweet lifts.

Append to Sherbet70_01, Sherbet70_02 and PeachStone51_04 after the
existing mouth and breath passes. No drawings or neighbouring frames.
"""
from contextvars import ContextVar
from functools import wraps
import cottoncloud as cotton
from paper import S,sk,shape
state=ContextVar('pearl283',default=None)


def load(f):
    # Pressure is strongest as she smiles. The tucked lower scallop
    # stays compressed briefly after the face and sugar part.
    close=S(f,2293.58,2299.75)*S(f,2315.56,2310.8)
    # Relax with the exhale, leaving the original glint in the clear.
    pocket=S(f,2314.66,2321.85)*S(f,2333.34,2324.69)
    return close,((14.43*pocket,453.12,29.61,.265),
                  (5.36*pocket,485.56,35.58,.11))

def field(y,terms):
    d=dd=.0
    for scale,center,radius,k in terms:
        p=(y-center)/radius
        if abs(p)<1. and scale:
            h=1.-p*p
            a=1.-k*p*p
            d+=scale*h**3*a
            dd-=scale*2.*p*h*h*(3.*a+k*h)/radius
    return d,dd


def arc(path,points,terms):
    # Split the Bezier at common parameters. Propagate the derivative
    # into each control handle to retain a smooth, continuous tangent.
    p,q,r,s=(complex(z.x(),z.y())for z in points)
    n=8
    a=-p+3.*q-3.*r+s
    b=3.*(p-2.*q+r)
    c=3.*(q-p)
    for j in range(n+1):
        t=j/n
        z=p+t*(c+t*(b+t*a))
        u=(c+t*(2.*b+t*3.*a))/(3.*n)
        d,k=field(z.imag,terms)
        z+=d
        u+=k*u.imag
        if j:
            ctrl=z-u
            path.cubicTo(lead.real,lead.imag,ctrl.real,ctrl.imag,z.real,z.imag)
        lead=z+u

def shift(edge,terms):
    if not terms:return edge
    close,terms=terms
    active=terms[0][0]>0.
    ret=sk.Path()
    for verb,p in edge:
        if verb==sk.Path.kMove_Verb:
            x,y=p[0].x(),p[0].y()
            ret.moveTo(x+field(y,terms)[0],y)
        elif verb==sk.Path.kCubic_Verb:
            if close>0 and p[0].y()>460. and 408.<p[-1].y()<415. and p[-1].x()<949.:
                p=list(p)
                p[1]=sk.Point(p[1].x()-8.26*close,p[1].y())
                p[2]=sk.Point(p[2].x()-.74*close,p[2].y())
            if active and max(z.x()for z in p)<972. and max(z.y()for z in p)>418. and min(z.y()for z in p)<528.:
                arc(ret,p,terms)
            else:ret.cubicTo(*[c for z in p[1:]for c in(z.x(),z.y())])
        elif verb==sk.Path.kLine_Verb:
            ret.lineTo(p[1].x(),p[1].y())
        elif verb==sk.Path.kClose_Verb:ret.close()
        else:raise RuntimeError('unexpected cotton pose')
    return ret

class Seam:
    # Keep the last overlap attached, then let #18 carry the seam and
    # body together through the breath already present in the shot.
    def __init__(self,v,terms):self.v,self.terms=v,terms
    def curve(self,p,*args,**kwargs):
        x,y=p[0]
        if x<935. and 458.<y<505.:
            ops=[]
            for kind,q in shift(shape(*p),self.terms):
                if kind==sk.Path.kMove_Verb:ops.append(tuple(q[0]))
                elif kind==sk.Path.kClose_Verb:ops.append(())
                else:ops.append(tuple(j for z in q[1:] for j in (z.x(),z.y())))
            return self.v.curve(ops,*args,**kwargs)
        return self.v.curve(p,*args,**kwargs)
    def __getattr__(self,k):return getattr(self.v,k)

def install():
    lamp,puff,folds=cotton.lamp,cotton.puff,cotton.folds
    if getattr(lamp,'_pearl283',False):return
    # Pass 156 traces the same path under the cheek and on the foreground.
    # Apply the deformation exactly once to each.
    press=None
    if getattr(cotton,'_clementine156',False):
        import confection156_scene as press
        mould=press.mould
        @wraps(mould)
        def roller(edge,s,n):
            return shift(mould(edge,s,n),state.get())
        press.mould=roller
    @wraps(puff)
    def shadow(s=0.):
        p=puff(s)
        if press and press.active.get() is not None:return p
        return shift(p,state.get())
    @wraps(folds)
    def edge(v,x=1.,s=0.):
        terms=state.get()
        return folds(Seam(v,terms) if terms and terms[1][0][0]>.0 else v,x,s)
    @wraps(lamp)
    def scene(v):
        f=v.t*60.
        if not 2293.58<f<2333.34:
            return lamp(v)
        token=state.set(load(f))
        try:return lamp(v)
        finally:state.reset(token)
    scene._pearl283=True
    cotton.puff=shadow
    cotton.folds=edge
    cotton.lamp=scene
