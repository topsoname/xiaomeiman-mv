"""N. Contact at the lower edge of the print, in the actor's own space.

Install after the reel's normal stack. A subsequent printhalo41 callback
is free to change the hairpin. Only the hand side of rp_lustre is wrapped.
"""
from functools import wraps
from paper import S
import rp_lustre


def _pad(v, contact):
    # The paper does not move relative to the grip. The small cast shadow
    # is on its lower border, on the far side of the existing ink.
    x = 1203.63 - .18*contact
    h = .61*contact
    v.curve([(x, 684.58),
             (1205.9, 696.44, 1219.25, 702.96, 1226.11, 705.92),
             (1225.55, 707.24, 1223.42, 707.627, 1220.9, 708.4),
             (1208.89, 705.38-2.*h, 1202.95-2.1*h, 695.26, x, 684.58)],
            0xffc9886a, 0., .20252)

    # One warm plane along the compressed pad, widening to meet the
    # original shadow at the turn. Keep a fine navy edge on the paper.
    v.curve([(1203.67, 681.07),
             (1209.28, 689.46, 1225.54, 694.39, 1248.72, 694.07),
             (1252.6, 693.77, 1253.26, 694.59, 1255.74, 696.02),
             (1262.81, 700.78, 1271.63, 706.48, 1278.08, 710.24),
             (1276.91, 715.86, 1274.81, 722.28, 1277.83, 733.57),
             (1270.34, 721.16, 1263.6475, 704.147, 1250.27, 701.305),
             (1238.97, 700.2395, 1226.96, 700.3595+.86*contact, 1216.56, 695.68),
             (1209.58, 692.39, 1205.69, 685.3, 1203.67, 681.07)],
            0xffffd4bd, 0., .956)


def _fold(v, contact):
    # One continuous crease at the returned finger. Keep the dark core
    # of the overlap, and the original taper where the palm opens.
    v.curve([(1190., 792.4), (1210.2, 787.48), (1220.2, 808.48),
             (1212.72, 805.26, 1209.49, 797.54, 1204.44, 797.09),
             (1200.3, 796.67, 1195.72, 797.14, 1190.1, 795.32)],
            0xfffceddd)
    d = .15 + .21*contact
    v.curve([(1190.25, 811.1), (1195.26, 806.15, 1196.17, 805.28, 1198.5, 804.77-d),
             (1204.37, 804.3-d, 1209.53+d, 811.45-d, 1211.47+d, 814.27),
             (1210.67, 819.7, 1208.44, 825.33, 1203.56, 828.78),
             (1205.12, 818.26, 1199.88, 812.16, 1190.25, 811.1)],
            0xffffd8c5, 0., .967)
    v.curve([(1198.87, 838.21), (1208.77, 830.25, 1212.67, 825.16, 1217.78, 816.02),
             (1219.2, 821.97, 1218.55, 831.87, 1218.33, 836.37),
             (1209.46, 836.87, 1204.46, 837.4, 1198.87, 838.21)],
            0xfffbeadd)


def _knuckles(v):
    # The two foreground folds keep their width around the bend.
    v.curve([(1233.05, 733.37), (1237.82, 734.9, 1240.28, 738.21, 1243.86, 742.76),
             (1244.17, 732.34), (1232.73, 730.63)], 0xfffcebd9)
    v.curve([(1216.17, 762.22), (1219.9, 763.26, 1220.78, 764.64, 1223.38, 767.06),
             (1224.33, 760.63), (1216.27, 759.88)], 0xfffcedde)


def install():
    former = rp_lustre.back
    if getattr(former, '_noon61_grasp', False):
        return

    @wraps(former)
    def grip(v, t, a):
        result = former(v, t, a)
        if 94.836 < t < 96.612:
            # Both ends are behind the travelling matte. Never fade the
            # ink in place, even while the old plate's glint is fading.
            contact = S(t, 95.14, 95.41)*S(t, 96.18, 95.65)
            _pad(v, contact)
            _fold(v, contact)
            _knuckles(v)
        return result

    grip._noon61_grasp = True
    rp_lustre.back = grip
