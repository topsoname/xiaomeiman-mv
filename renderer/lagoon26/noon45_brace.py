"""The camera's weight shifts once onto the left hand as the right index lifts.

Append after the selected shot's existing stack.  The index contact, thumb,
wrist tangents, spine of the forearm and the camera's projection remain live.
Exposure range 705..929.  All dimensions are in the actor's palm plane.
"""
from functools import wraps
from paper import S
from sunpalm import Support,xy

# The last three fingers relax in order and curl back under the camera.
# The near end of the index never leaves the rim. The heel comes from Arm.
REST=((562.,817.,570.,822.,575.,829.),
  (566.,825.,564.,832.,570.,841.),
  (573.,846.,579.,852.,588.,857.),
  (582.,857.,583.,865.,594.,872.),
  (599.,875.,604.,878.,612.,880.),
  (610.,887.,621.,892.,626.,894.),
  (645.,904.,654.,920.,660.,927.))
REACH=((562.,816.,569.12,821.8,575.,828.33),
  (560.96,822.38,552.26,829.,561.2,839.72),
  (565.22,845.29,573.19,849.18,581.78,852.),
  (568.7,849.,565.23,860.21,577.51,867.9),
  (583.54,871.43,595.83,876.,601.,877.),
  (590.,878.,592.,889.69,607.,894.31),
  (629.74,901.24,654.,920.,660.,927.))
SEAT=((562.,816.,568.5,821.3,575.,827.95),
  (564.,822.6,561.51,831.26,567.1,838.29),
  (570.95,842.77,576.21,847.89,585.83,852.05),
  (576.3,849.17,575.07,858.75,583.68,865.29),
  (588.39,868.78,596.,872.44,608.32,876.53),
  (600.7,874.81,598.93,881.08,606.16,886.15),
  (626.12,899.39,654.,920.,660.,927.))
EXTENDED=(
 ((575.98,826.82),(584.92,836.01,601.,844.,615.68,846.42),
  (636.,850.4,656.,851.8,673.73,861.5),
  (653.,854.18,629.2,857.18,604.02,848.18),
  (594.,844.01,579.63,832.19,573.84,829.78),(575.98,826.82)),
 ((581.89,850.17),(593.49,854.03,606.4,863.7,622.,864.8),
  (634.,865.22,646.,869.2,654.74,874.2),
  (639.,869.1,617.,870.8,604.,865.),
  (592.,860.92,586.31,854.91,580.85,853.63),(581.89,850.17)),
 ((600.84,875.11),(613.,879.17,628.11,882.26,642.04,890.76),
  (629.,885.94,609.,879.64,600.64,878.76),(600.84,875.11)))
SETTLED=(
 ((575.93,826.43),(584.48,835.22,600.52,843.4,617.06,845.59),
  (635.4,847.87,658.,850.5,674.,860.89),
  (654.,853.,630.,855.86,606.,848.13),
  (592.,843.53,581.52,833.03,573.84,829.31),(575.93,826.43)),
 ((586.07,850.17),(597.87,855.93,607.31,863.34,620.51,864.77),
  (634.81,866.46,646.25,870.07,656.,875.75),
  (642.71,870.49,619.8,870.27,606.,865.33),
  (597.53,862.7,590.83,856.,584.8,853.62),(586.07,850.17)),
 ((608.51,874.7),(621.32,879.39,635.41,885.2,646.85,894.15),
   (634.5,887.58,615.82,879.77,607.62,878.21),(608.51,874.7)))

def _blend(a,b,p):
 return tuple(tuple(x+(y-x)*p for x,y in zip(v,w)) for v,w in zip(a,b))

def _visible(f):
 # The lens has filled the frame at this point. Retire the covered layer
 # under the aperture to remove the last subpixel rasterisation differences.
 return S(f,928.78,926.85)

def _position(f):
 curves=[]
 amounts=[]
 for digit in range(3):
    opening=S(f,707.46+digit*4.1,738.35+digit*5.31)*_visible(f)
    easing=.61*(1.-S(f,758.6+digit*8.36,808.88+digit*6.4))
    section=slice(2*digit,7 if digit==2 else 2*digit+2)
    target=_blend(SEAT[section],REACH[section],easing)
    curves.extend(_blend(REST[section],target,opening))
    amounts.append((opening,easing))
 return curves,amounts

class _Seams:
 """Only substitute the three folds. Pass original highlights and thumb through."""
 def __init__(self,palm,amounts):
    self.palm=palm
    self.amounts=amounts
 def __getattr__(self,n):return getattr(self.palm,n)
 def mark(self,v,ops,*a,**kw):
    d={572.:0,584.:1,608.:2}.get(ops[0][0]) if ops else None
    if d is not None:
        opening,easing=self.amounts[d]
        if opening>0.:
            goal=_blend(SETTLED[d],EXTENDED[d],easing)
            current=tuple(ops)
            if len(current)==len(goal)-1:current+=current[:1]
            if len(current)==len(goal):
                ops=_blend(current,goal,opening)
    return self.palm.mark(v,ops,*a,**kw)

def _glints(self,v,f,curves):
 # A spot of the existing peach nail tint rolls into view when she turns
 # her wrist. Each nail follows the middle of its own fingertip arc.
 p=S(f,775.,824.)*_visible(f)
 if p<=0.:return
 offsets=[]
 for j in (1,3,5):
    def center(arcs,axis):
        d=arcs[j]
        return .125*(arcs[j-1][axis+4]+3.*d[axis]+3.*d[axis+2]+d[axis+4])
    offsets.append([center(curves,i)-center(SEAT,i) for i in range(2)])
 def stroke(d,pts,weight,tint=0xfff7dace):
    offset=offsets[d]
    translated=[tuple(t+offset[i%2] for i,t in enumerate(q)) for q in pts]
    v.path(self.path(translated),tint,0.,weight*p)
 stroke(0,[(568.66,830.49),(571.02,828.71,577.01,832.97,579.54,837.38),
    (581.71,841.13,580.2,841.7,577.25,840.7),
    (573.52,839.41,567.04,832.07,568.66,830.49),()],.74)
 stroke(1,[(581.68,856.17),(583.05,854.34,590.53,859.31,592.27,862.26),
    (593.11,864.03,593.32,865.67,589.69,864.49),
    (586.93,863.51,581.39,857.72,581.68,856.17),()],.65)
 stroke(2,[(604.98,879.26),(606.92,878.43,612.52,880.69,614.2,884.15),
    (613.12,886.91,606.,882.61,604.98,879.26),()],.51)
 stroke(0,[(570.8,835.3),(577.62,841.65,581.59,842.53,579.54,837.38),
    (583.65,842.02,577.76,844.01,570.8,835.3),()],.42,0xff142343)
 stroke(1,[(585.,861.2),(592.55,865.96,593.08,865.55,592.27,862.26),
    (595.68,866.13,591.71,867.53,585.,861.2),()],.27,0xff142343)

def install():
 if getattr(Support,'_noon45_brace',False):return
 previous_edge,previous_ink=Support.edge,Support.ink
 @wraps(previous_edge)
 def contour(self,outer,inner):
    ref=previous_edge(self,outer,inner)
    f=self.q.t*60.
    if not 707.46<f<928.78:return ref
    curves,_=_position(f)
    pts=self.controls([(561.,807.),*curves])
    heel=self.heel[1]
    pts[-1]=(*pts[-1][:2],*xy(heel+inner*21.),*xy(heel))
    return [(*ctrl[2:4],*ctrl[:2],*dest[-2:]) for ctrl,dest in zip(pts[:0:-1],pts[-2::-1])] + ref[7:]
 @wraps(previous_ink)
 def ink(self,v):
    f=self.q.t*60.
    if not 707.46<f<928.78:return previous_ink(self,v)
    curves,amounts=_position(f)
    _glints(self,v,f,curves)
    return previous_ink(_Seams(self,amounts),v)
 Support.edge,Support.ink=contour,ink
 Support._noon45_brace=True
