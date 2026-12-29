"""Match the move past the lanterns to the near rail crossing the frame.

Append after pier7_scene + pier7_ink. This affects the live foreground
projection only. The paper lamps, sea, boat, stars, moon and type keep the
same clock as before, including their occlusion of the arriving figures.
"""
from copy import copy
from paper import S
import homewater as upper
import soundings as lower
import wharf

# Distances measured in sixtieths of a second. The acceleration starts
# off-screen. Travel has reached cruising speed before the rail arrives.
END=9805.35
BRAKE=7.85
START=9765.95
def distance(n):
    length=END-START-.5*BRAKE
    k=END-n
    if k<=0.:return 0.
    if k>=BRAKE:return (k-.5*BRAKE)/length
    u=k/BRAKE
    return BRAKE*u**3*(1.-.5*u)/length

def coast(n):
    # A fractional frame of approach, released as the white forearm
    # passes the edge. Keep the tilt and the vanishing point unchanged.
    return .96*S(n,9941.26,9950.84)*(1.-S(n,9950.84,9958.22))

def install():
    if getattr(upper,'_shore11',False):return
    if not getattr(upper,'_pier7_move',False):
        raise RuntimeError('Apply pier7_scene before shore11_scene')
    upper._shore11=True
    near=upper.Passage.pair
    sit=wharf.sit
    leave=lower.Channel.pair
    def past(q,v):
        if upper.BEGIN<q.t<upper.ENDMOVE:
            # The remaining distance is only used by the foreground.
            # Moonlight on open water is still in the original plate.
            q=copy(q)
            p=distance(q.t*60.)
            q.bench=1.-.261*p
            q.slide=956.*p
        return near(q,v)
    def settle(v,x,y,h,u,scene='day',horizon=465,focus=2050,plank=(),crossing=False,covered=False):
        if covered and scene=='dusk' and upper.ENDMOVE<=v.t<END/60.:
            # The moon has landed but the near rail travels a few more
            # pixels, following the same curve across the scene boundary.
            p=distance(v.t*60.)
            k=1.-.261*p
            x=960.+(x-960.)*k+956.*p
            y=horizon+(y-horizon)*k
            h*=k
        return sit(v,x,y,h,u,scene,horizon,focus,plank,crossing,covered)
    def along(q,v):
        if 9941.26<q.t*60.<9958.22:
            q=copy(q)
            q.t+=coast(q.t*60.)/60.
        return leave(q,v)
    upper.Passage.pair=past
    wharf.sit=settle
    lower.Channel.pair=along
