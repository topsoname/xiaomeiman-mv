"""Follow the pads toward the enamel button. Reserve the sharpest lines
and brightest vermilion for the landing, without retiming either click.
"""
from landfall29 import setup,base
from dataclasses import replace
p=replace(base,when=(184.018,184.888,.121,.167),curve=-.19,bias=.061,
          depth=.77,light=.471,stream=.312,earlier=.141,lift=1.79,
          peak=.364,gap=24.35,ink=.169)
def install():setup(p)
