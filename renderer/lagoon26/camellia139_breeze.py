"""An inbetween for the left temple as the printed portrait turns to camera.

Install after linen135_fibre. Only the turning cel is painted, never a photo
or the subsequent posed face. Coordinates are derived from paperform's
projected pen controls in the current pose. No old drawing is cross-faded.
"""
from paper import S, lerp, shape
import nacre6_cut as nc

def _points(f,a,b,kw):
    path=f.path(a,b,f=kw.get('f'))
    return [complex(*path.getPoint(i)) for i in range(path.countPoints())]

def _ribbon(f,col,pts,alpha=1.):
    q=shape(*[tuple(i for z in group for i in (z.real,z.imag)) for group in pts],())
    return f.v.path(q,col,0.,alpha)

def _seat(f,stem,k):
    # The tip has to pass in front of a rear curl and join the existing sweep.
    p,b,c,e,_,_=stem
    root=p-50j*k
    tip=e+(3+3j)*k
    edge=b+(-54-94j)*k
    low=c+(-22-14j)*k
    inner=e+(-24-23j)*k
    inside=b+(1+7j)*k
    top=p+(24+27j)*k
    crown=p+(27-34j)*k
    _ribbon(f,f.dark,[(root,),(edge,low,tip),(inner,inside,top),(crown,root)])
    if f.u>.484:
        link=S(f.u,.484,.895)
        z=e+(17-4j)
        def d(i):return z+i*link
        _ribbon(f,f.dark,[(d(-12-42j),),(d(-1-30j),d(21+26j),d(39+6j)),
                       (d(14+27j),d(-9+11j),d(-26+36j)),(d(6+3j),d(-12-42j))])

def _fork(f,ink,c,k):
    # Subdivide the return into thirds. Only the light side forks at the turn.
    r,a,b,d,t=ink
    stem=f._c139guide
    pull=S(f.u,.39,.57)*max(.0,(stem[3]-b).real-47.)
    offset=(1.-.23j)*pull
    v=r+(11+59j)*k+offset*.43
    y=a+(26+26j)*k+offset
    z=b+(6+7j)*k+offset
    q=lerp((2*b+d)/3,b+(18-57j),k)+offset
    g=lerp((4*b+4*d+t)/9,b+(40-72j),k)+offset*.88
    j=lerp((2*b+5*d+2*t)/9,b+(33-44j),k)+offset*.89
    h=lerp((b+4*d+4*t)/9,b+(35-17j),k)+offset*.91
    i=lerp((2*t+d)/3,b+(44-100j),k)+offset*.80
    _ribbon(f,c,[(v,),(y,z),(q,g),(j,h),(i,v)])

def _shine(f,stem,k):
    p,b,c,e,j,h=stem
    r=p+(10+26j)*k
    b0=b+(-8-14j)*k
    c0=c+(7+1j)*k
    t=e+(-8-6j)*k
    c1=c+(19-15j)*k
    b1=b+(5-2j)*k
    _ribbon(f,f.skin,[(r,),(b0,c0,t),(c1,b1,r)])

def _satin(f,stem,layer):
    k=S(f.u,.66,.955)
    if k<=0.:return
    z=stem[3]-37.-47j
    with f.v.at():
        f.v.clipshape(layer)
        _ribbon(f,f.skin,[(z,),(z-24+23j,z-76+71j,z-65+113j),(z-64+81j,z-32+38j,z)],k)


def _under(f,pts):
    # Two narrow strokes on the far curl cross open paper for a few frames.
    v=S(f.u,.337,.472)*(1.-S(f.u,.634,.758))
    if v<.001:return
    p,b,c,d,_=pts
    tip=c+(4+4j)*v
    root=p-12j*v
    _ribbon(f,f.dark,[(root,),(b-11*v,tip),(d+11*v,root)],v)

def _curl(f,m):
    # Let the lock turn around the side of the cheek. The vanishing
    # hinge of the earlier ink remains covered by this one contour.
    phase=S(f.u,.64,.912)
    z=m+23-16j
    def d(v):return z+phase*(v-23+16j)
    _ribbon(f,f.dark,[(d(20-65j),),(d(-14-27j),d(-8+29j),d(37+68j)),
                        (d(14+25j),d(26-12j),d(20-65j))])

def install():
    original=nc.Turn.draw
    if getattr(original,'_camellia139',False):return
    def ink(self,a,b,c=None,*args,**kw):
        f=self
        if not .289<f.u<=1.0 or not 11931<f.v.t*60.<11952:
            return original(f,a,b,c,*args,**kw)
        if a.startswith('M1163 263 C1110') and f.u>.66:
            f._c139wing=f.path(a,b,f=kw.get('f'),roundness=kw.get('roundness'))
        if a.startswith('M1131 435 C1144'):
            f._c139guide=_points(f,a,b,kw)
            _seat(f,f._c139guide,S(f.u,.289,.688))
            # Tuck the old gleam behind the turning dark strand before it re-emerges.
            if f.u>=.49:return
            kw['alpha']=kw.get('alpha',1.)*(1.-S(f.u,.354,.49))
        if a.startswith('M1046 373') and f.u>.64:
            _curl(f,_points(f,a,b,kw)[0])
        if a.startswith(('M1091 372 Q1093','M1022 376 Q991')) and .337<f.u<.758:
            _under(f,_points(f,a,b,kw))
        if a.startswith('M1050 314 Q1020') and f.u>.39:
            _fork(f,_points(f,a,b,kw),c,S(f.u,.39,.944))
            if f.u>.49:
                _shine(f,f._c139guide,S(f.u,.49,.954))
                if f.u>.66:_satin(f,f._c139guide,f._c139wing)
            return
        return original(f,a,b,c,*args,**kw)
    ink._camellia139=True
    nc.Turn.draw=ink
