"""A continuous far temple as the head turns (Plumeria01/Hibiscus01).

Append after noon36_seam in Plumeria01 or noon38_arc in Hibiscus01.
Only the eleven new drawings seen on exposures 11371..11381 change.
Both held poses, the travelling matte, the gesture and blink are original.
"""
from functools import wraps
from math import pi, sin

from paper import S
import slantstep as ss
import sunblink as sb


# Keep the ear rim tucked behind the contour of the cheek. The lower
# return of the helix meets that contour on both sides of the turn.
RIM = (
    'M768 526 C779 490 802 491 805.8 528 C809.7 565 784 600 777 604 Q771 609 760 605 Z',
    'M787 531 C816 487 836 485 844 534 C850 575 820 605 797 625 Q786 634 770 624 Z')
HELIX = (
    'M772 546 C777 505 795 508 797 536 Q789 522 782 528 Q780 535 780 544 '
    'C797 555 790 570 763 585 L763 581 C782 570 788 563 774 552 Z',
    'M795 554 C804 521 832 516 830 569 Q822 549 804 544 Q800 551 799 556 '
    'C823 578 797 591 767 610 L767 606 C801 586 810 578 795 565 Z')
PROFILE = (
    ('C765 541 779 591 742 651 Q705 715 656 753', 'C764 541 778 591 746 651 Q706 715 656 753'),
    ('C780 535 784 600 744 664 Q719 703 654 742', 'C787 535 795 600 753 664 Q724 703 654 742'))

# The short lock opens clear of the eyelashes. The finer tip recedes
# into the leading lock as the far side of the head comes into view.
# Tie both sides of the same ribbon of hair to the same end. The
# previous two curves traded their winding part-way through the turn.
FRINGE = (
    ('C803 424 806 438 757 405 Q793 506 728 604 Q789 531 748 433',
     'C830 472 801 499 779 432 Q802 502 728 604 Q786 508 754 426'),
    ('C801 393 795 397 719 353 Q826 510 744 590 Q822 539 759 388',
     'C815 430 803 493 784 437 Q843 516 753 590 Q823 519 724 362'))
TIP = (
    'M760 445 C770 475 766 504 742 513 C773 506 775 474 760 445 Z',
    'M762 413 C782 459 791 518 738 543 C795 525 789 462 762 413 Z')
THREAD = (
    'M761 448 C771 514 757 560 706 582 C763 570 785 506 761 448 Z',
    'M767 443 C793 519 781 560 753 582 C781 560 793 519 767 443 Z')

# The light curve falls behind the ear. Its dark root passes in front.
BEHIND = (
    'M788 499 C802 518 864 546 845 609 C871 546 805 507 788 499 Z',
    'M825 534 C859 556 893 568 902 603 C900 568 865 544 825 534 Z')
ACROSS = (
    'M768 462 C781 483 795 486 815 494 C801 489 785 499 774 524 C772 504 774 481 768 462 Z',
    'M780 463 C789 495 815 519 851 541 C832 542 809 532 796 509 C785 495 778 480 780 463 Z')

# Keep each original highlight inside the dark tuft that carries it.
# The reference angles follow their own strata of the original bob.
GRAZE = (
    'M793 470 Q837 522 896 511 Q836 534 793 470 Z',
    'M786 428 Q869 503 952 495 Q877 523 786 428 Z')
RETURN = (
    'M787 393 Q835 448 870 458 Q821 450 787 393 Z',
    'M761 406 Q838 464 907 449 Q834 476 761 406 Z')
FINE = (
    'M701 281 Q792 355 844 413 Q832 386 701 281 Z',
    'M738 375 Q770 408 803 414 Q776 407 738 375 Z')


def install():
    if getattr(sb, '_noon43_sweep', False):
        return
    previous = sb.layer

    @wraps(previous)
    def layer(v, u, *args, **kwargs):
        draw = previous(v, u, *args, **kwargs)
        frame = v.t * 60.
        if not 11370.5 < frame < 11381.5:
            return draw

        # The skull leads. Phase the hair independently under the
        # original multi-sample shutter. No held or blended drawings.
        ear_phase = (frame - 11370.42) / 11.42
        lock_phase = (frame - 11370.76) / 11.05
        ear = ss.layer(v, ear_phase - .014*sin(2*pi*ear_phase))
        lock_phase -= .016*sin(2*pi*lock_phase)
        hair = ss.layer(v, lock_phase)

        def ink(a, b, *rest, **opt):
            if a.startswith('M764 518'):
                return ear(*RIM, *rest, **opt)
            if a.startswith('M775 556'):
                return ear(*HELIX, *rest, **opt)
            if a.startswith('M799 508'):
                return hair(*BEHIND, ss.BONE)
            if a.startswith('M811 493'):
                return hair(*ACROSS)
            if a.startswith('M795 468'):
                return ss.layer(v, u)(*GRAZE, ss.BONE)
            if a.startswith('M717 347'):
                return ss.layer(v, u)(*RETURN, ss.BONE)
            if a.startswith('M701 281'):
                return ss.layer(v, u)(*FINE, ss.BONE)
            if a.startswith('M732 330'):
                return hair(*TIP)
            if a.startswith('M762 435'):
                fold = S(frame, 11370.85, 11378.1)
                if fold < .99999:
                    return hair(*THREAD, f=fold)
                return
            if a.startswith('M130 511'):
                a, b = a.replace(*FRINGE[0]), b.replace(*FRINGE[1])
            elif a.startswith('M364 412'):
                a, b = a.replace(*PROFILE[0]), b.replace(*PROFILE[1])
            return draw(a, b, *rest, **opt)
        return ink

    sb.layer = layer
    sb._noon43_sweep = True
