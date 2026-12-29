"""The kitten first sees the sun over the lower edge of the window.

Append after isle6_scene. Preserve all jaw, lid, head and sunlight timings.
Only move the pupils and the existing glints while the face is rising.
"""
from dataclasses import replace
from functools import wraps
from paper import S
import glee as scene
import isle6_cat as kitten

def target(u):
    return complex(scene.targetX(u),scene.targetY(u))

def install():
    original=kitten.glance
    if getattr(original,'_noon42_meet',False):return

    @wraps(original)
    def glance(plate,u):
        q=original(plate,u)
        if not .123<u<.602:return q
        # The plate is tilted. Bring the line of sight into the eye's own
        # coordinates before mapping it to the shallow vertical iris travel.
        line=(plate.sun(u)-plate.head(u))*scene.turn(-q.roll)
        unit=line/abs(line)
        notice=complex(.87*unit.real,1.125*unit.imag)
        weight=.441*S(u,.123,.176)*(1.-S(u,.402,.537))
        lead=.114*S(u,.123,.221)*(1.-S(u,.404,.602))
        aim=(1.-weight)*target(u+lead)+weight*notice
        return replace(q,target=q.target+(aim-target(u)))

    glance._noon42_meet=True
    kitten.glance=glance
