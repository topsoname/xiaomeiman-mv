"""Let the stick of spun sugar slide past the relaxed tip of her index.
The palm and tip share one shadow on the way out. Only the stem can
come between them while the forefinger covers it."""
import sugarloft as loft, cottoncloud as cotton
from paper import *
from dataclasses import dataclass
from indicate import turn,xy
from spunsugar import wash,FLOWER
before=loft.coat
@dataclass(frozen=True)
class Grip:
 gather:float=2345.6
 veil:float=2344.9
 done:float=2354.3
 edge:float=618.
 ease:float=201.
 lift:float=0.
 bend:float=0.
 lag:float=0.
 low:float=0.
 drop:float=0.
 slant:float=0.
 roll:float=298.
soft=Grip(2345.6,2346.54,2354.16,726.,315.,-10.9,-8.27,1.86,.93,5.6,.20,320.)
def hold(v):
 f=v.t*60.
 k=soft
 if f<=2341.13:return cotton.holds(v)
 def movement(g):
  return S(f,2341.13+g,2346.68+g)-.56*S(f,2346.68+g,2353.26+g)
 r=turn(k.lift*movement(.0))
 u=turn(k.bend*movement(k.lag))
 A=956.+680.j;B=1011.+656.j
 def finger(x,y):
  p=complex(x,y)
  side=S(x,998.,1025.)
  z=A+r*(p-A+side*(u-1.)*(p-B))
  t=S(733.-y,.0,56.)
  return xy(p+t*(z-p))
 def arc(*c):
  return tuple(j for x,y in zip(c[::2],c[1::2]) for j in finger(x,y))
 lead=[(915.8,737.),arc(923.,724.,930.,709.,939.,693.),
       arc(948.,677.,949.,667.,961.,661.),arc(985.,650.,1007.,639.,1019.,642.),
       arc(1036.,646.,1040.,647.,1057.,652.),arc(1066.,654.,1057.,675.,1019.,668.6),
       arc(1010.,674.,999.,680.,988.,684.),arc(986.,690.,981.2,700.,975.8,710.8)]
 # Let the folded middle finger settle later. Keep its base behind the
 # index, and leave the lower join in the source drawing undisturbed.
 w=k.low*movement(2.65)
 cover=[(944.,728.),(956.,722.,966.,716.,*lead[-1][-2:]),
        (988.+w*2.,703.-w*1.3,1005.+w*3.,693.-w*1.8,1013.+w*3.7,695.-w*2.9),
        (1024.+w*2.5,695.-w*2.1,1042.+w,714.,1050.,730.)]
 ink=0xfffdf3e2
 v.curve(lead+[(960.,724.),(944.,727.),(933.,734.),(917.,748.),()],ink)
 v.curve(cover+[(1052.,739.),(1013.,721.),(965.,741.),(939.,736.),()],ink)
 v.curve(lead,N,4.55)
 v.curve([(917.,749.),(932.,728.),(954.,722.),(962.,732.),(930.,753.)],ink)
 v.curve([(920.,745.),(932.,734.,939.,728.,948.,723.),
          (949.,728.),(937.,735.,926.,744.,920.,745.)],N)
 v.curve(cover+[(1053.,736.,1054.,740.,1054.,747.)],N,4.33)
def coat(v,t,fn):
 n=t*60.
 if not 2339.04<n<2358.52:return before(v,t,fn)
 k=soft
 if n>=k.done:return
 top=fn==cotton.holds;combined=n>=k.gather
 # Both fingers pin the stick from the front until it clears the tip.
 # Once invisible as individual cels, keep them in one wash.
 if combined and not top:return
 u=S(n,2340.,2344.22)
 p=(t-FLOWER)/1.417
 d=S(t,38.896,39.169)
 wash(v,d,mix(U,L,.37+.4*S(t,39.041,39.241)))
 drop=S(n,2345.9,2354.65)*k.drop
 with v.at(drop*-.22,drop):
  if combined or not top:cotton.position(v,p,cotton.coat)
  if top:cotton.position(v,p,hold)
 x=2459.*S(t,38.957-.46/60.,39.318+.89/60.)-462.
 # Soften the edge before it reaches the hand. Continue the sweep over
 # the shoulder as the connected silhouette lets the blue sink into paper.
 width=lerp(58. if top else 224.,k.ease,u)
 delta=x
 if x>k.edge-k.roll:
  h=(x-(k.edge-k.roll))/k.roll
  delta=k.edge-k.roll*exp(-h)
 alpha=1.-S(n,k.veil,k.done)
 paint=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 d=k.slant*S(n,2344.56,2348.44)
 w0=width/(1.+d*d)
 axis=[(delta-w0,611.-w0*d),(delta+w0,614.+w0*d)]
 paint.setShader(sk.GradientShader.MakeLinear(axis,
                                               [0xffffff,0xffffffff]))
 paint.setAlphaf(alpha)
 v.c.drawPaint(paint)
 v.end()
def install():loft.coat=coat
