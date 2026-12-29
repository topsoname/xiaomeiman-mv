"""Begin the exposure as soon as the leaf shutter cracks open.
Carry the same water through the transition boundary at 3.928 s.
The port and the opening piece share one optical body throughout."""
import cut,firstroll,pearlblue30
def install():
 prior=cut.drawshot
 if getattr(prior,'_seahead',False):return
 host=cut.shots[1];guest=cut.shots[2]
 assert guest.join=='daylens' and host.name=='device'
 outer=guest.start-guest.span*guest.lead
 def scroll(v,s):
  if s is not host or not pearlblue30.light.first<v.t<outer:return prior(v,s)
  return firstroll.open_sea(v,lambda layer:prior(layer,guest))
 scroll._seahead=True
 cut.drawshot=scroll
