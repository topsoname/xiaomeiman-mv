"""A glance along the sill, between the original blink and the clock.

The initial side view has a tall oblique iris. Translate and turn it
under the lid as the kitten approaches, then let the lid follow. The
blinks, highlights, skin contact, head pose and camera stay on their
existing tracks. Installed after roselight26 in the window scene.
"""
from dataclasses import replace
from functools import wraps
from cmath import rect
from math import radians

def install():
 import baylight as b
 if getattr(b,'_noon16_look',False):return
 original=b.eye
 def cue(t):
  return b.S(t,21.103,21.244)*(1.-b.S(t,22.817,22.942))

 @wraps(original)
 def look(v,t):
  if not 21.103<t<22.963:return original(v,t)
  # While the kitten walks left at even speed the angle of the
  # sightline changes more quickly as it comes nearer.
  z=max(0.,min(1.,(t-21.28)/1.55))
  near=z*(.612+.388*z)
  glance=cue(t)
  angle=(-43.-15.*near)*glance
  move=complex(4.4,5.6)*glance*(1.+.32*near)
  eyes,models=b.EYES,b.MODELS
  eye=eyes['lean'][0]
  art=models['lean',0]
  x,y,rx,ry,tilt=art.pupil
  # Reflections travel less than the ink. Retain the existing glint
  # animator and its same partial offsets relative to the pupil.
  close=b.at_window(t)
  dx=b.GAZE[0](t)+close*.38
  dy=b.GAZE[1](t)-close*3.4
  rim=complex(x+.19*dx,y+.14*dy)
  rotation=rect(1.,radians(.45*angle))
  spots=[]
  for u,w,a,h,r in art.spots:
   p=rim+move+(complex(u,w)-rim)*rotation
   spots.append((p.real,p.imag,a,h,r+.45*angle))
  pupil=(x+move.real,y+move.imag,rx,ry,tilt+angle)
  # Transfer the change into the open controls only, so the closed
  # shape and eyelash fan always remain the originals.
  k=b.LIFT(t)
  drop=cue(t-.021)*(12.+4.*near)
  opened=tuple(a+d*drop/(1.-.56*k) for a,d in zip(eye.opened,(0.,.058,.03,.127,.24,.92,.109,1.18)))
  bottom=drop*(1.-close)/max(.000001,(1.-k)*(1.-close**1.24))
  # Let the fine lower line reach past the outer iris as it turns.
  lower=tuple(a+d*bottom for a,d in zip(art.lower,(1.25,.175,.67,.165,.16,.13,0.,.045)))
  # Scope the temporary model tables to this single cel. Do not mutate
  # either character library or bypass the existing reflection pass.
  try:
   b.EYES=dict(eyes,lean=(replace(eye,opened=opened),))
   b.MODELS={**models,('lean',0):replace(art,pupil=pupil,spots=tuple(spots),lower=lower)}
   return original(v,t)
  finally:
   b.EYES,b.MODELS=eyes,models

 b.eye=look
 b._noon16_look=True
