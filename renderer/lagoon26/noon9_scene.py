"""Daylight, f4500..4735. Append to hn_scene+ocular+postmarks,
retaining review6_aperture on its original frames where present.
Do not import the setup modules here; the renderer installs them in order.
"""
import noon9_linen
import noon9_steps

def install():
 noon9_linen.install()
 noon9_steps.install()
