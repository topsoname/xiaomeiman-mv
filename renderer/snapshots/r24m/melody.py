"""A staff drawn in the same ink as the sea. Each attack gives the lines
a travelling ripple. The lowest separate thread carries the running kitten.
"""
from paper import *
from gait import score_bound
from dataclasses import dataclass

ZERO=101.485
CUES=Q['sing'][1]
XPOS=(252.,459.,658.,853.,1050.,1286.,1570.)
# The seven syllables are represented by their melodic targets, not the
# microtonal slides between notes. Position in half-spaces from the B line.
STEPS=(7,2,2,2,2,3,5)
SPACE=39.5
INKS=(N,N,N,R,N,R,R)
SIZES=(153.,153.,153.,153.,119.,222.,229.)
UPPER=(380.,259.,252.,265.,262.,297.,323.)
STEM=138.
@dataclass(frozen=True)
class Note:
    x:float
    y:float
    w:float
    h:float
    angle:float
    rise:float
    scale:float
    ink:int=N
    tails:int=2
def water(x,u):return 684.+84.*sin(x/331.+1.7*u)+x*.026
def tilt(x,u):return degrees(atan(84./331.*cos(x/331.+1.7*u)+.026))
def flat(v):
    v.curve([(-4.,18.),(-4.,-42.),(2.,-44.),(2.,-12.),(8.,-20.,21.,-17.,21.,-8.),
             (21.,3.,4.,13.,-4.,18.),()],N)
    v.curve([(1.,11.),(15.,1.,17.,-12.,10.,-12.),(0.,-12.,1.,-2.,1.,11.),()],C)
def drawnote(v,n,open1=1.,open2=1.,apron=1.):
    # The head has a separate angle during the pickup. A white trap below the
    # flags keeps the blue of the wave from closing the counter of the note.
    x,y,W,H,A,d,z,c,count=n.x,n.y,n.w,n.h,n.angle,n.rise,n.scale,n.ink,n.tails
    if z<=.001:return
    with v.at(x,y,z,d):
        slide=A-d
        def head(back):
            with v.at(0.,0.,1.,slide):
                v.oval(0.,0.,W+9.5*apron if back else W,H+10.*apron if back else H,
                        C if back else c)
        if apron>.004:head(True)
        if open1>.0001:
            length=STEM*open1
            k=25.
            if apron>.001:
                v.line(k,-5.,k,-5.-length,C,8.05+10.1*apron)
            flags=[]
            for j in range(count):
                g=S(open2,.13*j,.87+.13*j)
                if g<.001:continue
                dx=-5.*j
                flags.append((38.*j*g-5.-length,g,dx))
            for cover in (True,False):
                if cover and apron<=.001:continue
                if not cover:v.line(k,-5.,k,-5.-length,c,8.2)
                for y0,g,dx in flags:
                    with v.at(k,y0,g):
                        flap=[(-3.,-.7),(7.,31.,54.+dx,36.,31.+dx,86.),
                              (36.+dx,54.,4.,43.,-3.,23.),()]
                        if cover:
                            v.curve(flap,C,10.7*apron)
                            v.curve([(-1.,2.),(29.+dx,35.,37.+dx,59.,31.+dx,85.),
                                     (14.+dx,70.,-2.,72.,-2.,58.),()],C)
                        else:v.curve(flap,c)
        head(False)
class Score:
    def __init__(self,t):
        self.t=t
        self.u=u=t-ZERO
        self.accents=[]
        for j,when in enumerate(CUES[:-1]):
            age=t-when
            if not -.14<age<.62:continue
            z=(7.,16.,17.,18.,13.,14.,24.)[j]
            k=(event(age,-.14,.42)-.37*event(age,.243,.373))
            self.accents.append((XPOS[j]+165*age,-k*z))
    def center(self,x):
        y=water(x,self.u)-66.
        for origin,weight in self.accents:y+=weight*exp(-((x-origin)/126.)**2)
        return y
    def slope(self,x):
        return degrees(atan2(self.center(x+2.)-self.center(x-2.),4.))
    def rail(self,x):return water(x,self.u)+246.
    def lines(self,v):
        # Sample all the rules from a single curve, keeping the note spacing.
        line=[(x,self.center(x)) for x in range(-7,1944,12)]
        for j in range(-2,3):
            v.poly([(x,y+j*SPACE) for x,y in line],N if j!=2 else R,4. if j!=2 else 8.)
        v.poly([(x,self.rail(x)) for x in range(-7,1944,12)],N,3)
    def note(self,i):
        x=XPOS[i];age=self.t-CUES[i]
        y=self.center(x)+.5*STEPS[i]*SPACE
        if i==1:y+=15.*(1.-S(age,0.,.119))
        k=fly(age,-.19,.38,1.2) if i else 1.
        lift=event(age,-.13,.43)
        z=k*(1.02+.072*lift)
        a=.87*self.slope(x)+3.6*cos(self.u*2+i)-19*(1-k)
        return Note(x,y,67.,43.,a-23.,a,z,INKS[i],2 if i<4 else 1 if i<6 else 0)
    def accidental(self,v):
        k=fly(self.t,101.676,.139,1.12)
        if k<.001:return
        x=XPOS[0]
        with v.at(x,self.center(x)+SPACE*3,k,self.slope(x)):
            v.line(-46.,0,48.,0,N,4.3)
            z=fly(self.t,101.69,.129,1.08)
            if z>.001:
                with v.at(-77.,SPACE*.5,.94*z):flat(v)
    def lyric(self,v,i):
        x=XPOS[i];age=self.t-CUES[i];u=self.u
        if age<-.19:return
        scale=fly(age,-.19,.38,1.2)
        b=(water(x,u)-722.)*.68+13.*sin(u*3.2+i*.69)
        angle=tilt(x,u)*.66-1.8
        v.char(Q['sing'][0][i],x,UPPER[i]+b+61.*(1-scale),SIZES[i]*scale,INKS[i],
               'm900',S(age,-.21,-.04),angle)
    def impact(self,v,i,note):
        f=self.t-CUES[i]
        if not -.06<f<.294:return
        q=S(f,-.06,.294)
        a=event(f,-.053,.197 if not i else .259)
        b=event(f,-.013,.177 if not i else .297)
        # Two small water marks on the downstroke. The first fades just
        # before the ears reach the curve. The others ring a little longer.
        angle=note.angle-(17. if not i else 0.)
        for k,g in enumerate((a,b)):
            if g<.008:continue
            arc=55.+k*7.
            length=73.-k*21.
            r=37.+16.*q+11.*k
            with v.at(note.x,note.y,1,angle):
                v.arc(0,0,r,arc,length,C,10.,g)
                v.arc(0,0,r,arc,length,note.ink,3.93,g)
    def cat(self,v):
        score_bound(v,self.u,self.rail)
    def petal(self,v):
        u=self.u
        v.flower(1612+190*S(u,1.9,3),158-67*sin(u*3.35),42*fly(u,1.57,.41),R,C,u*99)
    def front(self,v,first=True,petal=True):
        for i,when in enumerate(CUES[:-1]):
            self.lyric(v,i)
            if not i:self.accidental(v)
            if i and self.t<when-.19:continue
            n=self.note(i)
            self.impact(v,i,n)
            if i or first:drawnote(v,n)
        self.cat(v)
        if petal:self.petal(v)
def staff(v):
    m=Score(v.t)
    v.all(C);m.lines(v);m.front(v)
