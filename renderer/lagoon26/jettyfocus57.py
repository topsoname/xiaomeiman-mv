"""Hold focus on the red pennant as the two far borders pass by it,
then settle at the depth of the lighthouse. Lettering stays in focus."""
from paper import *
from relay import tint
import seafold as sea
pick=6
def rack(v,t):
    if not pick or not 191.736<t<192.79:return
    x,y,z,yaw,tilt,roll=sea.rock(t)
    # Follow the crossing rather than hunting from frame edge to edge.
    k=S(t,191.736,192.077)*(1.-S(t,192.435,192.79))
    if k<.002:return
    aperture,r,beta=[(85.,1265.,.944),(166.,356.,1.),(213.,185.,.972),(219.,254.,.987),(153.,385.,.972),(197.,288.,.993)][pick-1]
    film=2260.
    focus=2138.+192.*(1.-z)
    sigma=.25*aperture*film*(1./focus-1./film)
    b=sk.ImageFilters.Blur(sigma,sigma,sk.TileMode.kClamp)
    x+=14.*z
    y-=80.*z
    yscale=[1.,1.,1.,1.85,1.25,1.49][pick-1]
    rect=rect4(x-r-38.,y-r*yscale-38.,2.*r+76.,2.*r*yscale+76.)
    alpha=k*beta
    mask=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
    grad=sk.GradientShader.MakeRadial((x,y),r,
        [tint(WH,w*alpha)for w in (1.,.995,.818,.503,.114,.002,.0)],[0.,.3,.493,.68,.878,.979,1.])
    if yscale!=1.:grad=grad.makeWithLocalMatrix(sk.Matrix.MakeAll(1.,.0,.0,.0,yscale,y*(1.-yscale),0.,0.,1.))
    mask.setShader(grad)
    with v.at():
        v.c.clipRect(rect)
        v.c.saveLayer(sk.Canvas.SaveLayerRec(rect,sk.Paint(),b,0))
        v.c.drawPaint(mask)
        v.end()
def install():
    before=sea.bow
    if getattr(before,'_focus57',False):return
    def shot(v,t):
        rack(v,t)
        return before(v,t)
    shot._focus57=True
    sea.bow=shot
