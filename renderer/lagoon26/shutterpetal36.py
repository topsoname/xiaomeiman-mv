"""Rest on the actual exposure, then find the raised ear and the flower.
The front rim is on a different plane of focus from the eyes and pad."""
from relief36 import Optic,setup,replace,dolly
tripod=replace(dolly.plate,
 begin=185.603,
 end=186.25383821,
 up=0.1556815,
 rest=0.12252964,
 pan=-0.05545452,
 scale=0.03998729,
 log=0.93274152,
 lift=7.62438,
 ahead=0.00336376,
 word=(343.538489,185.79350276,186.228,0.028,0.056),
 port=(185.588,186.235,0.0733129,0.079,0.049051),
 starboard=(185.587,186.235,0.08987623,0.087,-0.30848145),
 cut=89,
 angle=.379,softness=.811,
 gleam=(185.972,186.212,186.047,186.207))
take=Optic(tripod,17.,1033.,855.,1.42,.106,2.253,186.138)
def install():setup(take)
