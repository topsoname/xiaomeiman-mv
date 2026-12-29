"""#443   Sea light under the tram on print 04.

Append to the existing film, table, sky and dance stacks after their own
photo layers.  The camera stays on the opposite shore.  There is no change
to the travelling tram, its passengers or any other exposure.
"""
from functools import wraps
import sys
import baynegative as bay
from paper import C, D, J, L, U
from nightquay import wall
from relay import pool, tint, wavelet


def _inlet(v):
    # The sun in this square is centred at x=383.  Let reflected light
    # widen towards us, passing through the openings above and below the
    # deck. All colours and wave crests are fixed to the photographic paper.
    wall(v, -6., 342., 726., 728.,
         [0xff629ce9, 0xff4f83e5, 0xff4373d8, 0xff355eb7],
         [0., .21, .52, 1.])
    pool(v, 383., 384., 247., 441., 0xfff9ca86, .334)
    pool(v, 383., 393., 112., 351., 0xfffedf94, .318)
    pool(v, 383., 519., 78., 224., 0xfffeeedb, .213)

    # Soften the lee of the beam and each pile without changing the ink.
    wall(v, -6., 516., 726., 606.,
         [tint(D, .281), tint(D, .104), tint(D, .0)], [.0, .42, 1.])
    for x in (93., 616.):
        pool(v, x, 710., 78., 241., D, .262)

    # A few straight marks at either side lead into the broken light.
    for x, y, w, c, h, a in (
        (6.,397.,43.,C,2.9,.794), (717.,430.,45.,C,2.8,.764),
        (1.,575.,47.,J,3.54,.732), (244.,562.,68.,J,3.48,.74),
        (220.,591.,54.,C,3.89,.843), (18.,622.,59.,J,4.21,.825),
        (537.,639.,49.,L,4.22,.834), (706.,607.,46.,J,4.3,.848),
        (188.,692.,65.,J,4.23,.831), (696.,681.,58.,J,4.34,.799),
        (432.,702.,101.,J,4.67,.797)):
        v.bar(x, y, w, .0, c, h, a)

    gold = 0xffffdd94
    for x, y, w, h, c, a in (
        (348.,465.,46.,4.,C,.861), (411.,472.,37.,4.7,gold,.852),
        (375.,483.,53.,6.,C,.908), (393.,524.,47.,5.1,C,.82),
        (351.,555.,26.,5.6,C,.883), (403.,563.,39.,6.,L,.892),
        (374.,579.,41.,6.8,gold,.875), (339.,592.,28.,5.8,C,.872),
        (418.,606.,56.,7.4,C,.91), (372.,632.,45.,7.54,L,.823),
        (390.,650.,39.,8.7,gold,.878), (302.,673.,59.,8.83,C,.856),
        (360.,556.,21.,4.3,gold,.821), (357.,631.,37.,5.32,gold,.758),
        (369.,680.,38.,6.34,L,.82)):
        wavelet(v, x, y, w, h, c, a)


class _Print:
    def __init__(self, paper):
        self.paper = paper
        self.open_water = False

    def __getattr__(self, key):
        return getattr(self.paper, key)

    def box(self, x, y, w, h, c, *args, **kw):
        v = self.paper
        v.box(x, y, w, h, c, *args, **kw)
        self.open_water = (x, y, w, h, c) == (-7., 342., 744., 399., U)
        if self.open_water:
            # The two headlands and then the bridge are still drawn over it.
            with v.at():
                v.clip(-6., 342., 732., 389.)
                _inlet(v)
        elif (x, w) == (-19., 39.):
            # Reflected panes only.  Both pools sit below the original
            # glass highlights, already clipped by the carriage window.
            if c == U and h == 30. and y in (7., 5., 3., 1.):
                gain = {7.: .49, 5.: .43, 3.: .17, 1.: .053}[y]
                pool(v, .0, y, 35., 29., 0xfffcd490, gain)
            elif c == L and y == -26. and h in (31., 29., 27., 25.):
                gain = {31.: .753, 29.: .593, 27.: .248, 25.: .043}[h]
                pool(v, .0, h-27., 34., 47., C, gain)

    def bar(self, x, y, n, theta, colour, width, *args, **kw):
        # Replace only the former water stripes. The first girder closes
        # this interval before the rail, wheels, headlamps and window trim.
        if self.open_water and theta == .0 and width in (3., 3.9):
            return
        return self.paper.bar(x, y, n, theta, colour, width, *args, **kw)


def install():
    original = bay.tram
    if getattr(original, '_albumeye443', False):
        return

    @wraps(original)
    def printed(v):
        return original(_Print(v))

    printed._albumeye443 = True
    bay.tram = printed
    # All four uses see the same new master, even if a test has already
    # sampled the strip, the night carousel or the dancing girl's cards.
    for module, names in (
        ('prints', 'printglass masterpixels print_tile'),
        ('reelfield30', 'material'),
        ('album', 'negative'),
        ('voyage_photos', 'memory'),
        ('shoreline173_contacts', '_print')):
        target = sys.modules.get(module)
        for name in names.split():
            clear = getattr(getattr(target, name, None), 'cache_clear', None)
            if clear is not None:
                clear()
