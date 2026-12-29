"""A forefinger rolls towards the light and springs back when she notices it.
Append to Snapline01, SparkLook01, Curlicue93_04 after the first gaze animation.
The framing thumbs, second star, pupil, elbow and camera stay in their own rigs."""
from contextvars import ContextVar
from functools import wraps
from math import cos, radians, sin, pi
import framehands as rig
import dayframe26 as light
import finderpose as finder
from paper import P,C
from acting_curves import Curve
from paper import S,Paper,sk,shape,pm

ink,cream=0xff152545,0xfffdf2e3
_guard=ContextVar('silverindex442',default=None)

# She catches sight of the light on the first finger. The palm has
# already stopped. The distal joint stays curled for one more exposure.
flex=Curve(3172.,0.,3183.,.13,3191.6,1.,3199.4,.22,3203.3,0.,
           3208.,.05,3218.,.11,3229.,0.)
open_side=Curve(3173.,0.,3185.,.06,3192.,-.04,3202.4,1.,3208.1,.83,
                3216.8,.3,3221.,.22,3231.,0.)


class Digit:
    root=((404.,481.),(426.7,410.2),(434.5,364.),(433.5,324.))
    def __init__(self,f):
        self.f=f
        self.bones=[]
        q=self.root[0]
        curl,fan,carry=.81,1.,1.29
        for i,(p,r)in enumerate(zip(self.root,self.root[1:])):
            rest=(5.,13.,14.)[i]
            u=flex(f-i*1.39)*curl
            v=open_side(f-i*1.16)*fan
            g=radians((1.1,3.3,8.9)[i]*u*carry-(1.74,4.03,4.92)[i]*v)
            phi=rest+(5.1,20.,32.)[i]*u-(3.,7.,9.)[i]*v
            k=cos(radians(phi))/cos(radians(rest))
            dx,dy=r[0]-p[0],r[1]-p[1]
            c,s=cos(g),sin(g)
            m=(k-1.)/(dx*dx+dy*dy)
            a,b=1.+m*dx*dx,m*dx*dy
            d=1.+m*dy*dy
            # Project the longitudinal component in depth, the width
            # is the radius of a tapered cylinder normal to its axis.
            self.bones.append((q[0],q[1],c*a-s*b,c*b-s*d,s*a+c*b,s*b+c*d))
            q=self.bone(i,*r)
        self.blend=S(f,3167.,3174.)*(1.-S(f,3233.,3239.))
        self.tip=self.p(433.5,324.)
    def bone(self,i,x,y):
        a,b,c,d,e,g=self.bones[i]
        u,v=self.root[i]
        return a+c*(x-u)+d*(y-v), b+e*(x-u)+g*(y-v)
    def p(self,x,y):
        i=2 if y<365 else (1 if y<411 else 0)
        j=1 if y<386 else 0
        if 355<y<373 or 401<y<419:
            mid=364. if j else 410.
            a,b=self.bone(j,x,y)
            c,d=self.bone(j+1,x,y)
            w=S(y,mid-9.,mid+9.)
            u,v=w*a+(1.-w)*c,w*b+(1.-w)*d
        else:u,v=self.bone(i,x,y)
        k=S(458.-y,2.3,39.)
        return x+(u-x)*k,y+(v-y)*k
    def path(self,ops):
        return [tuple(z for i in range(0,len(k),2)for z in self.p(k[i],k[i+1]))for k in ops]

def cel(v,hand):
    # Behind the upright finger are her fringe, a small plane of skin,
    # the exposed eyebrow and the cast shadow running down the temple.
    v.curve([(380.,473.),(389.,469.,392.,454.,396.,448.),
             (402.,433.,407.,406.,411.7,389.),(419.,349.,420.,322.,431.,320.1),
             (446.,316.,454.,342.,452.,368.),(450.,399.,442.,428.,435.,456.),
             (431.,467.,431.,478.,430.,489.),(397.,479.),(384.,477.),()],ink)
    v.curve([(453.3,329.),(447.,344.,442.6,367.,443.,390.),
         (441.,407.,444.,417.,451.,429.),(453.,404.),(456.,370.),(457.,339.),()],cream)
    v.curve([(437.,353.),(444.,345.,455.,337.,467.,334.47),
             (469.,338.88),(455.,341.9,444.,348.,437.,353.),()],ink)
    v.curve([(437.,314.),(446.,314.),(445.,324.),(435.,332.),()],ink)
    v.curve([(442.25,312.),(445.73,311.2),(443.51,316.,441.43,320.5,439.8,324.),
             (440.,320.5,441.46,313.17,442.25,312.),()],cream)
    with v.at():
        v.c.clipPath(shape((454.,332.),(441.,356.,439.,401.,447.,415.),(476.,416.),(472.,330.),()),sk.ClipOp.kIntersect,True)
        v.curve(hand.path([(442.,334.),(456.,353.,444.,388.,435.,433.),
             (447.,422.),(458.,393.,463.,353.,442.,334.),()]),0xfff0a66b,0.,.231)
    # Both cubic flanks are oriented root to pad, then return to knuckle.
    rim=hand.path([(380.1,478.9),(398.,469.,401.7,445.,411.,411.),
          (415.6,393.,419.3,374.,421.1,363.),
          (423.,346.,422.9,326.,429.1,323.6),
          (433.6,321.31,438.1,323.9,441.4,328.9),
          (447.4,336.4,449.7,350.4,449.8,363.2),
          (450.1,376.,447.9,394.,444.5,410.4),
          (440.4,431.3,435.7,450.,432.9,467.6),
          (430.8,481.,429.9,491.,429.,500.)])
    v.curve(rim+[(380.,482.),()],cream)
    v.curve(rim,ink,2.94)
    v.curve(hand.path([(427.3,354.),(428.,329.1,436.,314.,447.3,347.),
             (441.,335.,434.7,331.,427.3,354.),()]),0xfffffefa,0.,.88)
    v.curve(hand.path([(421.1,407.8),(424.5,411.2,430.5,412.3,436.1,407.4),
             (435.,412.8,426.,416.3,421.1,407.8),()]),0xffcb794b,0.,.55)
    light.shade(v,hand.path([(424.,433.),(422.,470.,402.,486.,393.,487.),
             (424.6,503.5),(427.,481.,432.,460.,441.,421.),
             (433.,461.,434.,470.,423.,495.),(409.,485.),
             (423.,459.,424.,433.),()]),.32)

# The curled fingers and their web remain on the original foreground.
def place(c,hand):
    v=Paper(c,hand.f/60.)
    clip=[(369.,299.),(462.,299.),(466.,361.),(462.,381.,454.,391.,453.5,400.),(450.,404.,451.,410.,450.5,420.),(444.,441.),(440.,475.),
          (431.,495.),(426.,501.8,408.,489.4,377.,465.),(367.,469.),()]
    with v.at():
        c.clipPath(shape(*clip),sk.ClipOp.kIntersect,True)
        c.saveLayer(None,pm(0xffffffff,hand.blend))
        try:
            cel(v,hand)
            edge=sk.Paint()
            edge.setShader(sk.GradientShader.MakeLinear([(0.,429.),(0.,462.)],[0xffffffff,0x00ffffff]))
            edge.setBlendMode(sk.BlendMode.kDstIn)
            c.drawPaint(edge)
        finally:c.restore()

def install():
    orig=rig.hands
    if getattr(orig,'_silverindex',False):return
    shade0=light.shade
    @wraps(shade0)
    def ride(v,ops,k,*a,**keys):
        hand=_guard.get()
        if hand and ops[0]==(445.,338.):
            return shade0(v,ops,k*(1.-hand.blend),*a,**keys)
        return shade0(v,ops,k,*a,**keys)
    @wraps(orig)
    def play(c,t):
        f=60.*t
        if not 3167.<f<3239.:return orig(c,t)
        hand=Digit(f)
        token=_guard.set(hand)
        try:
            orig(c,t)
            place(c,hand)
        finally:_guard.reset(token)
    import b_street as shot
    glint=shot.exposure
    @wraps(glint)
    def flash(v,p):
        t=v.t
        if not 53.269<t<53.269+.447:
            return glint(v,p)
        u=(t-53.269)/.447
        rad=28.5*sin(pi*u)**1.44
        k=Digit(60.*t)
        # A spark sheds from the outer pad on the rebound. Do not attach
        # it rigidly to her fingertip once it has left the hand.
        x,y=k.tip
        grip=1.-S(u,.02,.34)
        ex=Curve(0.,431.,.18,406.5,.31,400.2,.55,397.5,.83,391.8,1.,384.5)
        ey=Curve(0.,336.,.22,324.5,.55,324.1,1.,326.1)
        x=ex(u)+grip*((x-10.)-ex(u))-.93*rad*grip
        y=ey(u)+grip*(y+1.6-ey(u))
        theta=-28.+24.*(u-.5)
        h,a=finder.framepose(t,p)
        with v.at(966,1132,h/1254.,a):
            v.c.translate(-627.,-1254.)
            v.star(x,y,1.07*rad,P,1.,theta,.886)
            v.star(x,y,.592*rad,C,1.,theta,.886)
            v.dot(x-.95*rad,y+.386*rad,.116*rad,C)
    shot.exposure=flash
    play._silverindex=True
    rig.hands=play
    light.shade=ride
