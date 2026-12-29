"""One quiet glance and one laugh, for the daytime navy leaf only.
Append to SorrelEyes01 and Boreas01 after shore55_scene. Its actor
still owns the eye line, turn, mouth cue and cheek compression.
Surface callers may use sunbranch.bud just as before.
"""
from paper import S,sat,shape,lerp,mix,sk,xywh
import shore55_scene as sh
import sunbranch as leaf


def window(v):
    n=60.*v.t
    return S(n,3781.25,3786.4)*(1.-S(n,3850.4,3856.8))

def _aperture(v,g,look,closed,weight,active):
    # Retain the existing geometry right on the two exposure joins.
    c=closed;close=S(c,.053,.863);run=S(c,.278,.903)
    f=window(v)
    u=lerp(c,S(c,.078,.82),active)
    w0=13.+13.*lerp(c,S(c,.299,.869),active)
    h0=22.-16.*u
    a=(16.+2.*weight)*u
    b=(25.-7.*weight)*u
    n=v.t*60.
    smile=S(n,3817.,3824.9)*(1.-S(n,3826.,3832.))
    rx,ry,low=19.1,27.7,23.55
    rx1,top1,bot1=27.75,27.1,16.15
    ix,iy,r=13.05,15.01,4.75
    w=lerp(w0,lerp(rx,rx1,run),f)
    y=lerp(7.,5.9+1.18*run,f)
    t=lerp(ry,top1+weight,run)
    lower=lerp(low,-bot1+weight*1.68,close)-5.47*smile
    e=w*lerp(.975,.78,run)
    q=w*lerp(.941,.608,run)
    rim=shape((-w,y),
           (lerp(-w+.9*u,-e,f),lerp(7.-1.411*h0-a,y-t,f),
            lerp(w-1.4*u,e,f),lerp(7.-1.435*h0-a,y-t-1.16,f),w,y),
           (lerp(w-14.*u,q,f),lerp(7.+1.23*h0-b,y+lower-.25,f),
            lerp(-w+12.*u,-q,f),lerp(7.+1.3*h0-b,y+lower+.41,f),-w,y),())
    if close>.974:
        return v.path(rim,g.eye)
    down=S(look.imag,-.86,2.974)
    cross=sat((look.real+1.98)/1.9)
    x=lerp(-4.72,3.36,cross)*(1.-.347*close)
    # Cover the catch and the iris with the moving lower lid. Preserve
    # roughly the same length of light instead of a white pop in mid-turn.
    base=lerp(1.61,7.68,down)
    crest=y-.75*(t+.58)
    tip=crest+lerp(7.82,10.73,S(close,.57,.891))
    py=lerp(base,tip+iy,S(close,.033,.782))
    # Let ink meet the lower lid directly. Laying the white only outside
    # the iris prevents a thin pale seam during the squeeze at UHD.
    pupil=sk.Path()
    pupil.addOval(xywh(x,py,ix*2.,iy*2.))
    v.path(rim,0xff192f55)
    with v.at():
        v.clipshape(pupil,True)
        v.path(rim,g.eye)
    with v.at():
        v.clipshape(rim)
        v.clipshape(pupil)
        with v.at(x,py):
            v.curve([(-ix*.831,iy*.5),(-ix*.42,iy*.76,ix*.43,iy*.727,ix*.839,iy*.48),
                  (ix*.571,iy*1.124,-ix*.54,iy*1.14,-ix*.831,iy*.5),()],0xff516ea1)
        v.oval(x-ix*.267,py-iy*.345,2.*r,2.15*r,g.eye)

def _laugh(v,g,m):
    f=window(v)
    m=sat(m)
    n=v.t*60.
    # The near corner rises just before the mouth opens.
    listening=S(n,3790.,3798.)*(1.-S(n,3801.,3817.))
    lift=S(n,3818.,3826.)*(1.-S(n,3827.,3834.))
    t=lerp(m,S(m,.078,.931),.52*f)
    grin=.985*(.72*listening+lift)
    x=lerp(32.+7.*m,30.+10.35*t+2.64*grin,f)
    y=lerp(14.1+34.*m,15.1+29.6*t+.71*grin,f)
    a=lerp(10.-6.8*m,11.6-6.82*t,f)
    b=lerp(10.-6.5*m,11.4-7.11*t-1.02*grin,f)
    q=lerp(21.,x*.651,f)
    w=lerp(19.,x*.63,f)
    r=lerp(24.,x*.701,f)
    l=lerp(-25.,-x*.67,f)
    z=lerp(0.,-.8*t-.52*grin,f)
    p=shape((-x,z),(-q,a,w,b,x,-2.3-1.84*grin*f),(r,y*1.31,l,y*1.28,-x,z),())
    v.path(p,g.eye)
    if m>.185:
        with v.at():
            v.clipshape(p)
            k=S(m,.185,.94)
            v.oval(1.75*f,y+3.7,67.-3.6*f,k*(46.+5.59*f),mix(g.tongue,g.cheek,.319*f))

def cells(a,b):
    # The center vein is implied across the face. The side branches run
    # out toward the point of the leaf. Their taper follows its changing camber.
    return (
        ((10.2,-6.5),(33.,-25.,69.,-35.-8*a,105.,-33.-7*a),(71.,-30.-7*a,35.,-17.,10.2,-6.5)),
        ((31.,-18.),(38.,-39.,60.,-56.-9*a,80.,-63.-12*a),(57.,-51.-7*a,43.,-32.,38.,-17.)),
        ((50.,-25.-3*a),(70.,-22.,81.,-8.+7*a,93.,8.+9*a),(78.,-7.+6*a,67.,-16.,45.,-20.-3*a)),
        ((348.,-21.+7*b),(383.,-20.+7*b,430.,-16.+2*b,458.,-.7),(416.,-11.+2*b,387.,-12.+6*b,348.,-21.+7*b)),
        ((369.,-17.+6*b),(379.,-31.+7*b,391.,-37.+9*b,402.,-38.+13*b),(392.,-36.+9*b,380.,-27.+6*b,374.,-16.+6*b)),
        ((378.,-16.+5*b),(396.,-9.+6*b,407.,6.+5*a,413.,18.+9*a),(401.,5.+4*a,392.,-5.+3*b,371.,-16.+6*b)),
      )

class Rib:
    def __init__(self,v,g,a,b):
        self.v=v
        self.g=g
        self.targets=iter(cells(a,b))
        n=v.t*60.
        self.f=S(n,3781.25,3784.28)*(1.-S(n,3853.36,3856.8))

    def __getattr__(self,name):
        return getattr(self.v,name)

    def curve(self,ops,c,sw=.0,a=1.):
        if c!=self.g.vein:
            return self.v.curve(ops,c,sw,a)
        f=self.f
        target=next(self.targets)
        data=[tuple((1.-f)*x+f*y for x,y in zip(p,q)) for p,q in zip(ops,target)]
        self.v.curve(data,c,sw,a*(1.-.021*f))

class Paint:
    def __init__(self,old):
        self.old=old

    def __getattr__(self,name):
        return getattr(self.old,name)

    def ornament(self,v,g,a=0.,b=0.,mask=True):
        if g is not leaf.INKED or not window(v):
            return self.old.ornament(v,g,a,b,mask)
        return self.old.ornament(Rib(v,g,a,b),g,a,b,mask)

    def lip(self,v,g,m):
        if g is not leaf.INKED or not window(v):
            return self.old.lip(v,g,m)
        _laugh(v,g,m)

def install():
    previous=sh._eye
    if getattr(previous,'_willow110',False):
        return

    def eye(v,g,look,closed,weight,active):
        if active<=.0 or g is not leaf.INKED or not window(v):
            return previous(v,g,look,closed,weight,active)
        _aperture(v,g,look,closed,weight,active)

    eye._willow110=True
    sh._eye=eye
    sh.laurel=Paint(sh.laurel)
