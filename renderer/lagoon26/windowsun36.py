"""Registration flight through the sixth photograph. A rolling, enamel
flower entering the room is lit by the same window as the pillow."""
from paper import *
from dataclasses import dataclass,replace
import petalcatch as bud,shore9_enamel as jewel
import shadeleaf36 as window
from indicate import xy,turn
from functools import lru_cache
from math import sqrt
@dataclass(frozen=True)
class Relief:
    rim:float=.702
    tip:float=.714
    shade:float=.435
    gloss:float=.721
    edge:float=.133
    depth:float=1.
    amp:float=.733
    star:float=.44
    register:float=.0
    def mod(self,**kw):return replace(self,**kw)
resin=Relief(rim=.727,tip=.821,shade=.308,gloss=.784,edge=.116,depth=.911,register=1.)
linen=window.BASE.mod(dusk=2.813,shadow=.192,arm=.485,dye=0,fill=0xff5699ff,clear=.038,spring=.306,halation=.083,bright=.434,low=2,accent=.071)
@lru_cache(1)
def tips():return tuple(complex(*bud.LOBES[i][-2:])for i in range(0,10,2))
def enamel(v,t,z,k,spin,b,inside):
    gain=S(t,72.156,72.496)
    if gain<=.0:return
    d=resin
    seal=S(t,72.225,72.561)
    # Bring the lamp and eye into the tangent basis of the turning pin.
    sun=.488-1.j
    height=.914
    r=1./sqrt(abs(sun)**2+height**2)
    lamp=r*sun*turn(-spin)
    tilt=sqrt(max(.0,1.-b*b))
    up=complex(lamp.real,b*lamp.imag+r*height*tilt)
    half=complex(up.real,up.imag+tilt)/sqrt(2.+2.*r*height)
    side=up/abs(up)
    shine=event(t,72.504,.707)
    bright=.727+.273*(1.-S(t,72.805,73.444))+.083*event(t,73.246,1.387)
    # A reflected edge remains inside the real red silhouette.
    path=bud.FLOWER
    with v.at(*xy(z),k,spin,k*b):
        if inside and d.register>0.:
            # The resting cel has a second one-pixel contour under the
            # bottom petal. The ceramic recess and solid glaze replace it.
            v.path(path,0xff142342,4.61,d.register)
            v.path(path,0xfffe5840,.0,d.register)
            v.dot(0.,0.,15.05,C,d.register)
        if inside and d.shade>0.:
            depth=S(t,72.543,72.828)*d.shade
            with v.at():
                v.clipshape(path,True)
                with v.at(*xy(-side*6.97*d.depth)):
                    v.path(path,0xff08112e,a=depth)
                with v.at(*xy(-side*3.41*d.depth)):
                    v.path(path,0xff030b24,a=depth*.47)
        lit=bright*gain
        lens=S(t,72.235,72.442)
        if d.edge>0.:
            coat=sk.Paint(AntiAlias=True)
            coat.setShader(sk.GradientShader.MakeLinear([xy(side*(-63.)),xy(side*65.)],
               [op(0xffba2c1f,d.edge*lit),op(0xffff502c,.0),op(0xffffae51,d.edge*1.29*lit)],[.0,.527,1.]))
            v.c.drawPath(path,coat)
        jewel.edge(v,path,4.97*side*d.depth,0xffb92625,lit*d.rim*.64*lens)
        jewel.edge(v,path,-3.158*side*d.depth,0xffffba67,lit*d.rim*.83*lens)
        jewel.facets(v,path,.0j,tips(),half,d.tip*lit*(1.-d.star*shine),.21)
        if d.gloss>0.:
            # Bring the hub back to matt ivory before the small highlight.
            v.dot(.0,.0,15.039,C,d.amp*seal)
            jewel.bead(v,.0j,(30.11,30.11),side,half,d.gloss*lit*lens)
def loose(v):
    moving(v)
    t=v.t
    if t<72.156 or t>72.976:return
    z,k,a,b=bud.blossom(t)
    if t>bud.REST:
        z=bud.clasp(t)
        p=res(t,72.731,75.031)
        k*=1.+52./794.*p
        a+=3.*p
    enamel(v,t,z,k,a,b,False)
def bed(v,p):
    still(v,p)
    t=v.t
    enamel(v,t,bud.clasp(t),1.+52./794.*p,3.*p,1.,True)
@lru_cache(1)
def bare():
    # The ear has an independent deformation field; leave the flower
    # on its own plane above the hair instead of baking it in that mesh.
    from stagebody import matte
    def fringe(v,im):
        v.c.drawImage(im,.0,.0)
        with v.at(433.,376.88,1024./794.,4.):
            v.path(bud.FLOWER,0xff172846,5.87)
            v.path(bud.FLOWER,0xff172846)
    return matte(negative(),fringe)
def garment():
    if resin.register>.999:return bare()
    return negative()
def install():
    global moving,still,negative
    import petal6_cut as act
    window.choice=linen
    window.install()
    if globals().get('moving'):return
    if window.nap.nap.rest is not act.rest:act.install()
    negative=act.knot;act.knot=garment
    moving=bud.floret;still=window.nap.settle
    bud.floret=loose
    window.nap.settle=bed
