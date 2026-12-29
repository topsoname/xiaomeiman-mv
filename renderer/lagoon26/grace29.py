"""The upper cloud keeps its own parallax. Let it turn out of the
frame once, while we follow the eyes, then the ear flower."""
from sandglass29 import Rail
from polarglass29 import setup
plate=Rail(
    begin=185.609478,
    end=186.223283,
    up=0.107101,
    rest=0.100499,
    pan=0.042619,
    scale=-0.163959,
    log=0.906948,
    lift=9.439174,
    ahead=0.003522,
    port=(185.589239,186.214197,0.094821,0.096346,-0.00513),
    starboard=(185.587,186.228696,0.082724,0.105998,-0.373145),
    cut=66.285,
    word=(301.3,185.774,186.214,0.075,0.098),
    angle=0.318,
    lamp=0.82,
    softness=0.645,
    gleam=(185.945,186.195,186.02,186.19))
def install():setup(plate)
