"""Rolling cotton cuff on the whale passenger, after breeze430_pass.

Only the sleeve above the kitten moves. Work in the aeronaut cel, under
the existing fingers and elbow. Both original shoulder poses still supply
the hand, pupil, chin, kitten and camera. No image or clock replacement.
"""
from functools import wraps
from paper import S,shape,Paper,sk
import rideleg,rideface
import release224_pass as arm
from indicate import xy,stamp,turn

EDGE=0xff152543
COTTON=0xfffceddb
LINING=0xff162644
TOP=387.8+307.2j
HEM=374.2+454.3j

def window(t,spine):
    # Above the kitten's ear, inside the original fold. Coordinates are
    # the unrotated passenger cel, before the tilt of the upper body.
    tilt=spine and spine.START<t<spine.END
    s=0.
    if tilt:d,s,_=spine.placement(t)
    u=t-rideface.ZERO
    k=rideface.kit(u-.049)
    c=rideface.chin(u)
    # Join the two strokes perpendicular to their original tangents.
    A=465.05+1j*(372.85-.35*c+.4*k)
    B=444.5+1j*(495.53+.09*c-3.86*k+1.79*s)
    p=shape((285,266),(445,266),xy(A+1.2-7.7j),xy(A-7.+.5j),(444.,369.45),
            (433,426),(434,469),xy(B-2.-4.6j),xy(B-8.+6.3j),
            (409,487),(387,474),(285,474),())
    if tilt:
        r=turn(s)
        p.transform(sk.Matrix.MakeAll(r.real,-r.imag,d.real,r.imag,r.real,d.imag,0.,0.,1.))
    return p,A,B

class Passenger(Paper):
    """Apply a second cutout only while printing the aeronaut body."""
    def __init__(self,v,spine):
        self.__dict__.update(v.__dict__)
        self.mask,self.shoulder,self.armpit=window(v.t,spine)
        self.opened=False
    def clipshape(self,path,inv=False):
        super().clipshape(path,inv)
        if inv and path is rideleg.oldlegs():
            super().clipshape(self.mask,True)
            self.opened=True

class Cuff:
    def __init__(self,t,q):
        f=t*60.
        s=max(0.,min(1.016,-q.a/56.4))*S(f,10503.,10509.)
        # The free lower edge trails the top through the elbow bend.
        u=s*(.78+.22*s)
        v=u*(.52+.48*s)
        self.u,self.v=u,v
        self.top=TOP+u*(-43.+51.j)
        self.hem=HEM+v*(30.+14.4j)
        self.factor=(self.hem-self.top)/(HEM-TOP)
    def at(self,z):
        return self.top+self.factor*(z-TOP)
    def ink(self,v,q):
        T,L=self.top,self.hem
        u,w=self.u,self.v
        # Two joins into the uncut shoulder and the underarm seam.
        A,B=v.shoulder,v.armpit
        X=422.+333.j+u*(-44.+22.j)
        # Round the lip into the shoulder. Both tangent directions meet
        # the original sliver of ink at the crease just below her collar.
        crown=8.-(.75+4.05*u)*1j
        upper=[xy(T),stamp(T+crown,X-8.-(2.8-3.8*u)*1j,X),
               stamp(X+12.-u*2.-(2.+1.25*u)*1j,A-13.-(13.2+1.5*u)*1j,A)]
        # Evaluate the binding directly on the uninterrupted lower arc.
        V=self.at(361.+417.j)
        D=B-(B-L).real*(.335+.196j)
        E=L+arm.unit(L-V)*(7.3+3.4*w)
        z=.5-.1*w
        Y=(1-z)**3*B+3*z*(1-z)**2*D+3*z*z*(1-z)*E+z**3*L
        lower=[xy(B),stamp(D,E,L)]
        outer=[xy(L),stamp(V,self.at(357.+354.j),self.at(369.+325.j)),
               stamp(self.at(373.+315.j),T-crown*.89,T)]
        body=upper+[xy(A-4.+2.8j),(445.,371.04),(436.,423),(438,470),xy(B-1.-5.j)]+lower+outer[1:]+[()]
        v.curve(body,COTTON)
        v.curve(upper,EDGE,4.18)
        v.curve([xy(A-2.+1.j),stamp(A+2.+5.j,A+7.+9.j,A+10.3+10.9j),
                 stamp(A+7.+5.j,A+4.+1.j,A+.5-1.9j),()],EDGE)
        v.curve(lower,EDGE,4.74)
        v.curve(outer,EDGE,3.65)
        v.curve([xy(X),stamp(X+10.+36.j,Y+15.+(-38.-6.*w)*1j,Y)],EDGE,2.88)
        # The mouth of the sleeve turns with the humerus. The front arc
        # conceals the end of the arm, the back one remains inside it.
        m=self.at
        # Keep the small crescent of cotton inside the top edge constant
        # in projection as the oval is seen more end-on.
        h=315.19+.10*u+2.34*u*(1.-u)
        I=m(384.+1j*h)
        J=m(375.+451.2j)
        self.front=[xy(I),stamp(m(396.8+1j*(h+2.16)),m(397.8+337.8j),m(397.6+356.2j)),
                    stamp(m(397.2+390.j),m(384.+426.7j),J)]
        self.back=[xy(J),stamp(m(366.+420.j),m(360.+366.j),m(367.+341.j)),
                   stamp(m(370.2+326.5j),m(375.4+1j*(h-.68)),I)]
        v.curve(self.front+self.back[1:]+[()],LINING)
        v.curve(self.back,EDGE,3.48)
        with v.at():
            v.clipshape(shape(*(self.front+self.back[1:]+[()])))
            v.curve([xy(m(363+362j)),stamp(m(365+323j),m(381+292j),m(397+348j)),
                     stamp(m(387+332j),m(371+341j),m(363+362j)),()],0xff334769,a=.73*q.roll)
        # Preserve the original outer gate above the cuff and below the
        # elbow. The hand keeps its original subpixel antialiasing.
        self.aperture=shape((-299,-300),(389,-300),(389,290),*self.front,
                            (358,655),(-299,655),())

class Light:
    """Carry the two warm casts with the rim. Leave the forearm alone."""
    def __init__(self,v,cuff):
        self.v=v
        self.cuff=cuff
    def __getattr__(self,k):
        return getattr(self.v,k)
    def curve(self,ops,c,*arg,**kw):
        if c in (0xffd87651,0xffd38151):
            m=self.cuff.at
            u=self.cuff.u
            if c==0xffd87651:
                a,b=ops[1][-2:]
                ops=[(352.+10.*u,278.+42.*u),ops[1][:4]+(a+33.*u,b-16.*u),*ops[2:]]
            ops=[tuple(a for j in range(0,len(op),2)for a in xy(m(complex(*op[j:j+2]))))
                 for op in ops]
        return self.v.curve(ops,c,*arg,**kw)

def draw(v,p):
    q=arm.Arm(v.t,p,arm.RELEASE)
    h=arm.grip(v.t,q,arm.RELEASE)
    cuff=Cuff(v.t,q)
    cuff.ink(v,q)
    with v.at():
        v.clipshape(cuff.aperture)
        a,b=arm.bone(q)
        path=arm.outline(h,a,b)
        v.path(path,arm.C)
        arm.shade(Light(v,cuff),h,b,path)
        arm.digits(v,h,path)
    v.curve(cuff.front,EDGE,3.89)
    return path

def install():
    old=rideleg.compose
    original=arm.draw
    if getattr(old,'_sleeve468',False):return
    if not getattr(arm,'_breeze430',False):raise RuntimeError('append after breeze430_pass')
    if getattr(old,'_noon19',False):
        import noon19_rise as spine
    else:
        spine=None
    @wraps(old)
    def compose(v,legs):
        # The flower has cleared the finger. Switch back under cloud.
        if not 10503.5<v.t*60.<10573.5:return old(v,legs)
        return old(Passenger(v,spine),legs)
    @wraps(original)
    def ink(v,p):
        if not isinstance(v,Passenger) or not v.opened:return original(v,p)
        return draw(v,p)
    compose._sleeve468=True
    rideleg.compose=compose
    arm.draw=ink
