"""A front-tied scarf seen past the right sleeve, under the moon.
Append to the existing lunar plates. The short leaf hangs in front of her
chest. The long leaf passes behind the upper arm in this view. Keep the
existing cloth field, the neck, cape, double border and the animated rim.
"""
from functools import lru_cache, wraps

from paper import imagefile, shape, sk
import seamline
from stagebody import matte


def _cel(v, image):
    v.c.drawImage(image, 0., 0.)
    seamline.cover(v)
    v.c.saveLayer(None, sk.Paint(BlendMode=sk.BlendMode.kDstOver))
    # Both left ends lie under the opaque sleeve. Tangent handles run from
    # the hidden chest knot to a low belly, clearing the corner of the cape.
    # The two outer cubics are exact 1/5 splits of the original flying tip.
    arc = [
        (706., 783.),
        (756., 814., 799., 836., 855., 827.),
        (927., 815., 984., 763.905, 1080.4, 701.872),
        (1148.08, 658.32, 1197.2, 598., 1302., 674.),
        (1190.8, 636.4, 1157.68, 718.48, 1084.88, 769.712),
        (980., 843.52, 900., 887., 805., 874.),
        (789., 872., 742., 861., 705., 845.),
        ()
    ]
    # A shallow contact shade travels with the cloth. Its falloff is
    # normal to the sleeve, and leaves the free length in its original red.
    shade = sk.Paint(AntiAlias=True)
    shade.setShader(sk.GradientShader.MakeLinear(
        [(780., 839.), (826., 815.)], [0xffce4733, seamline.RED]))
    v.c.drawPath(shape(*arc), shade)
    v.curve(arc, seamline.BLUE, 6.5)
    v.end()
    seamline.shoulder(v)
    seamline.cape(v)


@lru_cache(maxsize=1)
def _standing():
    return matte(imagefile('lunar'), _cel)


def install(enabled=True):
    previous = seamline.seaman
    if getattr(previous, '_sailback133', False):
        if not enabled:
            seamline.seaman = previous.__wrapped__
        return
    if not enabled:
        return

    @wraps(previous)
    def seated_or_standing(i):
        return _standing() if i == 4 else previous(i)

    seated_or_standing._sailback133 = True
    seamline.seaman = seated_or_standing
