"""Three photographs. Re-expose the same miniature, warm glass, calf
and launch on a 720-unit square. No player time in the emulsion."""
from paper import *
import prints,album,baynegative as negative,brassline26 as car
import bluecalf26 as calf,kitecalf,lightskipper as ferry
from relay import pool,ray,tint
from softstop26 import e

class Milk(kitecalf.Calf):
 tail=calf.fluke
 eye=calf.eye
 abdomen=calf.pearl

def swimmer(v):
 # A slightly higher view from the left. The upper plane catches the
 # striped dawn. Freeze the sweep of the fluke with the inked rim.
 mt=41.97
 v=Paper(v.c,mt,v.k)
 v.all(U)
 v.dot(363.,375.,277.,J)
 with v.at():
  v.disc(363.,375.,277.)
  pool(v,179.,151.,434.,573.,L,.763)
  pool(v,554.,523.,449.,261.,0xff4771d2,.761)
  v.arc(363.,375.,265.,173.,85.,L,1.92,.69)
  v.arc(363.,375.,265.,262.,9.6,L,1.92,.63)
 negative.cloud(v,5.,175.,333.,C)
 negative.cloud(v,729.,663.,348.,L)
 wh=Milk(v,353.,378.,.514,1.393,-13.,3.,-14.,1868.,strength=.771)
 wh.stroke=2.99
 calf.drawcalf(v,mt,wh)
 for i,(x,y,r) in enumerate(((597.,367.,14.),(691.,285.,9.),(658.,168.,18.),(189.,241.,16.),(234.,191.,8.))):
  v.dot(x,y,r,C,.91,3.3)
  v.arc(x,y,.788*r,188.,81.,C,r*.169,.873)
  v.dot(x-.53*r,y-.71*r,2.73,WH,.91)
 for x,y,r in ((348.,176.,17.),(549.,476.,12.),(231.,554.,9.)):ray(v,x,y,r,.837,8.)
 v.curve([(-12.,656.),(208.,562.,371.,782.,741.,601.),(735.,758.),(-14.,757.),()],C)
def harbour(v,x,y,z,*args,**kwargs):
 from seawalk26 import cabin
 with v.at(x,y,z):
  cabin(Paper(v.c,5.912,v.k),1.293,True)
def install():
 if getattr(negative,'_flood26',False):return
 negative._flood26=True
 import ventral26
 ventral26.install()
 car.install()
 negative.swimmer=swimmer
 negative.boat=harbour
 for x in (album.negative,prints.printglass,prints.masterpixels,prints.print_tile):x.cache_clear()
