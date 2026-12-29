"""Tress01. A single strand map through the blink and head turn.

Place after noon23_temples. Derive every pose from the original phase of
the head or its slower hair. Keep the original moving matte, paintings,
camera, eye and mouth poses. Only exposures 11370..11383 can change.
"""
from functools import wraps

import skia as sk

import carmine26 as light
import slantstep as ss
import sunblink as s
from paper import S, lerp, mix


# Tip lengths and angles in the enamel pin's local plane. Each row runs
# from the outgoing three-quarter view to the incoming frontal view.
RAYS = (
    (68.34, -81.12, 70.90, -76.01),
    (67.33, -21.38, 68.66, -14.69),
    (62.97, 62.09, 69.81, 65.02),
    (70.03, 128.43, 75.94, 126.68),
    (61.03, -162.86, 61.39, -161.08),
)

# Two Bezier spans per petal, relative to the pearl at either end.
BUD = (
    (-15.95, -27.28, -15.29, -28.80),
    (-22.69, -44.28, -19.61, -47.47),
    (-14.27, -68.35,  -9.69, -70.71),
    (  7.91, -67.81,  13.01, -69.50),
    ( 30.09, -67.28,  35.70, -68.29),
    ( 32.38, -44.88,  37.56, -44.56),
    ( 22.21, -26.95,  26.21, -26.80),
    ( 36.12, -40.12,  42.20, -38.65),
    ( 59.39, -42.62,  64.88, -35.92),
    ( 63.73, -21.62,  66.96, -14.58),
    ( 68.06,  -0.63,  69.04,   6.77),
    ( 47.26,  12.19,  49.52,  18.15),
    ( 29.21,   9.88,  31.37,  15.03),
    ( 44.96,  20.25,  46.27,  27.01),
    ( 48.77,  41.99,  49.32,  49.36),
    ( 32.27,  53.99,  32.85,  61.39),
    ( 15.77,  65.99,  16.38,  73.43),
    ( -1.16,  54.11,  -1.71,  59.83),
    ( -3.62,  33.72,  -4.79,  40.37),
    ( -9.56,  49.31, -11.91,  57.13),
    (-26.20,  67.81, -31.39,  73.78),
    (-43.21,  54.98, -46.69,  59.80),
    (-60.22,  42.14, -61.99,  45.82),
    (-46.64,  18.86, -47.92,  21.31),
    (-31.45,  10.88, -33.29,  13.37),
    (-51.58,  11.93, -54.24,  14.45),
    (-65.36,  -1.47, -64.92,  -3.15),
    (-57.67, -20.18, -57.47, -21.62),
    (-49.99, -38.88, -50.02, -40.09),
    (-29.58, -39.14, -29.88, -43.27),
)


class Hair:
    """Keep the animated crown without the generic pin underneath."""

    def __init__(self, v):
        self.v = v

    def __getattr__(self, name):
        return getattr(self.v, name)

    def oval(self, x, y, w, h, *args):
        if (x, y, w, h) != (0., -38.5, 46.7, 55.6):
            return self.v.oval(x, y, w, h, *args)

    def dot(self, x, y, r, *args):
        if (x, y, r) != (0., 0., 14.98):
            return self.v.dot(x, y, r, *args)


def pin(v, x):
    light.crown(Hair(v), x)
    red = mix(0xfffc583c, 0xfffc6240, x)
    diam = (lerp(28.31, 31.71, x), lerp(30.40, 32.81, x))
    tips = []
    for r, a, rr, aa in RAYS:
        tips.extend((lerp(r, rr, x), lerp(a, aa, x)))
    with v.at(365.37-3.66*x, 346.20+4.85*x):
        path = sk.Path()
        pts = [(lerp(a, c, x), lerp(b, d, x)) for a, b, c, d in BUD]
        path.moveTo(*pts[0])
        pts.append(pts[0])
        for j in range(1, 31, 3):
            path.cubicTo(*pts[j], *pts[j+1], *pts[j+2])
        path.close()
        v.path(path, red)
        v.oval(0., 0., *diam, ss.BONE)
        light.facet(v, v.t, light.data(v.t), tips, diam, 1.)


# Keys are the first coordinates of the original cel paths. Each pair
# shares a topology, evaluated in the original moving coordinate system.
PATHS = {
    # Fringe glints, then brow and edge accents.
    'M236 414': (
        'M208 487 Q222 433 300 364 Q264 421 208 487 Z',
        'M279 416 Q293 373 334 292 Q294 372 279 416 Z'),
    'M265 448': (
        'M252 482 C238 456 248 408 283 383 C258 422 249 453 252 482 Z',
        'M298 405 C307 369 349 289 359 280 C349 289 307 369 298 405 Z'),
    'M202 505': (
        'M243 516 C257 499 289 488 321 447 Q298 477 266 480 Q295 457 326 412 '
        'Q309 440 304 452 Q327 436 355 399 Q303 496 243 516 Z',
        'M258 574 C266 536 292 474 323 425 Q306 463 297 487 Q330 449 346 418 '
        'Q318 482 316 598 Q303 544 310 494 Q275 538 258 574 Z'),
    'M303 531': (
        'M338 496 Q354 475 353 474 Q350 490 338 496 Z',
        'M359 552 Q353 491 359 470 Q346 496 359 552 Z'),
    'M316 517': (
        'M314 479 Q320 462 327 442 Q322 469 314 479 Z',
        'M333 597 Q321 554 359 472 Q329 570 333 597 Z'),
    'M354 444': (
        'M357 525 Q323 556 312 601 Q321 546 357 525 Z',
        'M357 466 Q333 519 338 574 Q333 519 357 466 Z'),
    'M399 316': (
        'M395 344 Q339 420 321 445 Q340 422 395 344 Z',
        'M396 323 Q328 405 305 449 Q323 400 396 323 Z'),
    'M311 410': (
        'M304 397 Q277 432 272 482 Q267 441 304 397 Z',
        'M342 410 Q315 436 295 463 Q315 436 342 410 Z'),
    'M403 307': (
        'M403 307 Q425 251 454 227 Q413 251 403 307 Z',
        'M402 319 Q420 264 438 229 Q409 276 402 319 Z'),
    'M401 462': (
        'M401 462 Q464 376 541 400 Q474 395 401 462 Z',
        'M396 465 Q457 415 516 393 Q449 431 396 465 Z'),
    'M473 253': (
        'M482 335 C467 396 491 433 513 450 Q476 407 482 335 Z',
        'M493 301 C473 345 486 440 519 472 Q475 422 493 301 Z'),
    'M439 486': (
        'M459 478 Q480 457 511 464 Q487 465 459 478 Z',
        'M460 475 Q484 458 528 468 Q487 462 460 475 Z'),
    'M436 470': (
        'M438 481 Q489 429 539 463 Q492 437 438 481 Z',
        'M441 477 Q500 447 535 470 Q496 455 441 477 Z'),
    'M511 263': (
        'M489 278 Q453 391 513 450 Q464 395 489 278 Z',
        'M503 257 Q469 393 521 455 Q446 394 503 257 Z'),
    # The visible ear and the two locks crossing it.
    'M426 590': (
        'M433 589 C402 548 367 511 355 539 C351 548 358 572 356 588 '
        'C353 602 375 617 390 625 C414 643 434 658 445 640 L455 649 L466 603 Z',
        'M437 596 C399 555 380 532 372 556 C366 574 369 599 371 608 '
        'C374 636 394 645 406 651 C437 670 453 679 464 655 L475 664 L471 615 Z'),
    'M359 578': (
        'M360 579 C356 535 371 538 404 574 Q369 535 360 579 Z',
        'M377 596 C374 541 395 568 418 594 Q381 552 377 596 Z'),
    'M373 600': (
        'M372 598 C369 583 382 567 398 566 C409 564 408 579 406 585 '
        'C403 599 421 606 429 619 C430 622 430 622 426 621 C412 612 399 617 385 606 '
        'C391 609 410 614 415 610 Q411 603 406 594 Q398 599 400 608 '
        'C391 603 399 586 403 579 C407 568 374 577 372 598 Z',
        'M387 619 C386 601 400 587 406 582 C420 582 423 597 421 604 '
        'C419 619 441 625 444 638 C446 641 444 642 440 641 C429 638 416 644 397 622 '
        'C404 631 422 640 430 634 Q426 626 421 620 Q413 626 416 632 '
        'C408 625 414 608 417 601 C417 580 392 602 387 619 Z'),
    'M381 484': (
        'M395 511 C398 580 420 631 494 660 C422 622 412 580 395 511 Z',
        'M393 516 C405 575 433 640 506 634 C435 631 416 578 393 516 Z'),
    'M381 467': (
        'M397 514 C414 569 446 602 457 647 C456 604 430 553 397 514 Z',
        'M397 521 C432 585 450 610 471 663 C458 599 443 570 397 521 Z'),
    # Opposite ear and curls in front of the distant shoulder.
    'M716 650': (
        'M754 624 C763 668 734 718 710 733 C727 729 751 708 757 699 Q743 716 727 728 '
        'C772 709 787 673 754 624 Z',
        'M777 658 C761 702 725 747 709 752 C730 753 747 737 756 714 Q764 749 736 760 '
        'C782 760 782 692 777 658 Z'),
    'M707 731': (
        'M708 724 Q719 718 723 699 Q732 715 708 724 Z',
        'M715 733 Q729 718 739 711 Q729 718 715 733 Z'),
    'M776 612': (
        'M772 669 Q770 681 758 696 Q769 680 772 669 Z',
        'M808 621 Q786 677 769 691 Q786 677 808 621 Z'),
    'M811 590': (
        'M789 597 C810 642 795 686 785 692 C824 677 808 613 789 597 Z',
        'M829 628 C825 692 813 726 798 737 C844 727 855 677 829 628 Z'),
}


# Deltas to the live Bezier controls, relative to the Tress01 overlays.
# Preserve the deformation of the unmodified ends of each wind stroke.
REAR_OUT = (52, (
    (-12, -16), (35, 7), (2, 58), (21, 24), (15, 23), (-5, 20),
    (13, 3), (33, -74), (-54, -122), (20, -54), (10, 1), (10, 5),
    (-92, -8), (-74, 19), (-46, 13), (1, 40), (7, -14), (15, -4),
    (12, 8), (5, 12), (-7, -9), (10, -3), (0, 0),))
SCALP_OUT = (75, (
    (1, -2), (-4, 2), (1, 4), (-9, 4), (53, -4),))
NECK_IN = (33, (
    (-4, 3), (7, 18), (20, 41), (30, 56), (8, 52), (19, -2),
    (3, 1), (0, 0),))
NAPE_OUT = (38, (
    (0, 0), (1, -1), (1, 0), (1, 1), (3, -3), (9, -6),
    (-6, -3), (-1, -3), (0, -3), (-21, 2), (-26, -14), (-22, 8),
    (-10, 6), (-24, 9), (-10, -5),))
NAPE_IN = (53, (
    (46, -11), (18, 56), (48, 51), (34, 15), (-19, 46), (15, 4),
    (-3, 4), (-7, 1), (-2, 3), (-1, 0),))
FAR_IN = (18, (
    (-6, -35), (32, -36), (19, -8), (22, -30), (-32, -56), (22, -29),
    (7, -3), (-8, -12), (-13, 9), (-17, 1), (-22, -33), (-29, 12),
    (-6, 18), (14, 30), (101, -23),))
FAR_OUT = (18, (
    (-24, -23), (6, -46), (-2, -19), (-4, -18), (-15, -43), (20, -33),
    (1, -15), (-7, -23), (-15, -7), (-11, -41), (-74, -17), (-102, 26),
    (-77, -20), (18, -46), (98, -83),))
FORE_OUT = (65, (
    (2, 6), (1, -15), (5, -9), (14, -4), (15, 35), (35, -27),
    (-31, 5), (1, 0), (25, 10), (-17, 14), (51, -4), (16, 2),
    (17, 5), (4, 3), (-3, 2), (9, 4), (0, 0),))
FRINGE_IN = (48, (
    (3, 1), (-1, -8), (-6, -7), (-14, -2), (-3, 0), (-8, -6),
    (-1, -2), (5, 7), (0, 3), (14, 9), (23, 20), (14, 9),
    (11, -9), (15, 4), (21, 4),))
FRINGE_OUT = (48, (
    (0, 0), (0, 0), (0, 0), (-6, 0), (-1, 0), (-8, 0),
    (12, -3), (-2, 0), (1, -1), (15, 15), (27, 1), (19, 11),
    (7, 2), (6, 0), (4, 4),))
CROWN_OUT = (0, (
    (0, 0), (46, -35), (-38, -22), (-11, -1),))
TIP_OUT = (81, (
    (0, 0), (-2, -3), (6, 5), (-7, 68), (0, 0),))
TEMPLE_IN = (58, (
    (2, -24), (4, -15), (1, 6), (0, -13), (-16, -10), (0, -12),))
TEMPLE_OUT = (58, (
    (6, -1), (-3, -10), (1, 2), (-11, -14), (-9, -2), (0, -8),))
BROW_IN = (40, (
    (-19, 63), (1, 0), (-3, 3), (0, -4), (-36, -17), (-9, -3),
    (11, 0), (1, 6),))
BROW_OUT = (40, ((103, 56), (0, 13), (17, -20)))
EDGE_IN = (49, ((0, -4), (-2, 6), (25, 2), (-3, 0)))
NECK_OUT = (33, ((0, -11), (2, -5)))
CURL = (38, ((-5, -1), (4, -2), (17, 0), (6, -1)))
COVER = (36, ((0, 7), (0, 3)))


class Tie:
    """Register the two moving silhouettes at the neighbouring keys."""

    def __init__(self, v, u):
        self.v, self.u = v, u
        self.key = ''

    def __getattr__(self, name):
        return getattr(self.v, name)

    def path(self, path, *args, **kw):
        u = self.u
        if self.key == 'M386 302' and path.countPoints() == 81:
            # Roll the near tips away from the sleeve before the far
            # curls follow. Keep the little point under the jaw covered.
            contact = 1.-S(self.v.t*60., 11368.73, 11376.8)
            lift = S(u, .14, .50)*(1.-S(u, .68, .98))
            tuck = S(u, .20, .43)*(1.-S(u, .66, .91))
            offsets = (
                (u, REAR_OUT), (u, SCALP_OUT), (u, NECK_OUT),
                (contact, NECK_IN), (u, NAPE_OUT), (1.-S(u, 0., .64), NAPE_IN),
                (lift, CURL), (tuck, COVER), (1.-u, FAR_IN), (u, FAR_OUT),
            )
        elif self.key == 'M130 511' and path.countPoints() == 86:
            offsets = (
                (u, FORE_OUT), (1.-u, FRINGE_IN), (u, FRINGE_OUT),
                (u, CROWN_OUT), (u, TIP_OUT), (1.-u, TEMPLE_IN),
                (u, TEMPLE_OUT), (1.-u, BROW_IN), (1.-u, EDGE_IN),
                (u, BROW_OUT),
            )
        else:
            return self.v.path(path, *args, **kw)

        pts = path.getPoints(path.countPoints())
        for f, (start, changes) in offsets:
            for j, (dx, dy) in enumerate(changes, start):
                x, y = pts[j]
                pts[j] = sk.Point(x+f*dx, y+f*dy)
        adjusted = sk.Path.Make(pts, path.getVerbs(path.countVerbs()), [], path.getFillType())
        return self.v.path(adjusted, *args, **kw)


def brush(old, v, u, *args, **kw):
    proxy = Tie(v, u)
    draw = old(proxy, u, *args, **kw)
    layer = ss.layer(v, u)

    def ink(a, b, *args, **kw):
        key = proxy.key = ' '.join(a.split(' ', 2)[:2])
        if key == 'M811 590':
            # The fine reverse curl seen through the far tips.
            layer('M809 599 C817 667 834 694 867 663 C846 691 806 656 809 599 Z',
                  'M765 650 C786 730 840 719 851 695 C835 718 781 716 765 650 Z')
        elif key == 'M364 412':
            # Close the temple edge inside the side lock, retaining
            # the original chin, eye animation, and pose of the face.
            a = a.replace('C554 731 486 695 452 651 Q409 531 364 412',
                          'C554 731 486 695 459 650 C433 574 394 492 364 412')
            b = b.replace('C540 726 493 700 460 652 Q401 541 366 407',
                          'C540 726 493 700 472 661 C437 585 389 496 366 407')
        elif key == 'M338 613':
            layer('M322 607 Q302 665 373 691 Q311 665 322 607 Z',
                  'M343 669 Q342 683 369 717 Q348 695 343 669 Z', ss.BONE)
        elif key == 'M354 444':
            layer('M258 618 Q279 541 334 504 Q284 553 258 618 Z',
                  'M296 570 Q300 535 337 507 Q300 535 296 570 Z',
                  ss.BONE, f=S(u, 0., .48))
        elif key == 'M271 414':
            b = 'M349 498 Q295 611 334 657 Q291 611 349 498 Z'
        elif key == 'M179 494':
            b = 'M226 606 C220 562 260 498 274 469 C260 498 220 562 226 606 Z'
            return layer(a, b, *args, **kw)
        if key in PATHS:
            return layer(*PATHS[key], *args, **kw)
        return draw(a, b, *args, **kw)
    return ink


def install():
    if getattr(s, '_noon36_turn', False):
        return
    prev, old, silk = s.crown, s.layer, s.silk

    @wraps(prev)
    def crown(v, x):
        # The original pin is already fully on screen at frame 11383.
        if not 11369.5 < 60.*v.t < 11382.5:
            return prev(v, x)
        return pin(v, x)

    @wraps(old)
    def layer(v, u, *args, **kw):
        if not 11369.5 < 60.*v.t < 11383.5:
            return old(v, u, *args, **kw)
        return brush(old, v, u, *args, **kw)

    @wraps(silk)
    def small(v, x, a, b, *args, **kw):
        if 11369.5 < 60.*v.t < 11383.5 and a.startswith('M198 511'):
            import trails29
            return trails29.tail(
                v, x,
                'M198 511 C162.5 525 145.25 550.5 145.25 566.625 '
                'C145.25 582.75 162.5 589.5 196 566',
                'M274 469 C260 498 220 562 226 606 C233 657 279 703 319 649',
                [(0., 0.), (.23, 3.4), (.7, 2.), (1., 0.)],
                [(0., 0.), (.36, 1.77), (.57, 2.3), (.81, 2.3), (1., 0.)],
                .048, .85, 1.3)
        return silk(v, x, a, b, *args, **kw)

    s.silk, s.layer, s.crown = small, layer, crown
    s._noon36_turn = True
