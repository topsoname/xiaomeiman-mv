"""Whale rider, after release224_pass. Time only the last eyelid dip.

Append to both Zephyr74_02 and Zephyr74_03.  The cat, mouth, gaze,
head rig, hands, flower and foreground use their existing channels.
"""

def install(style="early"):
    import rideface
    if style not in ("hold", "early"):
        raise ValueError(style)
    current = rideface.blink
    if getattr(current, "_cloudblink384_style", None) == style:
        return
    original = getattr(current, "_cloudblink384_base", current)
    # Use the same monotone interpolator as the native eyelid. The
    # original blink is closed from f10548.90 through f10551.78.
    local = lambda frame: frame / 60.0 - rideface.ZERO
    start = local(10530) if style == "early" else 2.473
    hidden, end = local(10572), local(10579)
    if style == "early":
        keys = (start, 1.0, local(10542), 0.0)
    else:
        keys = (start, 0.0)
    # Come back to the unmodified curve under solid cloud.
    envelope = rideface.K(*keys, hidden, 0.0, end, 1.0)

    def blink(u):
        if u <= start or u >= end:
            return original(u)
        return envelope(u)

    blink._cloudblink384_style = style
    blink._cloudblink384_base = original
    rideface.blink = blink
