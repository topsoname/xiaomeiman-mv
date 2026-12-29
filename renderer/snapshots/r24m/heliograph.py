"""The glint from the finder reaches the pin of the person it sees."""
from aureole import *
START=187.632
LOCK=188.018
CENTRE=275.33+328.23j
REVEAL=188.223
JOY=188.063
WET=189.587
def brooch(t):
 q=S(t,187.663,LOCK)
 arc=event(t,START,LOCK-START)
 c,r,a=blossom(t)
 c=lerp(c,CENTRE,q)+complex(16.,-85.)*arc
 return c,lerp(r,64.46,q),lerp(a,353.31,q)
def open_up(t):
 r=keys(t,((187.762,0.,0.),(187.872,189.,2438.),(187.949,337.,1594.),
           (188.007,469.,2769.),(188.057,609.,3210.),(188.101,801.,5478.),
           (188.177,1265.,5700.),
           (REVEAL,1424.,0.)))
 return lerp(brooch(t)[0],CEN,S(t,187.773,187.952)),r
# Two cubics per petal. Same topology from the round lens emblem to
# the flower drawn into the moving hair. See study/halo/lobe.py.
GRAPHIC=(
 complex(-0.347498,-0.478290),complex(-0.348119,-0.771668),complex(-0.192357,-1.010000),
 complex(-0.000000,-1.010000),complex(0.192357,-1.010000),complex(0.348119,-0.771668),
 complex(0.347498,-0.478290),complex(0.626325,-0.569539),complex(0.901126,-0.495049),
 complex(0.960567,-0.312107),complex(1.020009,-0.129165),complex(0.841474,0.092622),
 complex(0.562264,0.182691),complex(0.735209,0.419673),complex(0.749283,0.704043),
 complex(0.593663,0.817107),complex(0.438043,0.930172),complex(0.171941,0.828911),
 complex(-0.000000,0.591199),complex(-0.171941,0.828911),complex(-0.438043,0.930172),
 complex(-0.593663,0.817107),complex(-0.749283,0.704043),complex(-0.735209,0.419673),
 complex(-0.562264,0.182691),complex(-0.841474,0.092622),complex(-1.020009,-0.129165),
 complex(-0.960567,-0.312107),complex(-0.901126,-0.495049),complex(-0.626325,-0.569539),
)
INKED=(
 complex(-0.269624,-0.385881),complex(-0.438069,-0.734236),complex(-0.196019,-0.991951),
 complex(0.046959,-1.010304),complex(0.323201,-1.016646),complex(0.524532,-0.784760),
 complex(0.315613,-0.401216),complex(0.618263,-0.702251),complex(0.918387,-0.581055),
 complex(0.981076,-0.343028),complex(1.026871,-0.112044),complex(0.841328,0.160146),
 complex(0.455266,0.126102),complex(0.788467,0.311540),complex(0.730664,0.640749),
 complex(0.549069,0.788438),complex(0.393551,0.933290),complex(0.035683,0.882508),
 complex(-0.028732,0.490035),complex(-0.130713,0.865441),complex(-0.418884,0.978762),
 complex(-0.624855,0.847692),complex(-0.817236,0.701551),complex(-0.797366,0.381494),
 complex(-0.467378,0.186890),complex(-0.879261,0.244477),complex(-0.998077,-0.072661),
 complex(-0.896215,-0.278090),complex(-0.816692,-0.467576),complex(-0.558430,-0.594718),
)
def lapel(v,t,r,a):
 q=S(t,187.816,187.957)
 p=tuple(xy(lerp(z,w,q)) for z,w in zip(GRAPHIC,INKED))
 with v.at(0.,0.,r,a):
  ops=[p[0]]+[(*p[j+1],*p[j+2],*p[(j+3)%30]) for j in range(0,30,3)]
  v.curve([*ops,()],R)
  v.dot(0.,0.,lerp(.224,.212,q),C)
def arc_light(v,t):
 if t>188.084:return
 c,r,a=brooch(t)
 alpha=1.-S(t,LOCK-.001,188.061)
 f=S(t,187.669,187.817)
 with v.at(*xy(c)):
  if alpha<1.:v.c.saveLayerAlpha(None,round(255.*alpha))
  if f<1.:v.flower(0.,0.,r,C,R,a)
  if f>0.:
   with v.at():
    if f<1.:v.disc(0.,0.,r*1.012*f)
    if t>187.816:lapel(v,t,r,a)
    else:v.flower(0.,0.,r,R,C,a)
  if alpha<1.:v.c.restore()
def paper(v,t):
 from afterglint import pose
 pose(v,t,0)
def through(v,t):
 if t>=REVEAL:return paper(v,t)
 c,r=open_up(t)
 v.all(N)
 if r<478.:
  with v.at(CX,CY):housing(v,t,306.)
  beacon(v,t)
 if t<188.01:
  titles(v,t,1.-S(t,187.923,188.009))
 if r>0.:
  with v.at():
   v.disc(*xy(c),r)
   paper(v,t)
  v.dot(*xy(c),r,P,S(t,187.762,187.818),11.)
 arc_light(v,t)
