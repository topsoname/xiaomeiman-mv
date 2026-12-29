"""The upper corner catches up a breath after the lower corner.
At the second accent the fingers open and the lamp comes into focus."""
from paper import *
import daygate26 as gate
from relay import pool
from softstop26 import e
import morningbay as bay
view=gate.rig.Assembly("Seaframe03","3b2c20a3b2d9527ce142c9d6f77d4cf8fd7b7eadcd0c8fba0db61efb89c5e351")
glints0=bay.morning_glints
def glints(v,t,sx):
 glints0(v,t,sx)
 # Reuse the mark in the reflected sun. No additional point of focus.
 if not 54.779<t<55.407:return
 q=e(t,54.789,55.035,55.227)
 x=sx+7.+sin((t-55.13)*5.69)*7.2
 pool(v,x,439.,41.,26.,0xffffda82,.517*q)
 pool(v,x,439.,15.,46.,WH,.613*q)
def install():
 gate.install()
 gate.active=view
 gate.taper=(55.143,55.369)
 bay.morning_glints=glints
