"""Three light leaves, following the same pressure front from the bay.
The heavy vermilion one brakes first. The paler one is still on the far
side of the current while the dark leaf starts to twist."""
from paper import *
from indicate import xy,turn
from acting_curves import Curve as K
import brises as bay
pick=7
travel=K(-17,-175.,0,-54.,18,94.,37,298.,52,439.,67,614.,88,829.,111,918.)
lift=[
 K(-8,162.,6,186.,19,209.,30,183.,42,126.,50,108.,63,135.,72,103.,96,-61.),
 K(-8,183.,5,143.,17,105.,29,113.,44,160.,57,115.,68,82.,80,56.,96,-28.),
 K(-8,88.,10,127.,22,150.,39,79.,46,68.,57,103.,69,107.,83,64.,94,37.)]
twist=[
 K(-4,14.,17,4.,30,-46.,45,-39.,56,12.,60,18.,83,-61.,102,-39.),
 K(-4,-31.,14,-14.,25,14.,36,6.,52,-61.,64,-26.,78,-33.,86,-68.),
 K(-14,28.,12,6.,25,-35.,30,-56.,42,-23.,55,17.,68,-32.,87,-57.)]
bank=[
 K(-9,88.,11,27.,18,11.,37,-59.,46,-44.,59,-132.,70,-156.,86,-89.),
 K(-3,-48.,15,-64.,28,-126.,44,-156.,61,-93.,78,-28.,95,53.),
 K(-9,-32.,4,-56.,17,-124.,30,-137.,52,-212.,70,-153.,92,-79.)]
def drift(n,j,i):
    liftAway=i>6
    if liftAway:i-=3
    d,pace,high,sway,tidal,rock=[
      ((.0,9.,19.),(1.,1.,1.),(3.,-.0,-8.),.954,.928,.986),
      ((.0,15.,26.),(1.,1.07,1.155),(-3.,-28.,-42.),.698,.742,1.),
      ((.0,10.,22.),(1.,.995,1.06),(-3.,-11.,-26.),.573,.45,.841),
      ((.0,14.,28.),(1.,1.029,1.126),(0.,-24.,-26.),.543,.863,.906),
      ((.0,13.,24.),(1.,.985,1.037),(-3.,-18.,-26.),.444,.537,.977),
      ((.0,16.,25.),(1.,1.032,1.076),(-8.,-23.,-38.),.8,.905,.922)][i-1]
    f=(n-3903.-d[j])*pace[j]
    x=travel(f)+tidal*(16.,-14.,11.)[j]*sin(.122*f+j)
    up=(161.-13.*j)+42.*cos((f-11.)*.064)-.86*f
    y=lerp(up,lift[j](f),sway)+high[j]
    if i>3:
        x+=(-.4,1.4,-.14)[j]*.5*(f-51.+sqrt((f-51.)**2+28.))
        y+=((-38.,6.,-8.),(-36.,2.,-7.),(-21.,.0,7.))[i-4][j]*S(f,45.,69.)
        y+=(0.,12.,28.)[j]*S(f,41.,69.)
    r=twist[j](f)*tidal-8.
    if i>3:r-=S(f,51.,65.)*13.
    b=bank[j](f-1.84)*rock
    k=sin(radians(bank[j](f-5.6)))*.131
    if i>3:k*=.47
    z=1.-S(n,3960.+j*3.5,3987.+4.25*j)
    if liftAway:
        # The shared gust opens an arc into the sky. Let the coloured
        # tips travel out of frame before the next change of light.
        u=(n-(3961.+5.91*j))/(30.+j*1.44)
        y-=(173.+27.*j)*S(u)
        r-=31.*S(u+.48)-7.*S(u-.13)
        b+=S(u+.423)*(37.,-76.,56.)[j]
        z=1.-.42*S(n,3955.+j*3.,3985.+7.*j)
        y+=(.0,8.,42.)[j]*S(n,3939.,3965.)
        x-=S(n,3939.,3961.)*(.0,0.,16.)[j]
    s=(92.,74.,58.)[j]*(.945+.073*cos(.107*f+.302*j))*z
    return x,y,s,r,b,k
def draw(v,x,y,w,r,b,k,j):
    if w<.04:return
    wind=radians(b)
    face=cos(wind)
    arch=sin(wind)*.044+k
    normal=(R,N,0xffa7cfee)[j]
    light=(0xffff9b55,0xff547ac9,0xff86bafa)[j]
    ink=mix(normal,light,.553*(1.-S(face,-.61,.34))+.235*abs(sin(wind)))
    # Lift the tip ahead of the stalk. A very narrow profile still has
    # thickness and an unbroken edge where the stalk meets the blade.
    with v.at(x,y,w,r):
        thick=min(.14,5.75/max(1.,w))
        h=thick+(.993-thick)*abs(face)
        rib=arch-.038*face
        stem=.076*face-.58*rib
        v.curve([(-.716,stem-.022),
                 (-.632,.54*stem-.019,-.551,-.228*rib-.021,-.5,-.019),
                 (-.456,.162*rib-.014,-.394,.364*rib-.015,-.361,.466*rib),
                 (-.401,.34*rib+.012,-.447,.205*rib+.018,-.5,.019),
                 (-.565,-.197*rib+.023,-.636,.67*stem+.015,-.711,stem+.021),()],ink)
        # Shared X abscissae keep both curves ordered even on edge.
        ax=-.172-.037*h
        bx=.175-.024*h
        v.curve([(-.5,.0),(ax,1.34*rib-.36*h,bx,1.34*rib-.295*h,.5,.0),
                   (bx,1.34*rib+.289*h,ax,1.34*rib+.433*h,-.5,.0),()],ink)
        if h>.23:
            with v.at():
                v.curve([(-.406,.319*rib),(-.196,1.09*rib-.026*face,.04,1.18*rib-.05*face,.347,.504*rib),
                        (.041,1.28*rib,-.16,1.21*rib+.02*face,-.415,.351*rib),()],C,a=.92*S(h,.23,.51))
                v.curve([(-.199,.844*rib),(-.141,rib-.01*face,-.095,rib+.106*face,-.052,rib+.156*face),
                      (-.096,rib+.056*face,-.087,rib+.0*face,-.171,.893*rib),()],C,a=.9*S(h,.506,.73))
def stream(v,t):
    if not pick:return prior(v,t)
    n=60.*t
    if not 3890.<n<4009.:return
    for j in (2,1,0):draw(v,*drift(n,j,pick),j)
def install():
    global prior
    if bay.seeds is stream:return
    prior=bay.seeds
    bay.seeds=stream
