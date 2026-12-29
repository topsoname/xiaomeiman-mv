"""The two vermilion letters share the cat's single upward arc.
Only the outgoing daytime cat shot receives the alternate drawing.
"""
import paper as p
from cut import shots

def letters(v):
    now=v.t
    text,cues=p.Q['romantic']
    up=p.S(now,71.613,72.455)
    return_tilt=.9*p.S(now,72.064,72.48)
    angle=-5.4-2.63*up+return_tilt
    y=637.-5.6*p.event(now,71.663,.982)
    with v.at(1545.,y,1.,angle):
        for j in range(2):
            t=now-cues[5+j]+.15+.060*j
            if t<=0.:continue
            approach=1.-p.arrive(t,.0,.24 if j else .263)
            scale=.927+.073*p.fly(t,.0,.284,1.18)
            opacity=p.S(t,.0,.138+.015*j)
            v.char(text[5+j],(j-.5)*222.,approach*(38.-8.*j),
                   204.*scale,p.R,'m900',opacity,2.18*approach)

class _Cat:
    def __init__(self,v):self.v=v
    def __getattr__(self,k):return getattr(self.v,k)
    def sing(self,*args,**kw):
        if len(args)==8 and args[0]=='romantic' and args[1]==1548 and args[7]==5:
            return letters(self.v)
        return self.v.sing(*args,**kw)

def install():
    shot=next(s for s in shots if s.name=='muddle' and s.start==70.558)
    prior=shot.fn
    if getattr(prior,'_shared_swell',False):return
    def play(v,*args,**kw):
        if 71.46<=v.t<72.8:v=_Cat(v)
        return prior(v,*args,**kw)
    play._shared_swell=True
    shot.fn=play
