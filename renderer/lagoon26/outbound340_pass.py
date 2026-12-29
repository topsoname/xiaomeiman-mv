"""One move past the lantern, through the boat and out to the moon.
Keep the registered water, mast and the existing projected wake in one plane.
"""
from contextlib import ExitStack
from copy import copy
import landfall340_pass as lane
import port217_pass as hinge
import homewater as bay
import shore16_scene as near
import voyage
from paper import S
import inspect
def optics(n,p):
 if n<=hinge.BOARD or n>=lane.END:return original_view(n,p)
 return lane.lane(n,p)
def relocate(n,j):
 k,x,d,a,b=original_rail(n,j)
 if j!=1 or n<9772.:return k,x,d,a,b
 lead,nearblur=58.,6.5
 d+=lead*S(n,9772.,9787.)*(1.-S(n,9798.,9809.))
 b+=nearblur*S(n,9777.,9785.47)*(1.-S(n,9796.,9807.))
 return k,x,d,a,b
def show(v,x,y,r,*args,**kw):
 n=v.t*60.
 if n<=9774.9 or n>=9803.68:return original_moon(v,x,y,r,*args,**kw)
 b=7.56
 # A single rack via the centre plane. Keep both rim and face softly
 # resolved while the deck is still coming out of the fold.
 aperture=7.34+(b-7.34)*S(n,9774.9,9786.1)
 blur=aperture*(1.-S(n,9788.96,9803.68))
 if blur<=.175:return mooncam(v,x,y,r,*args,**kw)
 local=copy(v)
 with ExitStack() as stack:
  def begin(cx,cy,rad,*a,**opts):
   if cx==x and cy==y and rad>=r:
    local.dot=v.dot
    w=1.18*r+5.*blur+8.
    stack.enter_context(v.at())
    v.clip(x-w,y-w,2.*w,2.*w)
    stack.enter_context(bay.focus(v,blur))
   return v.dot(cx,cy,rad,*a,**opts)
  local.dot=begin
  return mooncam(local,x,y,r,*args,**kw)
def install():
 global original_view,original_rail,original_moon,mooncam
 if hinge._view is optics:return
 if not getattr(bay,'_port217',False) or not getattr(bay,'_shore16',False):
  raise RuntimeError('Apply outbound340 after both the pennant and overhead lamps.')
 original_view=hinge._view
 original_rail=near.travel
 original_moon=voyage.moon
 mooncam=inspect.getclosurevars(original_moon).nonlocals['moon']
 hinge._view=optics;near.travel=relocate
 lane.install()
 voyage.moon=show
