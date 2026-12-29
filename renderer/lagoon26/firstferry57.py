"""Allow the left sheet to uncover the boat on its own turn.
Keep the launch in the blue area until the paper has opened."""
from paper import *
import seafold as sea, accordions as sheets
pick=6
def lateral(t):
    if pick>=6:return (26. if pick==6 else 36.)*(1.-S(t,191.237,191.35))
    return 0.
def direction(t):return 1.-(1.-S(t,191.248,191.476))*(1.-S(t,191.31,191.39))
def afloat(t,orig=sea.weight):
    if pick>=4 and t<191.39:
        r=.34 if pick==4 else .157 if pick==5 else .349 if pick==6 else .386
        return sea.keys(t,((191.215,r,0.),(191.39,.596,2.98)))
    if not 191.254<=t<191.39:return orig(t)
    if pick==2:return orig(t)*S(t,191.282,191.354)
    if pick==3:return sea.keys(t,((191.281,0.,0.),(191.39,.596,2.98)))
    return orig(t)
def install():
    if getattr(sea.bow,'_arrival57',False):return
    before=sea.bow
    size=afloat
    def boat(v,t):
        if not pick or not 191.192<t<191.395:return before(v,t)
        old=sea.weight
        x=sheets.left(t)
        try:
            sea.weight=size
            if x.inside and x.oblique>.001:
                with x.portal(v):
                    if pick<4:return before(v,t)
                    # Attach the ferry to the turning negative before it
                    # takes to the water. Undo the flat face's origin.
                    k=direction(t)
                    with x.layer(v,-2.92*(1.-S(t,191.22,191.318)) if pick>=6 else 0.,k):
                        with v.at(-x.x/x.size+lateral(t),-x.y/x.size,1./x.size):return before(v,t)
        finally:sea.weight=old
    boat._arrival57=True
    sea.bow=boat
