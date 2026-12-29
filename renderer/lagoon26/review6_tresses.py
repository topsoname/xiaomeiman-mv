"""Let the fringe trail through the rim like a sequence of pen strokes.
Use the moving ink of the original drawing, never a second outline.
"""
import dualprint as window
from paper import S,sk,shape
from math import ceil

# First and last frame, taper distance, root and tip widths, then a spine
# in the screen space of the fusion at f11718. Both ends of the top loop
# continue out of the disc. The narrow, free wisp lags the long lock.
strokes=(
 (15.29,17.94,25.,15.,5.,((1398.,469.),(1425.,492.,1435.,503.,1438.,529.),(1442.,555.,1430.,572.,1402.,578.))),
 (16.14,18.93,34.,16.5,7.,((1399.,471.),(1431.,484.,1467.,507.,1457.,552.))),
 (15.27,21.61,54.,29.,7.5,((1384.,439.),(1428.,423.,1460.,409.,1491.,415.),(1532.,418.,1578.,473.,1554.,498.),(1548.,505.,1542.,510.,1537.,512.))),
 (16.07,18.65,19.,5.1,4.5,((1400.,413.),(1413.,411.,1431.,409.,1454.,407.))),
 (16.21,20.18,43.,13.5,11.5,((1364.,351.),(1437.,341.,1503.,384.,1510.,441.),(1518.,472.,1508.,494.,1487.,502.))),
 (16.93,20.31,28.,14.,8.,((1356.,344.),(1402.,321.,1406.,286.,1368.,258.),(1356.,247.,1341.,246.,1310.,245.))),
 (17.2,20.25,23.,8.5,7.,((1303.,246.),(1351.,241.,1407.,254.,1407.,295.),(1408.,310.,1405.,318.,1390.,332.))),
 (19.14,22.28,53.,11.3,9.,((1433.,343.),(1484.,299.,1570.,329.,1565.,380.),(1563.,399.,1557.,405.,1541.,421.))),
)
def ribbon(a,b,d,r0,r1,ops,count):
 # Wind drift of the underlying cel over the short exposure.
 f=count-18.
 shift=-2.94*f+.083*f*f
 measure=sk.PathMeasure(shape(*ops),False)
 total=measure.getLength()
 span=(total+d)*S(count,a,b)
 length=min(span,total-.001)
 if length<=.1:return None
 left=[];right=[]
 k=ceil(.45*length)
 for j in range(k+1):
  s=length*j/k
  at,ds=measure.getPosTan(s)
  x,y=at.x(),at.y()
  x+=shift*(.97+.0007*(x-1462.))
  y-=f*(.32+.0048*(y-413.))
  r=(r0+(r1-r0)*s/total)*S(span-s,0.,d)
  left.append((x-r*ds.y(),y+r*ds.x()))
  if r>.005:right.append((x+r*ds.y(),y-r*ds.x()))
 return shape(*left,*reversed(right),())
def exposed(field,t):
 count=60.*(t-195.)
 join=sk.PathOp.kUnion_PathOp
 minus=sk.PathOp.kDifference_PathOp
 patch=shape((1300.,230.),(1435.,230.),(1435.,303.),(1580.,303.),(1580.,525.),(1470.,525.),(1470.,583.),(1300.,583.),())
 region=sk.Op(patch,window.circle(*window.rim(t,1)),minus)
 field=sk.Op(field,region,minus)
 for line in strokes:
  trace=ribbon(*line,count)
  if trace is not None:field=sk.Op(field,trace,join)
 return field
class Curls:
 # Override just the final clip in dualprint.open_out, keeping the original
 # Paper instance for every operation that draws the two characters.
 def __init__(self,v,t):self.original=v;self.clock=t
 def __getattr__(self,name):return getattr(self.original,name)
 def clipshape(self,field,inv=False):
  self.original.clipshape(exposed(field,self.clock),inv)
def install():
 if getattr(window,'_review6_tresses',False):return
 original=window.open_out
 def release(v,t):
  return original(Curls(v,t) if 195.258<t<195.364 else v,t)
 window.open_out=release
 window._review6_tresses=True
