"""Keep a glazed hairpin attached until the glass carries the image away."""
from functools import wraps
from math import degrees, atan2
from paper import S,Paper
import numpy as np
import barrette
import stitch_silver as mirror
import glassy201 as press
import isle6_pin as clasp
from burnet196 import loop
from indicate import xy
from relay import pool

def facets(v,mesh,g,hub,k):
    """The reflection of the high right edge of the light source travels
    from the left petals towards the crown. Read the glass angle directly."""
    if k<.002:return
    theta=mirror.Reflected(v.t).theta
    strike=(theta-.106)*.963+.073*S(v.t*60.,6982.,6993.)
    order=np.argsort(mesh[:,2,:,2].mean(axis=1))
    planes=[loop(a[0])for a in mesh]
    core=loop(hub)
    for ix,j in enumerate(order):
        outer=mesh[j,0]
        mid=mesh[j,2]
        # The three measured rings give both tangents without picking
        # a particular vertex for the entire travelling light.
        circum=np.roll(mid,-1,axis=0)-np.roll(mid,1,axis=0)
        radial=mesh[j,3]-mid
        n=np.cross(radial,circum)
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1.e-6)
        n*=np.sign(n[:,2,None])
        ti=outer[0,:2]
        tipx,tipy=ti/np.linalg.norm(ti)
        pos=.137+.289*(tipx+.64)+.056*tipy
        size=.166+.017*tipy
        lift=np.exp(-.5*((strike-pos)/size)**2)
        mask=np.clip((g[j,:,1]-.88)*7.69,0.,1.)
        lobe=-(.724*tipy+.431*tipx)
        a=k*lift*(.28+.72*S(lobe,-.84,.71))
        if a<.002:continue
        idx=np.arange(len(n))*2.*np.pi/len(n)
        tangent=(n[:,0]+.36)-.51*(strike-.381)
        tone=np.exp(-.5*((tangent/.173)**2))
        weight=(.061+.939*tone)*(.33+.67*mask)*np.exp(10.6*(np.cos(idx)-1.))
        p=np.average(outer[:,:2],axis=0,weights=weight)
        p=.66*p+.34*ti
        psi=degrees(atan2(tipy,tipx))
        with v.at():
            v.clipshape(planes[j])
            for face in order[ix+1:]:v.clipshape(planes[face],True)
            v.clipshape(core,True)
            p=.93*p+.07*mid[0,:2]
            a*=.54+.46*S(-tipy,-.6,.02)
            with v.at(*p,1.,psi):
                pool(v,-14.,1.,36.,33.,0xffffc556,.385*a)
                with v.at(-3.,-1.+6.*(strike-pos)):
                    v.curve([(-5.,-15.5),(-2.,-6.,-1.5,7.5,-5.7,12.8),
                         (-10.,17.,-13.,13.,-9.3,8.7),
                         (-5.,2.2,-5.8,-6.,-5.,-15.5),()],0xfffff1cf,a=.90*a)
    with v.at():
        v.clipshape(core)
        x,y=hub[:,:2].mean(0)
        pool(v,x-6.+13.*S(strike,.04,.55),y-6.,14.,16.,0xffffffff,.88*k)

def surface(v,p,r,axes,u):
    f=v.t*60.
    # The last articulated sample at f6981.75 is the settled pin. From
    # there all three mount angles are constant. Only translation changes.
    h=min(f,6981.75)
    mesh,tone,hub,pose=press.at(h,'A')
    bank,pitch,roll=axes
    assert abs(pose[5]-bank)<.02 and abs(pose[6]-pitch)<.02 and abs(pose[4]-roll)<.02
    old=complex(*pose[1:3]);offset=p-old
    blend=S(f,6955.5,6978.85)
    throw=.69*S(f,6982.5,6992.2)*(1.-S(f,6997.8,7002.65))
    grade=('A',1.045-.052*blend,.86-.047*blend,1.53-.16*blend-.74*throw,1.06,.977)
    with v.at(*xy(offset)):
        desk=Paper(v.c,h/60.)
        press.bloom(desk,old,r,axes,grade,u)
    with v.at(*xy(p),r*.01):
        facets(v,mesh*100.,tone,hub*100.,throw)
def install():
    pin=barrette.pin
    shape=clasp.dress
    if getattr(pin,'_rose449',False):return
    @wraps(shape)
    def mounted(v,p,r,axes,k):
        if 6955.5<60.*v.t<6981.:
            return surface(v,p,r,axes,k)
        return shape(v,p,r,axes,k)
    @wraps(pin)
    def loose(v,p,r,axes,*a,**kwargs):
        if 6980.4<60.*v.t<7010. and abs(r-74.6)<.001:
            return surface(v,p,r,axes,0.)
        return pin(v,p,r,axes,*a,**kwargs)
    loose._rose449=True
    barrette.pin=loose
    clasp.dress=mounted
