"""The spun-sugar bloom settles over the temple.

Preserve the flying emblem and the local painted head. Carry the pearl and
enamel through their common turn, with a cast only once the comb sits
against the hair. Both painting passes use the host masks and exposure.
"""
from paper import sk,shape,C,WH,S
import cottoncloud as cotton
import gesture

# Anchors in the character's local 1254 x 1254 layout, y grows downwards.
CENTER=542.94+237.28j
LOOP=((-17.4,-25.8),
      (-31.8,-34.8,-55.7,-36.7,-66.7,-17.9),(-77.7,.9,-55.1,19.5,-36.4,14.2),
      (-53.3,22.6,-65.3,50.1,-46.2,61.1),(-27.2,72.1,-6.7,52.6,-2.4,35.2),
      (.5,53.4,20.4,66.9,38.,56.6),(55.5,46.4,49.8,20.,32.6,12.2),
      (49.8,14.8,75.3,3.4,69.8,-18.6),(64.2,-40.5,33.6,-33.,23.6,-25.8),
      (40.1,-40.5,30.7,-68.5,8.5,-68.2),(-13.7,-67.8,-27.3,-44.8,-17.4,-25.8),())

# The top petal turns away from the sugar. The broad edge faces it.
TOP=((2.66,-66.58),
     (17.48,-71.07,34.61,-59.09,31.8,-42.15),
     (29.73,-55.37,17.53,-64.57,2.66,-66.58),())
RIM=((32.59,-28.2),
     (45.13,-37.66,64.51,-32.73,69.8,-18.85),
     (62.83,-26.91,48.66,-32.,32.59,-28.2),())
BONUS=((-54.57,-28.),(-45.14,-34.57,-30.5,-33.23,-21.8,-27.18),
      (-33.18,-30.96,-43.8,-30.96,-54.57,-28.),())
GLASS=((11.2,-66.73),(14.,-67.12,19.4,-65.97,21.35,-63.86),
      (18.1,-64.45,13.8,-65.82,11.2,-66.73),())
TURN=((49.86,-32.7),(54.33,-33.,58.63,-31.13,60.12,-29.55),
      (57.64,-30.08,52.48,-31.45,49.86,-32.7),())

def contact(v,n):
    c=S(n,2268.62,2279.3)
    if c<.001:return
    shape0=shape(*LOOP)
    with v.at():
        v.clipshape(shape0,True)
        with v.at(-3.77,6.16):
            v.path(shape0,0xff041534,a=c*.542)

def jewel(v,n):
    q=S(n,2298.,2307.)-S(n,2307.,2322.)
    with v.at(-1.58,2.64,17.21,-34.,15.66):
        v.dot(0.,0.,1.,0xffba291c,a=.425)
    with v.at(0.,0.,16.17,-34.,14.72):
        v.dot(0.,0.,1.,C)
        v.disc(0.,0.,1.)
        v.c.rotate(34.)
        v.curve([(.917,.22),(.427,1.,-.505,.831,-.968,-.083),
                (-1.35,-.847),(-1.35,1.35),(1.35,1.35),(1.35,-.47),()],0xffffc273,a=.69)
        v.dot(.203+.021*q,-.35,.279+.017*q,WH,a=.953)

def facet(v,n,g):
    a=S(n,2287.,2306.)-S(n,2309.,2329.)
    v.curve(TOP,0xffffac57,a=g*(.547+.098*a))
    v.curve(RIM,0xffffaa62,a=g*(.647+.122*a))
    v.curve(GLASS,C,a=g*(.239+.198*a))
    v.curve(TURN,C,a=g*(.28+.192*a))
    v.curve(BONUS,0xffffad62,a=g*(.116+.069*a))

def ceramic(v,n,front=False):
    g=S(n,2265.86,2275.61)
    if g<.001:return
    if not front:contact(v,n)
    facet(v,n,S(g,.087,1.))
    if g<1.:
        paint=sk.Paint()
        paint.setAlphaf(g)
        v.c.saveLayer(sk.Rect.MakeLTRB(-25.,-25.,25.,25.),paint)
        try:jewel(v,n)
        finally:v.c.restore()
    else:jewel(v,n)


def install():
    coat,flight=cotton.coat,gesture.bloom
    if getattr(coat,'_seed92',False):return

    def layer(v):
        coat(v)
        n=v.t*60.
        if 2265.86<n<2356.:
            with v.at(CENTER.real,CENTER.imag):ceramic(v,n)

    def turn(v,u):
        t=v.t
        n=t*60.
        if not 2265.86<n<2285.:return flight(v,u)
        x,y,_,r,_,q=gesture.sprig(u)
        if r<1.:return flight(v,u)
        # The flying pin and the fitted drawing have separate silhouettes.
        # Ease the former onto the latter in temple coordinates while the
        # first drawing is still opaque. The original dissolve follows.
        _,_,scale,rot=cotton.easel((t-37.745)/1.417)
        aim=cotton.screen(t,CENTER+.25+.13j)
        arc=S(n,2266.3,2276.67)
        w=1.+(1.0841*scale*63./r-1.)*arc
        h=1.+(1.0756*scale*63./r-1.)*arc
        z=complex(x,y)+(aim-complex(x,y))*arc
        with v.at(z.real,z.imag,w,(rot+2.47-98.*(q-1.))*arc,h):
            v.c.translate(-x,-y)
            flight(v,u)
        # Settle the small centre a fraction later as the hand lets go.
        point=cotton.screen(t,CENTER)
        at=S(n,2267.47,2276.4)
        with v.at(x+(point.real-x)*at,y+(point.imag-y)*at,
                  r/63.*.887*(1.-at)+scale*at,98.*(q-1.)*(1.-at)+rot*at):
            ceramic(v,n,True)

    layer._seed92=True
    cotton.coat=layer
    gesture.bloom=turn
