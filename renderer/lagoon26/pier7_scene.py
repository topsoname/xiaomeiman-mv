"""A measured move past the lanterns, from the two passengers to the ring.
Append to jetty + floatlight + oa_scene (+ anemone26 on the night plate).
The star, both boats, moon, waves, lettering, camera clock and shutter
continue to belong to the original shot.
"""
from copy import copy
from paper import S, ease
import homewater as entry
import soundings as exitshot
import pier7_frame


def glide(p):
    # Integral of an eased velocity. Establish the tip of the dock
    # before the hairpin enters, then coast and return to zero velocity.
    lead, land = .319, .232
    area = 1.-.5*(lead+land)
    if p < lead:
        u = p/lead
        return 1.-lead*u**3*(1.-.5*u)/area
    if p > 1.-land:
        u = (1.-p)/land
        return land*u**3*(1.-.5*u)/area
    return 1.-(p-.5*lead)/area


def hanging(p):
    # A longer nearly constant vertical speed carries the pendants
    # through the frame without a sudden increase in apparent area.
    t = min(1.,p/.972)
    z = 2.*t-1.
    return .41*t*t*(3.-2.*t)+.59*(.5+z*(5.-z**4)/8.)


def clear(q):
    p = q.step
    travel = glide(p)
    q.bench = 1.-.261*travel
    q.slide = 956.*travel
    q.layer = 1./(1.-.455*S(p,.098,.960))
    q.drop = 826.-817.*hanging(p)
    q.shift = -12.*S(p,.115,.880)


def move(q):
    # Adjust only the distance to the near bench. Pan, focal length and
    # the vanishing point shared with the water stay in the main shot.
    n = q.t*60.
    delay = 2.22*S(n,9951.8,9966.1)-.4*S(n,9941.,9951.)
    u = (q.t-delay/60.-exitshot.BEGIN)/(166.306-exitshot.BEGIN)
    near = copy(q)
    near.push = .3*exitshot.F0*ease(u)
    return near


def install():
    if getattr(entry,'_pier7_move',False):
        return
    pier7_frame.install()
    entry._pier7_move = True
    dolly = entry.Passage.__init__
    light = entry.Passage.blur
    actor = exitshot.Channel.pair
    iris = exitshot.focus

    def enter(q,t):
        dolly(q,t)
        if entry.BEGIN < t < entry.ENDMOVE:
            clear(q)

    def front(q):
        amount = light(q)
        if entry.BEGIN < q.t < entry.ENDMOVE:
            return 1.58*amount+1.21*S(q.step,.216,.466)
        return amount

    def turn(q,v):
        if 9941. < q.t*60. < 9978.:
            q = move(q)
        return actor(q,v)

    def follow(v,amount):
        if 165.773 < v.t < 166.30:
            amount *= 1.+.442*S(v.t,165.773,165.871)
        return iris(v,amount)

    entry.Passage.__init__ = enter
    entry.Passage.blur = front
    exitshot.Channel.pair = turn
    exitshot.focus = follow
