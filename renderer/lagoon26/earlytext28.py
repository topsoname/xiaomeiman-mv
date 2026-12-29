"""Open a little room for the three brief answers.
Keep the sung accents on the wink, catch and exposure. The first
pair arrive with the exhale; the other two settle ahead of contact."""
from paper import Paper
from dataclasses import dataclass
@dataclass(frozen=True)
class Cue:
 wink:tuple=(.164,.261)
 fade:tuple=(52.111,52.239)
 drop:tuple=(.211,.236,.267,.378)
 keep:tuple=(.146,.31)
def preset(q):
 import viewline
 global cue
 cue=q
 viewline.cue.fade=q.fade
def install():
 if hasattr(Paper,'_earlytext28'):return
 Paper._earlytext28=True
 base=Paper.sing
 def answer(v,key,*args,**kw):
  if len(args)>=8:
   index=args[6],args[7]
   if key=='rub' and index==(5,7) and 51.2<v.t<52.5:kw['lead']=cue.wink
   if key=='collect' and index==(2,6) and 104.8<v.t<106.45:kw['lead']=cue.drop
   if key=='keep' and index==(2,4) and 184.8<v.t<186.2:kw['lead']=cue.keep
  return base(v,key,*args,**kw)
 Paper.sing=answer
 preset(Cue())
