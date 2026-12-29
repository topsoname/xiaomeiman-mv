"""Tie-down for the ear and nape on the turn in LongLock01, after breeze29.

All coordinates are in the local cel before the original camera and shutter.
Keep the endpoint paintings, registered travelling matte, body, hand, expression
and original eye times. Only frames 11367 through 11383 can differ.
"""
from functools import wraps
from math import sin, pi

import crossover
import sunblink
from paper import S
from slantstep import PEN

# Start and end contours for the existing cast of inbetweens. The first
# three light edges travel inside the dark silhouette of the short hair.
ENDS = {
    'M383 649': (
        'M383 649 Q391 672 428 691 Q381 693 383 649 Z',
        'M369 659 Q380 703 409 720 Q376 714 369 659 Z'),
    'M338 613': (
        'M360 610 Q342 671 385 697 Q355 662 360 610 Z',
        'M339 638 Q331 699 375 724 Q347 702 339 638 Z'),
    'M469 687': (
        'M499 695 Q494 707 473 713 Q495 711 499 695 Z',
        'M457 732 Q422 722 401 697 Q426 732 457 732 Z'),
    # The near ear moves with the cheek, and the inside turn stays in one line.
    'M426 590': (
        'M427 588 C394 539 366 514 358 539 C356 546 360 570 360 585 C354 602 379 616 391 624 C424 648 436 661 454 637 L460 603 Z',
        'M419 593 C397 565 379 540 372 559 C365 578 371 599 372 608 C376 631 392 641 402 646 C434 664 450 680 465 657 L466 621 Z'),
    'M359 578': (
        'M360 576 C359 516 395 557 402 572 Q369 535 360 576 Z',
        'M378 598 C373 535 405 580 417 586 Q394 559 378 598 Z'),
    'M373 600': (
        'M372 599 C369 578 385 567 396 567 C407 566 408 580 404 589 C398 601 406 603 420 614 Q402 614 387 606 Q392 609 404 609 C389 600 402 586 400 578 C399 572 374 578 372 599 Z',
        'M387 618 C387 602 401 583 412 581 C423 580 422 592 418 604 C414 620 434 630 441 640 Q414 642 399 622 Q411 634 426 635 C405 619 412 610 415 593 C418 581 395 598 387 618 Z'),
    # Keep the existing eye arc. Only the last two eyelashes clear the hair.
    'M415 521': (
        'M411 519 Q423 526 433 521 L428 509 L437 517 Q451 514 448 490 L456 506 C475 487 532 482 541 523 Q483 490 429 533 Q420 531 411 519 Z',
        'M416 524 Q422 527 432 522 L428 505 L437 516 Q451 516 448 490 L457 506 C474 493 527 481 541 523 Q480 490 429 533 Q419 529 416 524 Z'),
    # Two locks crossing the cheek, plus the shorter threads by her ear.
    'M377 388': (
        'M377 388 C373 445 386 528 422 564 C447 588 468 601 484 621 C500 639 507 676 498 700 C514 677 502 638 490 618 C467 594 450 584 431 559 C403 533 389 451 377 388 Z',
        'M385 364 C368 455 394 534 429 572 C450 594 474 597 502 620 C529 643 548 678 530 699 C551 681 539 643 509 618 C470 593 456 589 439 568 C405 531 382 468 385 364 Z'),
    'M381 467': (
        'M381 467 C416 575 438 602 460 644 C451 586 422 552 381 467 Z',
        'M395 467 C420 562 447 610 468 656 C456 601 426 550 395 467 Z'),
    'M381 484': (
        'M392 516 C410 562 402 625 492 659 C402 605 426 580 392 516 Z',
        'M398 500 C416 570 402 640 509 634 C418 626 425 594 398 500 Z'),
    'M417 529': (
        'M448 583 C470 610 506 610 524 657 C511 611 477 605 448 583 Z',
        'M452 587 C482 609 543 623 556 663 C546 621 484 601 452 587 Z'),
    # A light taper in the fringe ends before the outer corner of the eye.
    'M404 423': (
        'M379 450 Q389 517 417 548 Q382 511 379 450 Z',
        'M377 471 Q389 524 435 565 Q388 541 377 471 Z'),
}

# Replace just the local edge in these larger paths. The rest of the hair
# still uses the prior silhouette, arcs and secondary motion from breeze29.
NAPE = (
    ('L512 683 C476 732 466 703 457 666 C437 715 398 694 365 699',
     'L505 688 C504 702 501 714 495 722 Q476 720 460 719 Q462 719 459 721 '
     'C441 721 423 716 414 713 Q423 719 437 721 C423 719 407 716 396 715 '
     'Q400 716 406 721 Q380 714 365 699'),
    ('L504 730 C482 765 477 734 449 738 C499 802 380 736 349 727',
     'L507 710 C504 733 501 766 498 780 Q493 756 455 744 Q456 752 454 756 '
     'C436 757 424 735 392 733 Q430 761 438 759 C417 766 393 755 367 743 '
     'Q371 764 393 770 Q362 763 349 727'),
)
FRINGE = (
    ('Q389 459 453 534 Q399 497 396 399 Q382 487 409 527',
     'Q386 437 413 493 Q392 477 397 406 Q373 472 406 523'),
    ('Q408 420 449 494 Q399 483 407 389 Q387 472 408 519',
     'Q371 410 410 485 Q387 468 402 393 Q382 478 403 516'),
)


def install():
    if getattr(crossover, '_noon23_temples', False):
        return
    old_far, old_layer = crossover.far, sunblink.layer

    @wraps(old_far)
    def far(v, t, b):
        f = v.t * 60.
        if not b and 11366.5 < f < 11369.5:
            # Roll the last gap of sunlight out of view just before the
            # turning cel enters. Stay behind the original earlobe and curls.
            d = 40. * S(f, 11364.3, 11369.45)
            v.curve([(326., 561.), (332.+d, 573.), (337.+d, 647.),
                     (319., 657.), ()], PEN)
        return old_far(v, t, b)

    @wraps(old_layer)
    def layer(v, u, *args, **kwargs):
        paint = old_layer(v, u, *args, **kwargs)
        if not 11369.5 < v.t * 60. < 11383.5:
            return paint

        def line(a, b, *args, **kwargs):
            key = ' '.join(a.split(' ', 2)[:2])
            if key == 'M506 658':
                # The new silhouette carries this curl. A second one would
                # cross the same gap below it when the shoulder turns.
                return
            if key in ('M386 302', 'M130 511'):
                sa, sb = NAPE if key == 'M386 302' else FRINGE
                a, b = a.replace(*sa), b.replace(*sb)
            elif key in ENDS:
                a, b = ENDS[key]
                if key in ('M377 388', 'M417 529'):
                    # Short follow-through, arriving back on the end key.
                    kwargs['f'] = u - .084 * sin(pi*u)
            return paint(a, b, *args, **kwargs)
        return line

    crossover.far, sunblink.layer = far, layer
    crossover._noon23_temples = True
