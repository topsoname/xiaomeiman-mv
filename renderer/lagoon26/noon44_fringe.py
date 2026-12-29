"""Wisteria · forehead in-betweens. Overlay after noon43_sweep only.

Match the two locked painted keys of the blink, in their own camera coordinates.
Do not offset the eye, the jaw, the pin, the outer hair or the actor's head.
"""
from functools import wraps

import skia as sk
import sunblink as sb
import slantstep as ss
from paper import S, mix


# Front edge of the existing hair mass only. The open contour runs from the
# right temple towards the pin. The leading dummy M and trailing Z are dropped
# before splicing so both joins live on the upstream silhouette.
_FRONT = (
    ('M0 0 '
     'Q704.51 370.57 657.16 333.45 '
     'C675.41 372.73 679.36 429.54 652.11 457.3 '
     'C672.59 424.25 655.32 369.4 646.26 362.27 '
     'C650 399 649 433 627 454 '
     'C654 415 645.3 332.7 594.4 285.3 '
     'C621.4 320.4 665.1 400.4 623 448 '
     'C646.5 411.3 633.8 353 596.3 323.1 '
     'C619.4 378 615 386 604 409 C606.6 442.1 605.5 495.8 571.5 509 '
     'C614.26 455.12 569.12 470.54 534.64 393.33 '
     'C541.32 435.97 554.28 464.82 582.35 480.88 '
     'C535.71 465.96 505.77 395.41 496.54 327.96 '
     'C490.97 373.68 498.52 415.89 533.7 452.7 '
     'C486.32 418.09 484.01 361.77 474.15 342.25 Q478.24 292.59 483.43 266.71 '
     'C434.69 342.42 446.12 434.58 483.54 470.65 '
     'C450.29 452.26 438.81 390.23 437.44 362.06 '
     'C423.7 395.89 410.67 452.2 441.2 487.74 '
     'C418.56 477.37 407.16 432.67 408.26 405.49 '
     'Q396.3 451.95 410 517 '
     'Z'),
    ('M0 0 '
     'Q690.31 353.3 666.18 323.25 '
     'C678.5 344.01 707.76 401.4 691 439.92 '
     'C702.74 390.98 655.19 313.82 620.49 288.31 '
     'C635 326 678.8 430.6 640 454 '
     'C662.9 437.6 631.6 361 615.9 331.8 '
     'C603 410 633 445 608 476 '
     'C618 453 584 391 578 377 '
     'C579.1 397.27 583.1 412.53 587.41 424.92 C599.05 458.44 612.93 471.07 577.63 505.6 '
     'C589.75 456.08 549.87 468.85 525.89 383.99 '
     'C530.35 421.94 545.08 469.74 578.89 492.96 '
     'C532.06 474.53 502.91 370.87 506.12 321.18 '
     'C490.66 371 496.75 415.64 529.66 453.01 '
     'C491.58 423.98 479.53 382.79 477.01 341.79 Q477.23 314.66 487.42 274.97 '
     'C406.67 362.23 459.15 449.43 478.31 470.6 '
     'C466.43 464.97 423.74 409.68 444.53 338.39 '
     'C394.33 417.91 428.14 482.42 442.19 487.66 '
     'C416.46 480.3 407.34 419.83 408.8 396.41 '
     'Q394.16 458.98 398 518 '
     'Z'),
)

# The brow and the small upper crease follow the hand-drawn keys. The actuated
# eyelids, lashes, iris and expression stay in the original animation.
_INK = {
    'M590 451': (
        'M562 380 C579 385 590 416 616 405 C639 378 685 373 731 400 C674 384 641 382 616 410 C587 416 571 397 562 380 Z',
        'M566 368 C577 370 601 378 616 380 C650 386 701 387 749 404 C689 394 631 393 616 387 C589 383 573 374 566 368 Z',
    ),
    'M546 318': (
        'M585.74 373.34 C618.88 424.16 630.98 449.12 654.86 453.98 Q623.11 460.65 585.74 373.34 Z',
        'M561.87 396.66 C595.85 427.87 616.26 444.68 644.68 455.98 Q601.15 448.71 561.87 396.66 Z',
    ),
    'M548 316': (
        'M564 365 C596 396 601 455 640 483 C583 482 570 400 564 365 Z',
        'M571 403 C601 454 613 490 637 496 C591 487 572 435 571 403 Z',
    ),
    'M587 376': (
        'M586 325 C583 354 633 424 597 501 C638.1 452.8 604.3 323.6 586 325 Z',
        'M597 341 C622.5 388 630.5 465 593 517 C641.5 470 622 375 597 341 Z',
    ),
    'M661 291': (
        'M662.22 319.21 Q745.85 409.65 726.32 448.68 Q731.51 412.7 662.22 319.21 Z',
        'M684.66 338.75 Q752.34 385.7 734.19 437.63 Q744.88 406.69 684.66 338.75 Z',
    ),
    'M473 253': (
        'M483.43 266.71 C466.8 332.86 466.4 416.63 513.3 449.35 C475.83 408.48 482.87 364.01 479.08 341.07 Q480.1 291.02 483.43 266.71 Z',
        'M488.25 269.56 C473.42 345.52 458.28 407.38 525.64 464.99 C485.27 428.2 489.97 386.6 478.66 340.66 Q484.26 315.2 488.25 269.56 Z',
    ),
    'M511 263': (
        'M480.89 331.97 Q469.38 347.99 475.57 357.07 Q476 340 480.89 331.97 Z',
        'M484.1 296.95 Q469.02 373.02 500.9 429.67 Q474.91 369.32 484.1 296.95 Z',
    ),
    'M401 462': (
        'M397.83 463.11 C427.52 418.02 480.23 389.26 538.64 404.77 C476.44 412.78 454.23 408.94 397.83 463.11 Z',
        'M397.65 465.29 C418.99 436.95 475.3 408.64 515 394.67 C479.93 422.01 437.41 432.09 397.65 465.29 Z',
    ),
    'M627 461': (
        'M629 459 C640 445 655 442 670 442 C655 442 640 445 629 459 Z',
        'M627 448 C644 422 687 423 720 434 C689 428 645 425 627 448 Z',
    ),
}

_LIGHT = {
    'M518 197': (
        'M517.51 195.92 C490.36 250.67 554.67 295.07 573.16 305.19 C539.49 281.26 511.53 225.8 517.51 195.92 Z',
        'M539.89 162.92 C509.42 211.88 555.79 256.42 613.01 278.77 C580.28 265.73 526.75 218.54 539.89 162.92 Z',
    ),
    'M519 292': (
        'M517.21 294.39 C516.02 327.2 527.38 365.13 563.87 395.73 C527.71 356.61 518.25 303.25 517.21 294.39 Z',
        'M540.11 266.28 C529.59 302.31 543.27 341.02 557.87 364.76 C545.65 338.75 538.13 293.23 540.11 266.28 Z',
    ),
    'M403 307': (
        'M450.61 236.62 C416.75 260.35 408.05 284.42 402.86 306.89 C406.46 296.48 426.15 260.32 450.61 236.62 Z',
        'M441.92 224.39 C409.57 269.58 405.04 302.27 402.96 316.01 C407.4 307.8 416.62 270.14 441.92 224.39 Z',
    ),
    'M612 251': (
        'M612.67 251.63 C634.07 263.48 679.89 301.93 686.11 316.83 C684.21 306.29 646.6 259.5 612.67 251.63 Z',
        'M626 273 C646 294 664 319 675 331 C664 319 646 294 626 273 Z',
    ),
    'M547 300': (
        'M589.77 372.02 Q595.61 393.82 607.2 408.9 Q597.72 385.58 589.77 372.02 Z',
        'M584 372 Q589 380 592 388 Q589 380 584 372 Z',
    ),
    'M610 268': (
        'M630 339 Q655 403 638 425 Q655 403 630 339 Z',
        'M631 332 Q649 379 647.6 405 Q654 379 631 332 Z',
    ),
}

# The second tip on the crown catches the light late in the turn. At zero
# width the two sides of the stroke are exact reversals, not a pale ghost.
_FORK = (
    'M516 210 C513 229 521.2 250 531.6 264 C521.2 250 513 229 516 210 Z',
    'M534.02 184.57 C519.08 219.3 555.2 272.73 566.9 279.28 C552.74 265.58 530.43 223.14 534.02 184.57 Z',
)
_NEEDLE = (
    'M626 226 Q678 315 748 370 Q678 315 626 226 Z',
    'M616 284 Q651 339 717 367 Q661 337 616 284 Z',
)


# Continue the gap below the loose top strand. Stay inside the hair ink
# as its upper contour lifts, in the same sky tones as the gap at M517.
_RIM = (
    'M684.5 176.5 Q740 199 767.5 236.5 Q723 202 684.5 176.5 Z',
    'M777 197 Q819 225 839 261 Q810 236 777 197 Z',
)


class _Hair:
    def __init__(self, view, phase):
        self.view = view
        self.phase = phase
        self.key = ''

    def __getattr__(self, attr):
        return getattr(self.view, attr)

    def path(self, p, *args, **kwargs):
        if self.key == 'M130 511' and p.countPoints() == 86:
            commands, points = ss.knots(*_FRONT, self.phase)
            bangs = ss.line(commands, points)
            pts = p.getPoints(86)
            verbs = p.getVerbs(p.countVerbs())
            p = sk.Path.Make(
                pts[:28] + bangs.getPoints(bangs.countPoints())[1:] + pts[63:],
                verbs[:13] + bangs.getVerbs(bangs.countVerbs())[1:-1] + verbs[30:],
                [], p.getFillType())
        return self.view.path(p, *args, **kwargs)


def install():
    if getattr(sb, '_noon44_fringe', False):
        return
    previous = sb.layer

    @wraps(previous)
    def layer(v, u, *args, **kwargs):
        f = v.t * 60.
        if not 11369.5 < f < 11382.5:
            return previous(v, u, *args, **kwargs)

        phase = S(f, 11370.64, 11381.7)
        proxy = _Hair(v, phase)
        draw = previous(proxy, u, *args, **kwargs)
        stroke = ss.layer(v, u)

        def ink(a, b, *rest, **options):
            key = proxy.key = ' '.join(a.split(' ', 2)[:2])
            if key == 'M661 291':
                stroke(*_NEEDLE, f=phase)
            if key in _INK:
                # Pin side leads. Ends across the brow settle last.
                t = S(f, 11369.6, 11382.68) if key in ('M401 462', 'M473 253', 'M511 263') else phase
                return stroke(*_INK[key], *rest, f=t, **options)
            if key == 'M697 176':
                return stroke(*_RIM, mix(0xffffefcc, 0xffd2e5f8, u), f=S(f, 11370.82, 11381.2))
            if key in _LIGHT:
                if key == 'M518 197':
                    stroke(*_FORK, ss.BONE, f=u)
                if key == 'M612 251':
                    t = S(f, 11371., 11380.9)
                elif key == 'M547 300':
                    t = S(f, 11370.64, 11375.28)
                elif key == 'M610 268':
                    t = phase
                else:
                    t = u
                return stroke(*_LIGHT[key], ss.BONE, f=t)
            return draw(a, b, *rest, **options)

        return ink

    sb.layer = layer
    sb._noon44_fringe = True
