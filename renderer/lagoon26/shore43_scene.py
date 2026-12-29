"""Follow the harbour print in depth until the paw catches the flower.

Install after vane_scene and watchcard28 on Harborcard03 and Harborcard04.
Only the live plane and its projected flower move. The wide sky, type, and
developed negatives use the earlier camera unchanged.
"""
from paper import S, sk
from voyage_photos import Print

def soft(t,a,b):
    h=max(0.,min(1.,(t-a)/(b-a)))
    return h**3*(10.+h*(6.*h-15.))

def projection(card,t):
    # Pick up the print's existing approach. Ease to a stop before the
    # first pad contact (1.241); yield only when the flower pins (1.7275).
    dolly=S(t,.097,1.189)*(1.-S(t,1.722,2.801))
    lift=soft(t,.14,1.488)*(1.-soft(t,1.694,2.741))
    bank=soft(t,.229,1.416)*(1.-soft(t,1.722,2.798))
    cx,cy=card.point()
    ox,oy=card.origin
    z=card.z/(1.+.204*dolly)
    x=(cx-71.*dolly-ox)*z/card.lens
    y=(cy+16.*lift-oy)*z/card.lens
    held=Print(card.n,x,y,z,480.,card.yaw,card.pitch,card.roll-4.87*bank)

    # The flower and the contact glints are authored in screen space,
    # but the paw and ship live in the print. Use the same perspective
    # change for both; don't recompute the paw solve in another space.
    inv=sk.Matrix()
    if not card.matrix.invert(inv):return None
    mat=held.matrix
    mat.preConcat(inv)
    mat.postTranslate(ox,oy)
    mat.preTranslate(-ox,-oy)
    return mat

def install():
    import tender,pinwheel
    if getattr(tender,'_harbour43',False):return
    expose=tender.develop
    adorn=pinwheel.draw
    def develop(v,card,t,gold=True):
        if .097<t<2.801 and abs(v.t-t-176.42)<1.e-5:
            mat=projection(card,t)
            if mat is not None:
                card._harbour43=mat
                with v.at():
                    v.c.concat(mat)
                    return expose(v,card,t,gold)
        return expose(v,card,t,gold)
    def flower(v,t,card):
        mat=getattr(card,'_harbour43',None)
        if mat is not None and .097<t<2.801 and abs(v.t-t-176.42)<1.e-5:
            with v.at():
                v.c.concat(mat)
                return adorn(v,t,card)
        return adorn(v,t,card)
    tender.develop=develop
    pinwheel.draw=flower
    tender._harbour43=True
